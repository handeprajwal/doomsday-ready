"""Doomsday Ready: an unofficial, fan-made watch-prep app for Avengers: Doomsday.

Run:  streamlit run app.py
Images: put files you have the rights to use in assets/ (see assets/README.md).
"""
import base64
import json
import math
import mimetypes
from datetime import date, datetime, timedelta
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

import data as D

ROOT = Path(__file__).parent
UI = ROOT / "ui"
ASSETS = ROOT / "assets"
SAVE = ROOT / "watched.json"
IMG_EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg")

st.set_page_config(page_title="Doomsday Ready", page_icon="🛡️", layout="wide",
                   initial_sidebar_state="expanded")

# ---------------------------------------------------------------- state
if "watched" not in st.session_state:
    try:
        st.session_state.watched = set(json.loads(SAVE.read_text()))
    except Exception:
        st.session_state.watched = set()
if "uploads" not in st.session_state:
    st.session_state.uploads = {}


def save_watched():
    try:
        SAVE.write_text(json.dumps(sorted(st.session_state.watched)))
    except Exception:
        pass  # read-only hosting: keep it in the session only


# ---------------------------------------------------------------- images
def to_uri(raw: bytes, name: str) -> str:
    mime = mimetypes.guess_type(name)[0] or "image/png"
    return f"data:{mime};base64,{base64.b64encode(raw).decode()}"


@st.cache_data(show_spinner=False)
def file_uri(path: str, mtime: float) -> str:
    p = Path(path)
    return to_uri(p.read_bytes(), p.name)


def find_image(folder: Path, stem: str):
    if stem in st.session_state.uploads:
        return st.session_state.uploads[stem]
    for ext in IMG_EXT:
        p = folder / f"{stem}{ext}"
        if p.exists():
            return file_uri(str(p), p.stat().st_mtime)
    return None


@st.cache_data(show_spinner=False)
def _thumb(uri: str, w: int, h: int) -> str:
    from io import BytesIO
    from PIL import Image, ImageOps
    raw = base64.b64decode(uri.split(",", 1)[1])
    if uri.startswith("data:image/svg"):
        return uri
    im = ImageOps.fit(Image.open(BytesIO(raw)).convert("RGB"), (w, h), centering=(.5, .25))
    buf = BytesIO()
    im.save(buf, "WEBP", quality=78)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


def thumb(cid: str, w=96, h=128):
    uri = find_image(ASSETS / "characters", cid)
    return _thumb(uri, w, h) if uri else None


def logo_html(height=110):
    uri = find_image(ASSETS, "logo")
    return f'<img src="{uri}" alt="logo" style="max-height:{height}px">' if uri else ""


# ---------------------------------------------------------------- helpers
def readiness():
    tot = sum(t["p"] for t in D.TITLES)
    got = sum(t["p"] for t in D.TITLES if t["id"] in st.session_state.watched)
    return round(got / tot * 100)


def days_left():
    return max(0, (D.RELEASE.date() - date.today()).days)


def hm(m):
    h, r = divmod(int(m), 60)
    return (f"{h}h " if h else "") + (f"{r}m" if r else "")


def render(template: str, height: int, scrolling=False, **subs):
    html = (UI / template).read_text(encoding="utf-8")
    for k, v in subs.items():
        html = html.replace(f"__{k}__", v if isinstance(v, str) else json.dumps(v))
    components.html(html, height=height, scrolling=scrolling)


def chars_payload():
    out = {}
    for c in D.CHARS:
        out[c["id"]] = {"n": c["n"], "col": c["col"], "img": thumb(c["id"], 72, 72)}
    return out


PLOT_BG = dict(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
               font=dict(family="Rajdhani, sans-serif", color="#e8e6ff", size=14))

# ---------------------------------------------------------------- global style
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800;900&family=Rajdhani:wght@500;600;700&display=swap" rel="stylesheet">
<style>
:root{--g:#39ff88;--r:#ff2e4d;--y:#ffc83d}
.stApp{background:#05040a;color:#eef;font-family:Rajdhani,sans-serif}
.stApp::before{content:"";position:fixed;left:-50%;right:-50%;bottom:-30%;height:70%;z-index:0;pointer-events:none;
 background-image:linear-gradient(rgba(255,46,77,.22) 1px,transparent 1px),linear-gradient(90deg,rgba(255,46,77,.22) 1px,transparent 1px);
 background-size:60px 60px;transform:perspective(500px) rotateX(62deg);animation:floor 6s linear infinite;
 mask-image:linear-gradient(to top,#000 10%,transparent 85%);-webkit-mask-image:linear-gradient(to top,#000 10%,transparent 85%)}
@keyframes floor{to{background-position:0 60px}}
.stApp::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;
 background:radial-gradient(ellipse at 15% 0%,rgba(255,46,77,.18),transparent 55%),radial-gradient(ellipse at 90% 10%,rgba(57,255,136,.10),transparent 50%),
 repeating-linear-gradient(0deg,rgba(255,255,255,.018) 0 1px,transparent 1px 3px)}
[data-testid="stAppViewContainer"]>.main,.block-container{position:relative;z-index:1}
.block-container{padding-top:1.4rem;max-width:1320px}
h1,h2,h3{font-family:Orbitron,sans-serif!important;letter-spacing:.01em}
h2{font-weight:800!important;text-shadow:0 0 18px rgba(255,46,77,.55)}
p,li,label,span,div{font-family:Rajdhani,sans-serif}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#140711,#06050c 60%);border-right:1px solid rgba(255,46,77,.35)}
[data-testid="stSidebar"] .stRadio label{font:700 17px Rajdhani!important;padding:6px 10px;border-radius:8px;transition:.2s}
[data-testid="stSidebar"] .stRadio label:hover{background:rgba(255,46,77,.15)}
[data-testid="stMetric"]{background:linear-gradient(160deg,rgba(40,10,24,.8),rgba(8,8,20,.85));border:1px solid rgba(255,46,77,.4);border-radius:14px;padding:14px 18px;box-shadow:0 0 24px rgba(255,46,77,.12)}
[data-testid="stMetricValue"]{font-family:Orbitron!important;font-weight:800;color:#fff;text-shadow:0 0 14px rgba(255,46,77,.7)}
[data-testid="stMetricLabel"] p{font-weight:700;color:#bfbde0;letter-spacing:.04em}
.stButton>button,.stDownloadButton>button{font:700 15px Rajdhani;border:1px solid var(--r);background:linear-gradient(90deg,#ff2e4d,#a50f26);color:#fff;border-radius:8px;box-shadow:0 0 16px rgba(255,46,77,.4)}
.stButton>button:hover,.stDownloadButton>button:hover{box-shadow:0 0 26px rgba(255,46,77,.75);border-color:#fff;color:#fff}
.sec{display:flex;align-items:center;gap:14px;margin:6px 0 4px}
.sec h2{margin:0!important;font-size:clamp(24px,3vw,36px)!important}
.sec i{flex:1;height:2px;background:linear-gradient(90deg,var(--r),transparent)}
.lede{color:#bfbde0;font-size:18px;max-width:75ch;margin-bottom:10px}
.wordmark{font:900 26px/1 Orbitron;color:#fff;text-shadow:0 0 16px #ff2e4d;margin:4px 0 2px}
.wordmark span{color:#39ff88;text-shadow:0 0 14px #39ff88}
.earthcard{background:linear-gradient(160deg,rgba(20,14,36,.85),rgba(8,8,20,.9));border:1px solid var(--c);border-radius:14px;padding:14px 16px;box-shadow:0 0 22px color-mix(in srgb,var(--c) 30%,transparent);height:100%}
.earthcard b{font:800 18px Orbitron;color:var(--c)}
#MainMenu,footer{visibility:hidden}
@media (prefers-reduced-motion:reduce){.stApp::before{animation:none}}
</style>""", unsafe_allow_html=True)


def section(title, lede=None):
    st.markdown(f'<div class="sec"><h2>{title}</h2><i></i></div>', unsafe_allow_html=True)
    if lede:
        st.markdown(f'<div class="lede">{lede}</div>', unsafe_allow_html=True)


# ---------------------------------------------------------------- sidebar
with st.sidebar:
    lg = logo_html(80)
    st.markdown(lg or '<div class="wordmark">DOOMSDAY<br><span>READY</span></div>', unsafe_allow_html=True)
    st.caption("Unofficial fan app · not affiliated with Marvel Studios or Disney")
    page = st.radio("Navigate", ["Command Deck", "Roadmap", "Hero Files", "Multiverse",
                                 "Prediction Lab", "Mission Planner"], label_visibility="collapsed")
    st.progress(readiness() / 100, text=f"Readiness {readiness()}%")
    st.markdown(f"**{days_left()} days** to US release · UK {D.RELEASE_UK}")
    focus_names = ["None"] + [c["n"] for c in D.CHARS]
    focus_n = st.selectbox("Highlight a character on the roadmap", focus_names)
    focus = next((c["id"] for c in D.CHARS if c["n"] == focus_n), None)
    with st.expander("Add your own images"):
        st.write("Upload images you have the rights to use. Name each file after a "
                 "character id (e.g. `steve.png`) or `logo.png`. They last for this session; "
                 "for permanent ones, drop them in `assets/`.")
        st.code(", ".join(c["id"] for c in D.CHARS), language=None)
        ups = st.file_uploader("Images", type=[e[1:] for e in IMG_EXT], accept_multiple_files=True,
                               label_visibility="collapsed")
        for f in ups or []:
            st.session_state.uploads[Path(f.name).stem.lower()] = to_uri(f.getvalue(), f.name)

titles_json = [{k: t[k] for k in ("id", "t", "short", "y", "k", "min", "approx", "s", "c", "o",
                                  "p", "tier", "col", "ch", "why", "clue")} for t in D.TITLES]

# ---------------------------------------------------------------- pages
if page == "Command Deck":
    ticker = "  ◆  ".join([
        "Endgame: Encore adds four new scenes that bridge into Doomsday",
        "VisionQuest finale: Doom finds Wanda under Mount Wundagore",
        "Brand New Day re-release: Strange warns the multiverse is collapsing",
        "Final trailer: Steve Rogers, Peggy and their teenage son",
        "Doom deploys Sentinels against Avengers, X-Men and Fantastic Four",
        f"Sequel: {D.SEQUEL}"])
    render("hero.html", 560, LOGO=logo_html(), READY=str(readiness()),
           WATCHED=str(len(st.session_state.watched)), TOTAL=str(len(D.TITLES)), TICKER=ticker)

    ess = [t for t in D.TITLES if t["p"] >= 85]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Days to release", days_left())
    c2.metric("Essential titles", len(ess), f"{hm(sum(t['min'] for t in ess))} watch time", delta_color="off")
    c3.metric("Characters tracked", len(D.CHARS))
    c4.metric("Your readiness", f"{readiness()}%",
              f"{len(st.session_state.watched)} of {len(D.TITLES)} watched", delta_color="off")

    roster = [{"n": c["n"], "tm": c["tm"], "col": c["col"], "img": thumb(c["id"], 180, 240)}
              for c in D.CHARS]
    if any(r["img"] for r in roster):
        section("The roster", "Everyone confirmed or set up for Doomsday. Hover to pause.")
        render("reel.html", 300, DATA=roster)

    section("Threat priority matrix", "Every title's score split into its three parts. "
            "Click the legend to isolate one.")
    top = sorted(D.TITLES, key=lambda t: t["p"])[-14:]
    fig = go.Figure()
    for key, name, col, mx in (("s", "Story setup", "#ff2e4d", 50), ("c", "Characters", "#ffc83d", 30),
                               ("o", "Official weight", "#39ff88", 20)):
        fig.add_bar(y=[t["short"] for t in top], x=[t[key] for t in top], name=name, orientation="h",
                    marker=dict(color=col, line=dict(color="#05040a", width=1.5)),
                    hovertemplate="%{y}: %{x}/" + str(mx) + "<extra>" + name + "</extra>")
    fig.update_layout(barmode="stack", height=520, margin=dict(l=10, r=40, t=10, b=10),
                      legend=dict(orientation="h", y=1.04, x=0), xaxis=dict(range=[0, 100], gridcolor="#221c38",
                      title="Priority score"), yaxis=dict(gridcolor="rgba(0,0,0,0)"), **PLOT_BG)
    for t in top:
        fig.add_annotation(x=t["p"] + 1, y=t["short"], text=f"<b>{t['p']}</b>", showarrow=False,
                           xanchor="left", font=dict(color=t["col"], family="Orbitron", size=13))
    a, b = st.columns([1.5, 1])
    a.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    labels, parents, values, colors = [], [], [], []
    for _, name, col in D.TIERS:
        items = [t for t in D.TITLES if t["tier"] == name]
        if not items:
            continue
        labels.append(name); parents.append(""); values.append(sum(t["p"] for t in items)); colors.append(col)
        for t in items:
            labels.append(t["short"]); parents.append(name); values.append(t["p"]); colors.append(col)
    sb = go.Figure(go.Sunburst(labels=labels, parents=parents, values=values, branchvalues="total",
                               marker=dict(colors=colors, line=dict(color="#05040a", width=2)),
                               insidetextfont=dict(family="Rajdhani", size=14, color="#0a0814"),
                               hovertemplate="%{label}: %{value} pts<extra></extra>"))
    sb.update_layout(height=520, margin=dict(l=0, r=0, t=10, b=0), **PLOT_BG)
    b.plotly_chart(sb, use_container_width=True, config={"displayModeBar": False})
    st.caption(D.SCORING)

elif page == "Roadmap":
    section("The roadmap", "An energy route through every title. The tour travels node to node "
            "on its own; click any hexagon to jump. Bigger, glowing nodes count for more.")
    render("roadmap.html", 960, scrolling=True,
           DATA={"titles": titles_json, "watched": sorted(st.session_state.watched),
                 "chars": chars_payload(), "focus": focus})

elif page == "Hero Files":
    section("Hero files", "Tilt a card with your mouse, tap it to flip to that hero's homework. "
            "Add your own photos from the sidebar to replace the animated emblems.")
    cards = []
    for c in D.CHARS:
        ts = D.titles_for(c["id"])
        cards.append(c | {"img": find_image(ASSETS / "characters", c["id"]),
                          "titles": [{k: t[k] for k in ("id", "t", "p", "col", "min")} for t in ts]})
    rows = math.ceil(len(cards) / 4)
    render("cards.html", min(rows * 350 + 120, 2900), scrolling=True,
           DATA={"chars": cards, "teams": D.TEAMS, "watched": sorted(st.session_state.watched)})

elif page == "Multiverse":
    section("The multiverse", "Drag to spin. Heroes orbit their home reality; green lines show who "
            "Doom has already taken.")
    centers = {"616": (0, 0, 6), "828": (6, 3, -2), "10005": (-6, 3, -2), "TVA": (0, -6, -2), "Void": (-6, 3, -2)}
    ecols = {"616": "#ff2e4d", "828": "#2f8cff", "10005": "#ffc83d", "TVA": "#39ff88"}
    fig = go.Figure()
    for (name, col, desc), key in zip(D.EARTHS, ["616", "828", "10005", "TVA"]):
        x, y, z = centers[key]
        fig.add_scatter3d(x=[x], y=[y], z=[z], mode="markers+text", text=[f"<b>{name}</b>"],
                          textposition="top center", textfont=dict(color=col, size=16, family="Orbitron"),
                          marker=dict(size=34, color=col, opacity=.35, line=dict(color=col, width=2)),
                          hovertext=desc, hoverinfo="text", showlegend=False)
    fig.add_scatter3d(x=[0], y=[0], z=[0], mode="markers+text", text=["<b>DOOM</b>"], textposition="bottom center",
                      textfont=dict(color="#39ff88", size=18, family="Orbitron"),
                      marker=dict(size=22, color="#0b3d24", symbol="diamond", line=dict(color="#39ff88", width=4)),
                      hovertext="Victor von Doom: origin unknown", hoverinfo="text", showlegend=False)
    groups = {}
    for i, c in enumerate(D.CHARS):
        if c["id"] == "doom":
            continue
        key = c["e"] if c["e"] in centers else "616"
        cx, cy, cz = centers[key]
        a, b2 = i * 2.39996, math.acos(1 - 2 * ((i * 0.618) % 1))
        r = 2.4
        x, y, z = cx + r * math.sin(b2) * math.cos(a), cy + r * math.sin(b2) * math.sin(a), cz + r * math.cos(b2)
        if c["tm"] == "Taken by Doom":
            x, y, z = x * .45, y * .45, z * .45
            fig.add_scatter3d(x=[x, 0], y=[y, 0], z=[z, 0], mode="lines", line=dict(color="#39ff88", width=4),
                              hoverinfo="skip", showlegend=False)
        else:
            fig.add_scatter3d(x=[x, cx], y=[y, cy], z=[z, cz], mode="lines",
                              line=dict(color=c["col"], width=2), opacity=.35, hoverinfo="skip", showlegend=False)
        g = groups.setdefault(c["tm"], {"x": [], "y": [], "z": [], "t": [], "col": c["col"]})
        g["x"].append(x); g["y"].append(y); g["z"].append(z); g["t"].append(f"{c['n']}<br>{c['a']}")
    for tm, g in groups.items():
        fig.add_scatter3d(x=g["x"], y=g["y"], z=g["z"], mode="markers", name=tm, hovertext=g["t"], hoverinfo="text",
                          marker=dict(size=9, color=g["col"], line=dict(color="#fff", width=1)))
    ax = dict(showbackground=False, showgrid=False, zeroline=False, showticklabels=False, title="", visible=False)
    fig.update_layout(height=640, margin=dict(l=0, r=0, t=0, b=0), scene=dict(xaxis=ax, yaxis=ax, zaxis=ax,
                      camera=dict(eye=dict(x=1.25, y=0, z=.55)), bgcolor="rgba(0,0,0,0)"),
                      legend=dict(orientation="h", y=0.02, x=0, font=dict(size=14)),
                      hoverlabel=dict(bgcolor="#0d0b1c", font=dict(family="Rajdhani", size=15)), **PLOT_BG)
    spin = """
    var gd=document.getElementById('{plot_id}'),t=0,run=!matchMedia('(prefers-reduced-motion:reduce)').matches;
    gd.on('plotly_relayouting',function(){run=false});
    (function rot(){if(run){t+=0.004;Plotly.relayout(gd,{'scene.camera.eye':{x:1.25*Math.cos(t),y:1.25*Math.sin(t),z:0.55+0.2*Math.sin(t*1.7)}});}
     setTimeout(rot,60);})();
    """
    html = fig.to_html(full_html=True, include_plotlyjs=True, post_script=spin,
                       config={"displayModeBar": False}, div_id="mv")
    html = html.replace("<body>", '<body style="margin:0;background:transparent">')
    components.html(html, height=650)
    cols = st.columns(4)
    for col_, (name, colr, desc) in zip(cols, D.EARTHS):
        members = [c["n"] for c in D.CHARS if c["e"] == name.replace("Earth-", "")
                   or (name == "Earth-10005" and c["e"] == "Void")]
        col_.markdown(f'<div class="earthcard" style="--c:{colr}"><b>{name}</b><p>{desc}</p>'
                      f'<p style="color:#bfbde0;font-size:15px">{", ".join(members[:9])}'
                      f'{"…" if len(members) > 9 else ""}</p></div>', unsafe_allow_html=True)

elif page == "Prediction Lab":
    section("Prediction lab", "Official intel on the left. On the right, my own odds. Guesses, not leaks.")
    render("predictions.html", 940, scrolling=True, DATA={"facts": D.CONFIRMED, "preds": D.PREDICTIONS})

elif page == "Mission Planner":
    section("Mission planner", "Set your hours. The planner fills them with the highest-value titles, "
            "orders them for viewing and spreads them over the days left. Tick what you've watched.")
    a, b = st.columns([1, 2])
    with a:
        hours = st.slider("Hours you can spend", 3, 60, 14)
        per_day = st.slider("Max hours per day", 1, 8, 3)
    cap = hours * 60
    picked, used = [], 0
    for t in sorted(D.TITLES, key=lambda t: -t["p"]):
        if used + t["min"] <= cap:
            picked.append(t); used += t["min"]
    plan = [t for t in D.TITLES if t in picked]  # story order
    cover = round(sum(t["p"] for t in picked) / sum(t["p"] for t in D.TITLES) * 100)
    with a:
        st.metric("Titles in plan", len(plan), f"{hm(used)} total", delta_color="off")
        st.metric("Priority coverage", f"{cover}%")
        if not all(t in picked for t in D.TITLES if t["p"] >= 85):
            st.warning("Add a few hours to fit every Essential title.")
    with b:
        rows = [{"Watched": t["id"] in st.session_state.watched, "Title": t["t"], "Priority": t["p"],
                 "Tier": t["tier"], "Time": ("≈" if t["approx"] else "") + hm(t["min"])} for t in plan]
        edited = st.data_editor(rows, hide_index=True, use_container_width=True, key="plan_editor",
                                disabled=["Title", "Priority", "Tier", "Time"],
                                column_config={"Priority": st.column_config.ProgressColumn(
                                    "Priority", min_value=0, max_value=100, format="%d")})
        changed = False
        for t, row in zip(plan, edited):
            if row["Watched"] and t["id"] not in st.session_state.watched:
                st.session_state.watched.add(t["id"]); changed = True
            if not row["Watched"] and t["id"] in st.session_state.watched:
                st.session_state.watched.discard(t["id"]); changed = True
        if changed:
            save_watched(); st.rerun()

    # schedule across days
    start = datetime.combine(date.today(), datetime.min.time()) + timedelta(hours=19)
    day, mins_today, sched = 0, 0, []
    for t in plan:
        left = t["min"]
        while left > 0:
            room = per_day * 60 - mins_today
            if room <= 0:
                day += 1; mins_today = 0; continue
            chunk = min(room, left)
            s = start + timedelta(days=day, minutes=mins_today)
            sched.append((t, s, s + timedelta(minutes=chunk), mins_today))
            mins_today += chunk; left -= chunk
    if sched:
        last_day = sched[-1][1].date()
        on_time = last_day < D.RELEASE.date()
        fig = go.Figure()
        clock0 = datetime(2000, 1, 1, 19)
        for t, s, e, off in sched:
            fig.add_bar(x=[(e - s).total_seconds() * 1000], base=[clock0 + timedelta(minutes=off)],
                        y=[s.strftime("%a %d %b")], orientation="h",
                        marker=dict(color=t["col"], line=dict(color="#05040a", width=2)),
                        text=t["short"], textposition="inside", insidetextanchor="middle",
                        textfont=dict(color="#0a0814", family="Rajdhani", size=13),
                        hovertemplate=f"{t['t']}<br>%{{base|%H:%M}}<extra></extra>", showlegend=False)
        fig.update_layout(height=max(260, 52 * len({s.date() for _, s, _, _ in sched}) + 90),
                          margin=dict(l=10, r=10, t=30, b=10), barmode="overlay",
                          xaxis=dict(type="date", tickformat="%H:%M", gridcolor="#221c38"),
                          yaxis=dict(autorange="reversed"), **PLOT_BG,
                          title=dict(text="Evening schedule from 7 pm" + ("" if on_time else
                                     "  ·  runs past release day, raise hours per day"),
                                     font=dict(family="Orbitron", size=15,
                                               color="#39ff88" if on_time else "#ffc83d")))
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    txt = "MY DOOMSDAY WATCH PLAN\n" + "\n".join(
        f"{i+1}. {t['t']} ({t['p']}%, {hm(t['min'])})" for i, t in enumerate(plan))
    c1, c2 = st.columns([1, 1])
    c1.download_button("Download plan (.txt)", txt, file_name="doomsday_plan.txt")
    if c2.button("Clear watched log"):
        st.session_state.watched = set(); save_watched(); st.rerun()

# ---------------------------------------------------------------- footer
with st.expander("Sources and how scores work"):
    st.write(D.SCORING + " Predictions and scores are editorial judgement; runtimes marked ≈ are estimates.")
    for name, url in D.SOURCES:
        st.markdown(f"- [{name}]({url})")
    st.caption("Fan-made and unofficial, for private academic use. Character names, titles and any "
               "character images belong to their respective owners; images in assets/ were supplied "
               "by the project owner.")
