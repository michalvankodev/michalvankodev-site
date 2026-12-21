import pathlib, subprocess, sys

HOME = pathlib.Path.home()
REPO = HOME / "Projects/michalvankodev-site"
WT   = HOME / "Projects/mkv-site-wt"

DARK_BORDER = "rgba(255,255,255,.14)"

concepts = [
 dict(nn="01", slug="trace",    name="Trace",       tag="in-brand",
      pitch="The mark draws itself on, then a signal dot keeps marching the border forever.",
      plate="#e1effd", ink="#0b2746", pborder="#bddefa",
      chips=["#f1f7fe","#82c3f7","#1789e0","#0b2746","#f342ca"]),
 dict(nn="02", slug="terminal", name="Terminal",    tag="in-brand",
      pitch="A boot sequence in machine voice: the mark compiles, the cursor never sleeps.",
      plate="#e1effd", ink="#0b2746", pborder="#bddefa",
      chips=["#f1f7fe","#bddefa","#82c3f7","#1789e0","#0b2746"]),
 dict(nn="03", slug="circuit",  name="Circuit",     tag="in-brand",
      pitch="The m as a PCB trace on a blueprint grid; a pulse rides the copper forever.",
      plate="#f8fbff", ink="#0b2746", pborder="#bddefa",
      chips=["#f8fbff","#e1effd","#82c3f7","#1789e0","#0b2746"]),
 dict(nn="04", slug="waveform", name="Waveform",    tag="in-brand",
      pitch="One continuous line, gently out of phase with itself. The m, breathing.",
      plate="#e1effd", ink="#0b2746", pborder="#bddefa",
      chips=["#f1f7fe","#bddefa","#82c3f7","#1789e0","#0b2746"]),
 dict(nn="05", slug="morph",    name="MV Morph",    tag="wildcard",
      pitch="M and V are the same stroke — the monogram morphs between them, forever.",
      plate="#281244", ink="#e1effd", pborder=DARK_BORDER,
      chips=["#0b2746","#281244","#5F2AA2","#f342ca","#42a6f0"]),
 dict(nn="06", slug="neon",     name="Neon",        tag="wildcard",
      pitch="Late-night shopfront: a neon m that buzzes, dips, blacks out, restrikes.",
      plate="#0a0e1a", ink="#e1effd", pborder=DARK_BORDER,
      chips=["#0a0e1a","#7fd0ff","#42a6f0","#f342ca","#7fd0ff"]),
 dict(nn="07", slug="glitch",   name="Signal Loss", tag="wildcard",
      pitch="Three channel copies of the m that never quite align. The base never moves.",
      plate="#101216", ink="#e1effd", pborder=DARK_BORDER,
      chips=["#101216","#82c3f7","#1789e0","#f342ca","#5F2AA2"]),
 dict(nn="08", slug="orbit",    name="Orbit",       tag="wildcard",
      pitch="The m as a personal constellation; two electrons that never land.",
      plate="#0d1530", ink="#e1effd", pborder=DARK_BORDER,
      chips=["#060a18","#0d1530","#82c3f7","#cfe6ff","#f342ca"]),
 dict(nn="09", slug="pixel",    name="Pixel Scan",  tag="wildcard",
      pitch="A phosphor-grid m that a scanline keeps re-repairing. CRT charm included.",
      plate="#101418", ink="#e1effd", pborder=DARK_BORDER,
      chips=["#0c0f12","#101418","#42a6f0","#82c3f7","#f342ca"]),
 dict(nn="10", slug="liquid",   name="Liquid",      tag="wildcard",
      pitch="A gooey blob slowly orbiting the mark; the identity stays solid.",
      plate="#1a0c2d", ink="#e1effd", pborder=DARK_BORDER,
      chips=["#12081f","#281244","#5F2AA2","#f342ca","#42a6f0"]),
]

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>logo lab · __NN__ __NAME__ · michalvanko.dev</title>
<style>
@font-face{font-family:'Baloo 2';src:url('/fonts/baloo2/Baloo2-Latin-Variable-wght.woff2') format('woff2');font-weight:200 800;font-display:swap}
@font-face{font-family:'Noto Sans Mono';src:url('/fonts/noto-sans-mono/NotoSansMono-Latin-Variable-wght.woff2') format('woff2');font-weight:200 800;font-display:swap}
:root{--blue-50:#f1f7fe;--blue-100:#e1effd;--blue-200:#bddefa;--blue-300:#82c3f7;--blue-400:#42a6f0;--blue-500:#1789e0;--blue-950:#0b2746;--pink-500:#f342ca;--purple-500:#5F2AA2}
*{box-sizing:border-box}
body{margin:0;background:var(--blue-50);color:var(--blue-950);font-family:'Baloo 2',system-ui,sans-serif;line-height:1.5}
.wrap{max-width:900px;margin:0 auto;padding:56px 28px 110px}
.kicker{font-family:'Noto Sans Mono',ui-monospace,monospace;font-size:.78rem;letter-spacing:.1em;color:var(--blue-500);display:flex;gap:12px;align-items:center}
.chip{font-size:.68rem;padding:2px 10px;border-radius:999px;letter-spacing:.06em}
.chip.in-brand{background:var(--blue-500);color:#fff}
.chip.wildcard{background:var(--purple-500);color:#fff}
h1{font-size:clamp(2.1rem,4vw,3rem);margin:.15em 0 .05em;font-weight:700;letter-spacing:-.01em}
.pitch{color:#41618a;margin:0;font-size:1.08rem;max-width:52ch}
section{margin-top:46px}
h2{font-size:.8rem;font-family:'Noto Sans Mono',ui-monospace,monospace;color:#6f8dab;font-weight:500;letter-spacing:.12em;text-transform:uppercase;margin:0 0 14px}
.card{background:#fff;border:1px solid var(--blue-200);border-radius:18px;padding:44px;display:flex;justify-content:center;align-items:center}
.hero img{width:min(300px,60vw);height:auto;display:block}
.lockups{display:flex;flex-direction:column;gap:30px;padding:40px;align-items:flex-start}
.lockup{display:flex;align-items:center;gap:20px}
.lockup img{height:60px;width:60px}
.lockup .wordmark{font-weight:700;font-size:2rem;letter-spacing:-.01em}
.lockup.machine{gap:14px}
.lockup.machine img{height:34px;width:34px}
.lockup.machine .wordmark{font-family:'Noto Sans Mono',ui-monospace,monospace;font-weight:500;font-size:1.05rem}
.og{width:min(600px,100%);aspect-ratio:1200/630;border-radius:22px;background:__PLATE__;border:1px solid __PBORDER__;color:__INK__;display:flex;align-items:center;justify-content:center;gap:28px;padding:20px}
.og img{height:118px;width:118px}
.og .big{font-weight:700;font-size:1.7rem;letter-spacing:-.01em}
.og .sub{font-family:'Noto Sans Mono',ui-monospace,monospace;font-size:.8rem;opacity:.75;margin-top:6px}
.fav{display:flex;gap:22px;flex-wrap:wrap;justify-content:center;padding:10px 0}
.favcell{display:flex;flex-direction:column;align-items:center;gap:10px;background:#fff;border:1px solid var(--blue-200);border-radius:14px;padding:18px 22px}
.favcell.dark{background:#0b2746;border-color:#0b2746}
.favcell img{display:block}
.favcell .lbl{font-family:'Noto Sans Mono',ui-monospace,monospace;font-size:.62rem;color:#6f8dab}
.favcell.dark .lbl{color:#82c3f7}
.sig{gap:14px;padding:20px 30px;font-family:'Noto Sans Mono',ui-monospace,monospace;font-size:.85rem}
.sig img{height:28px;width:28px}
footer{margin-top:52px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}
.swatches{display:flex;gap:8px}
.sw{width:26px;height:26px;border-radius:8px;border:1px solid rgba(11,39,70,.15)}
.note{font-family:'Noto Sans Mono',ui-monospace,monospace;font-size:.72rem;color:#6f8dab}
.note a{color:var(--blue-500)}
</style>
</head>
<body>
<div class="wrap">
  <div class="kicker">logo lab / prototype __NN__ / 10 <span class="chip __TAG__">__TAG__</span></div>
  <h1>__NAME__</h1>
  <p class="pitch">__PITCH__</p>

  <section class="hero">
    <h2>badge</h2>
    <div class="card hero"><img src="/svg/logo-protos/__NN__-__SLUG__.svg" alt="__NAME__ badge"></div>
  </section>

  <section>
    <h2>lockups</h2>
    <div class="card lockups">
      <div class="lockup"><img src="/svg/logo-protos/__NN__-__SLUG__.svg" alt=""><span class="wordmark">michalvanko.dev</span></div>
      <div class="lockup machine"><img src="/svg/logo-protos/__NN__-__SLUG__.svg" alt=""><span class="wordmark">michalvanko.dev</span></div>
    </div>
  </section>

  <section>
    <h2>og card · 1200×630</h2>
    <div class="og">
      <img src="/svg/logo-protos/__NN__-__SLUG__.svg" alt="">
      <div><div class="big">michalvanko.dev</div><div class="sub">personal site · notes · projects</div></div>
    </div>
  </section>

  <section>
    <h2>favicon sizes</h2>
    <div class="fav">
      <div class="favcell"><img src="/svg/logo-protos/__NN__-__SLUG__.svg" width="64" height="64" alt=""><span class="lbl">64 · light</span></div>
      <div class="favcell"><img src="/svg/logo-protos/__NN__-__SLUG__.svg" width="32" height="32" alt=""><span class="lbl">32 · light</span></div>
      <div class="favcell"><img src="/svg/logo-protos/__NN__-__SLUG__.svg" width="16" height="16" alt=""><span class="lbl">16 · light</span></div>
      <div class="favcell dark"><img src="/svg/logo-protos/__NN__-__SLUG__.svg" width="64" height="64" alt=""><span class="lbl">64 · dark</span></div>
      <div class="favcell dark"><img src="/svg/logo-protos/__NN__-__SLUG__.svg" width="32" height="32" alt=""><span class="lbl">32 · dark</span></div>
      <div class="favcell dark"><img src="/svg/logo-protos/__NN__-__SLUG__.svg" width="16" height="16" alt=""><span class="lbl">16 · dark</span></div>
    </div>
  </section>

  <section>
    <h2>signature strip</h2>
    <div class="card sig"><img src="/svg/logo-protos/__NN__-__SLUG__.svg" alt=""><span>Michal Vanko · michalvanko.dev</span></div>
  </section>

  <footer>
    <div class="swatches">__CHIPS__</div>
    <div class="note">hand-authored animated svg · no javascript · prefers-reduced-motion aware · <a href="/svg/logo-protos/__NN__-__SLUG__.svg">raw svg ↓</a></div>
  </footer>
</div>
</body>
</html>
"""

RUST_MOD = """use askama::Template;
use axum::{
    http::StatusCode,
    response::{Html, IntoResponse},
};

#[derive(Template)]
#[template(path = "assets/logo_lab/proto___NN__.html")]
pub struct LogoProto__NNN__Template {}

pub async fn render_logo_proto___NNN__() -> Result<impl IntoResponse, StatusCode> {
    Ok(Html(LogoProto__NNN__Template {}.render().unwrap()))
}
"""

def sh(*args, cwd=None):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        print("CMD FAIL:", " ".join(args), "\n", r.stdout[-400:], r.stderr[-400:])
        sys.exit(1)
    return r.stdout

def replace_once(content, anchor, addition, what):
    if addition in content:
        return content  # idempotent rerun
    if anchor not in content:
        print("ANCHOR MISSING:", what)
        sys.exit(1)
    return content.replace(anchor, addition, 1)

for c in concepts:
    d = WT / f"{c['nn']}-{c['slug']}"
    if not d.exists():
        sh("git", "worktree", "add", str(d), "-b", f"logo/{c['nn']}-{c['slug']}", "katelyn/main", cwd=str(REPO))
    # dirs
    (d/"templates/assets/logo_lab").mkdir(parents=True, exist_ok=True)
    (d/"src/pages/logo_lab").mkdir(parents=True, exist_ok=True)
    (d/"static/svg/logo-protos").mkdir(parents=True, exist_ok=True)
    # page
    page = PAGE
    for k, v in [("__NN__", c["nn"]), ("__SLUG__", c["slug"]), ("__NAME__", c["name"]),
                 ("__PITCH__", c["pitch"]), ("__TAG__", c["tag"]),
                 ("__PLATE__", c["plate"]), ("__INK__", c["ink"]), ("__PBORDER__", c["pborder"])]:
        page = page.replace(k, v)
    page = page.replace("__CHIPS__", "".join(f'<span class="sw" style="background:{h}"></span>' for h in c["chips"]))
    (d/f"templates/assets/logo_lab/proto_{c['nn']}.html").write_text(page)
    # rust handler
    rust = RUST_MOD.replace("__NN__", c["nn"]).replace("__NNN__", c["nn"])
    (d/f"src/pages/logo_lab/proto_{c['nn']}.rs").write_text(rust)
    (d/"src/pages/logo_lab/mod.rs").write_text(f"pub mod proto_{c['nn']};\n")
    # pages/mod.rs
    pm = d/"src/pages/mod.rs"
    txt = pm.read_text()
    txt = replace_once(txt, "pub mod not_found;", "pub mod logo_lab;\npub mod not_found;", "pages/mod.rs")
    pm.write_text(txt)
    # router.rs
    rr = d/"src/router.rs"
    txt = rr.read_text()
    txt = replace_once(txt,
        "        admin::render_admin, animated_logo::render_animated_logo,\n",
        "        admin::render_admin, animated_logo::render_animated_logo,\n        logo_lab::proto_{}::render_logo_proto_{},\n".format(c["nn"], c["nn"]),
        "router import")
    txt = replace_once(txt,
        '        .route("/showcase/m-logo-svg", get(render_animated_logo))\n',
        '        .route("/showcase/m-logo-svg", get(render_animated_logo))\n        .route("/showcase/logo-{}", get(render_logo_proto_{}))\n'.format(c["nn"], c["nn"]),
        "router route")
    rr.write_text(txt)
    # justfile
    jf = d/"justfile"
    txt = jf.read_text()
    anchor = "\t- wget --no-convert-links -p -E -P dist --no-host-directories 127.0.0.1:{{port}}/showcase/m-logo-svg\n"
    add = "\t- wget --no-convert-links -p -E -P dist --no-host-directories 127.0.0.1:{{port}}/showcase/logo-{}\n".format(c["nn"])
    txt = replace_once(txt, anchor, anchor + add, "justfile")
    jf.write_text(txt)
    print(f"{c['nn']}-{c['slug']}: scaffolded")

print("ALL DONE")
