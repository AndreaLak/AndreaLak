"""Builds the animated terminal SVGs used by README.md. Run: python3 assets/make_svgs.py"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent
W = 840
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
# One dark palette: GitHub picks light/dark images by OS setting, not by its own theme, so a single
# solid terminal panel is the only version readable for every visitor.
BG, LINE, TEXT, DIM, SOFT, GREEN, OK, AMBER = (
    "#0d1117", "#30363d", "#e6edf3", "#8d96a0", "#c9d1d9", "#7ee787", "#3fb950", "#d29922")

STYLE = f"""<style>
text{{font-family:{FONT}}}
.f{{opacity:0;animation:in .25s ease-out forwards}}
.fill{{transform:scaleX(0);transform-box:fill-box;animation:fill .9s ease-out forwards}}
.scan{{animation:scan 1.6s ease-in-out infinite}}
.cur{{animation:blink 1s steps(1) infinite}}
@keyframes in{{to{{opacity:1}}}}
@keyframes fill{{to{{transform:scaleX(1)}}}}
@keyframes scan{{from{{transform:translateX(-40px)}}to{{transform:translateX(100px)}}}}
@keyframes blink{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.f,.fill{{animation:none;opacity:1;transform:none}}.scan,.cur{{animation:none}}}}
</style>"""


def svg(h, body, label, top=0, round_edge=None):
    """round_edge: 'top' or 'bottom' rounds only that edge, so stacked images read as one terminal."""
    h += top
    bg = f'<rect width="{W}" height="{h}" rx="12" fill="{BG}"/>' if round_edge else ""
    square_y = h / 2 if round_edge == "top" else 0
    bg += f'<rect y="{square_y}" width="{W}" height="{h / 2 if round_edge else h}" fill="{BG}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
            f'role="img" aria-label="{escape(label)}">{STYLE}{bg}'
            f'<g transform="translate(28,{top})">{body}</g></svg>')


def t(x, y, s, fill=None, size=14, weight=400, delay=None):
    cls = f' class="f" style="animation-delay:{delay}s"' if delay is not None else ""
    return f'<text x="{x}" y="{y}" fill="{fill or TEXT}" font-size="{size}" font-weight="{weight}"{cls}>{s}</text>'


def prompt(y, cmd, delay):
    return t(0, y, f'<tspan fill="{GREEN}">$</tspan> <tspan fill="{DIM}">{escape(cmd)}</tspan>', delay=delay)


def header():
    ok = f'<tspan fill="{GREEN}">[ ok ]</tspan>'
    rows = [("loading profile ...........", "Andrea Lacchè"),
            ("role ......................", "AI Engineer"),
            ("focus .....................", "agents · MCP servers · local-first AI")]
    b = prompt(24, "./andrea --boot", 0)
    for i, (k, v) in enumerate(rows):
        b += t(0, 52 + i * 26, f'{ok} <tspan fill="{DIM}">{k}</tspan> {escape(v)}', delay=round(0.4 + i * 0.3, 2))
    b += t(0, 130, f'{ok} <tspan fill="{DIM}">ready</tspan>', delay=1.3)
    b += t(0, 200, "Andrea Lacchè", size=44, weight=700, delay=1.6)
    b += t(0, 240, "I build AI systems that do real work: voice agents, MCP servers,", SOFT, 15, delay=1.7)
    b += t(0, 264, "LLM pipelines and local-first tools.", SOFT, 15, delay=1.7)
    b += prompt(320, "ls projects/", 2.0)
    b += f'<rect y="335" width="{W - 56}" height="1" fill="{LINE}"/>'
    return svg(336, b, top=24, round_edge="top", label="Andrea Lacchè, AI Engineer. Agents, MCP servers and local-first AI tools.")


def row(name, desc, state, delay):
    live = state == "live"
    b = f'<g class="f" style="animation-delay:{delay}s">'
    b += t(0, 46, escape(name), TEXT if live else SOFT, 17, 700)
    for i, line in enumerate(desc):
        b += t(190, 38 + i * 20 - (len(desc) - 1) * 10 + 4, escape(line), DIM, 13)
    b += f'<rect x="620" y="36" width="90" height="8" rx="4" fill="{LINE}"/>'
    if live:
        b += (f'<rect x="620" y="36" width="90" height="8" rx="4" fill="{OK}" class="fill" '
              f'style="animation-delay:{round(delay + 0.1, 2)}s"/>')
        b += t(732, 45, "open →", GREEN, 13)
    elif state == "building":
        b += (f'<svg x="620" y="36" width="90" height="8"><rect width="36" height="8" rx="4" '
              f'fill="{AMBER}" class="scan"/></svg>')
        b += t(732, 45, "building", AMBER, 13)
    else:
        b += t(732, 45, "queued", DIM, 13)
    b += f'</g><rect y="79" width="{W - 56}" height="1" fill="{LINE}"/>'
    return svg(80, b, f"{name} — {' '.join(desc)}")


def footer():
    b = prompt(40, "cat stack.txt", 3.4)
    b += t(0, 66, "TypeScript · Python · Swift · Next.js · Supabase · Vercel", SOFT, 14, delay=3.5)
    b += t(0, 88, "Anthropic · OpenAI · Gemini · MCP · Whisper · Claude Code", SOFT, 14, delay=3.5)
    b += t(0, 132, f'<tspan fill="{GREEN}">$</tspan> <tspan fill="{DIM}">open</tspan> '
                   f'<tspan fill="{GREEN}" text-decoration="underline">linkedin</tspan>', delay=3.7)
    b += f'<rect x="138" y="118" width="9" height="17" fill="{TEXT}" class="cur"/>'
    return svg(154, b, round_edge="bottom", label="Stack: TypeScript, Python, Swift, Next.js, Supabase, Vercel, Anthropic, OpenAI, Gemini, MCP, Whisper, Claude Code. Open LinkedIn.")


def files():
    return {
    "header.svg": header(),
    "row-pepitune.svg": row("pepitune/", ["AI that organises a whole Spotify library", "by genre, language and mood"], "live", 2.2),
    "row-voice-pill.svg": row("voice-pill/", ["Free, private dictation for Mac and Windows"], "live", 2.5),
    "row-agentic-os.svg": row("agentic-os/", ["A local-first cockpit over Claude Code,", "with a voice agent"], "building", 2.8),
    "row-work.svg": row("work/", ["MCP servers for Google Ads and Meta,", "and an analysis platform"], "queued", 3.1),
    "footer.svg": footer(),
    }


if __name__ == "__main__":
    for name, content in files().items():
        (OUT / name.replace(".svg", "-t3.svg")).write_text(content)
    print("wrote", len(files()), "files")
