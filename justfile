port := env_var_or_default('PORT', '3080')

# Tailwind in watch mode. `--watch=always` is load-bearing: plain `--watch`
# exits cleanly (code 0) the moment stdin reaches EOF, which is what happens
# under `parallel` in `just dev` (stdin /dev/null) and any detached/agent
# launch — the watcher dies right after the initial build with no error.
tailwind:
	npx @tailwindcss/cli -i ./styles/input.css -o ./styles/output.css --watch=always

# Tailwind one-shot build (used in CI and prod export). Emits the fixed
# styles/output.css (dev fallback) plus styles/output.<hash>.css which the
# prod server (TARGET=PROD) references so browsers cache it immutable.
tailwind_build:
	#!/usr/bin/env bash
	set -euxo pipefail
	npx @tailwindcss/cli -i ./styles/input.css -o ./styles/output.css
	hash=$(sha256sum styles/output.css | cut -c1-8)
	cp styles/output.css "styles/output.$hash.css"
	find styles -maxdepth 1 -name 'output.*.css' ! -name "output.$hash.css" -delete
	echo "hashed stylesheet: styles/output.$hash.css"

# svg sprite creation
svgstore:
	# svgstore@3 dropped its bin — the CLI lives in svgstore-cli (same flags).
	npx --yes svgstore-cli -o templates/icons/sprite.svg static/svg/input/*.svg
	# Strip the XML prolog/DOCTYPE — the sprite is inlined raw into base.html
	# where PIs and doctypes are invalid HTML (W3C F1).
	sed -Ei '1s/^<\?xml[^>]*\?>//; 1s/^<!DOCTYPE[^>]*>//' templates/icons/sprite.svg

server_dev: 
	cargo watch -x run

# CMS server for local dev
decap_server:
	npx decap-server

# Run dev server in watch mode
dev: 
	#!/usr/bin/env -S parallel --shebang --ungroup --jobs {{ num_cpus() }}
	just server_dev
	just tailwind
	just decap_server

# Run tests
test: 
	cargo test

test_watch:
	cargo watch -x test

# ---------- W3C validation (raw-content POST — no public URL, no cache) ----------
# Both scripts POST the generated markup directly to the W3C services, so
# localhost/dev output validates without a deploy. The services are shared
# public infrastructure — keep usage manual (pre-deploy / review checks),
# not per-push CI.

# W3C-validate the RSS feed (validator.w3.org/feed).
# target: 'local' (default; auto-starts a dev server on :{{port}} if none is
# running — first feed render takes ~15s), 'prod', or any base URL.
# Strict by default: fails on warnings too, so a regression can't slip
# through (S8/S9/S10 cleared the last of them). LAX=1 drops back to
# errors-only when investigating a new warning.
validate-feed target='local':
	#!/usr/bin/env bash
	set -euo pipefail
	tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
	case "{{target}}" in
	local)
		started=0
		if ! nc -z localhost {{port}}; then
			echo ">> no server on :{{port}} — starting one"
			cargo run >"$tmp/server.log" 2>&1 &
			started=1
		fi
		just wait_for_port
		curl -fsS --max-time 300 "http://127.0.0.1:{{port}}/feed.xml" -o "$tmp/feed.xml" \
			|| { echo "!! feed fetch failed — server log tail:"; tail -30 "$tmp/server.log"; exit 2; }
		if [ "$started" = 1 ]; then just kill; fi
		src="$tmp/feed.xml"
		;;
	prod)
		src="https://michalvanko.dev/feed.xml"
		;;
	*)
		base="{{target}}"; [ "${base#http}" = "$base" ] && base="https://$base"
		src="$base/feed.xml"
		;;
	esac
	strict_flag=--strict
	if [ -n "${LAX:-}" ]; then strict_flag=; fi
	python3 scripts/validate_feed.py "$src" $strict_flag

# W3C-validate key pages (Nu Html Checker, direct body POST).
# target like validate-feed; pages: space-separated paths under the base.
# CSS-checker messages are hidden by default (Nu's CSS knowledge lags
# Tailwind v4) — KEEP_CSS=1 to include them.
validate-html target='local' pages='/ /blog /showcase /portfolio /blog/2026-04-01-week-with-my-pi-agent':
	#!/usr/bin/env bash
	set -euo pipefail
	tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
	case "{{target}}" in
	local)
		started=0
		if ! nc -z localhost {{port}}; then
			echo ">> no server on :{{port}} — starting one"
			cargo run >"$tmp/server.log" 2>&1 &
			started=1
		fi
		just wait_for_port
		for p in {{pages}}; do
			out="$tmp/$(echo "$p" | tr '/' '_').html"
			curl -fsS --max-time 300 "http://127.0.0.1:{{port}}$p" -o "$out" \
				|| { echo "!! fetch failed: $p — server log tail:"; tail -30 "$tmp/server.log"; exit 2; }
		done
		if [ "$started" = 1 ]; then just kill; fi
		set -- "$tmp"/*.html
		;;
	prod)
		set --
		for p in {{pages}}; do set -- "$@" "https://michalvanko.dev$p"; done
		;;
	*)
		base="{{target}}"; [ "${base#http}" = "$base" ] && base="https://$base"
		set --
		for p in {{pages}}; do set -- "$@" "$base$p"; done
		;;
	esac
	python3 scripts/validate_html.py "$@" ${KEEP_CSS:+--keep-css}

# Validate everything W3C can check from local output: feed + key pages
validate: validate-feed validate-html

# Run server in production mode
prod $TARGET="PROD" $RUST_LOG="info":
    cargo run --release

# Wait for port to listen to connections
wait_for_port:
	#!/usr/bin/env bash
	set -euxo pipefail
	while ! nc -z localhost {{port}}; do
	sleep 3
	done

# Kill the application running on port
kill:
	kill $(pidof axum_server)

# Clean the dist folder
clean:
	rm -rf dist

# Warm up the SSG export: crawl all pages once (pages only — image requests are
# skipped) so every image generation job gets enqueued, then wait for the queue
# to drain before the real crawl. Guarantees complete generated images in dist/.
ssg_prewarm:
	#!/usr/bin/env bash
	set -euxo pipefail
	rm -rf dist_warmup
	# 404s are tolerated: generated images may not exist yet — that is the point
	# of the warmup; the queue drains before the real crawl starts.
	wget --no-convert-links -r --reject jpg,jpeg,png,avif,gif,webp,svg -P dist_warmup --no-host-directories 127.0.0.1:{{port}} || true
	curl --fail --silent --show-error --max-time 900 http://127.0.0.1:{{port}}/export-wait
	rm -rf dist_warmup

# SSG
ssg: ssg_prewarm
	- wget --no-convert-links -r -p -E -P dist --no-host-directories 127.0.0.1:{{port}}
	- wget --no-convert-links --content-on-error -p -E -P dist --no-host-directories 127.0.0.1:{{port}}/not-found
	- wget --no-convert-links -p -E -P dist --no-host-directories 127.0.0.1:{{port}}/showcase/m-logo-svg
	# sitemap.xml is not linked from any crawled page (robots.txt's Sitemap:
	# directive is not parsed by wget), so fetch it explicitly — same pattern
	# as not-found above. The feeds are fine: every page's <head> links
	# /feed.xml and /feed.json via <link rel="alternate">.
	- wget --no-convert-links -p -E -P dist --no-host-directories 127.0.0.1:{{port}}/sitemap.xml
	# og-default.png is referenced only from <meta> tags — wget parses neither
	# meta content nor og:image — so fetch it explicitly like the sitemap.
	- wget --no-convert-links -p -E -P dist --no-host-directories 127.0.0.1:{{port}}/images/og-default.png
	find generated_images/ -name "*_og*" -exec cp --parents {} dist/ \;
  
# Preview server
preview:
  caddy run --config Caddyfile-preview

# SSG export of production server
export: clean
	just prod &
	just wait_for_port
	just ssg
	just kill

deploy:
 rsync -avz -e ssh ./dist/ michalvanko@katelyn:.config/containers/systemd/michalvankodev-site/dist/ 
