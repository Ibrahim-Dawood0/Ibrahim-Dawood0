import html
import json
import os
import shutil
import subprocess
import urllib.request

# === Portfolio Identity: Obsidian & Warm Gold ===
WIDTH = 960

BG_CARD = "#0D0F15"
BG_PANEL = "#12151E"
BG_INNER = "#171B26"
BORDER_SUBTLE = "#232734"

GOLD = "#E2B46E"
GOLD_LIGHT = "#F5D79E"
GOLD_DIM = "#8C6A35"
GOLD_DARK = "#5C3A11"

TEXT_PRIMARY = "#F4F1EA"
TEXT_SECONDARY = "#B4B8C5"
TEXT_MUTED = "#737887"

GREEN = "#34D399"
GREEN_BG = "#0A1F18"
AMBER = "#E2B46E"
AMBER_BG = "#1E170B"
EMPTY_CELL = "#161822"

FONT_DEFS = """
    .serif{font-family:Georgia,"Playfair Display","Times New Roman",serif;}
    .sans{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;}
    .mono,.px{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;}
    @keyframes pulseDot{0%,100%{opacity:1}50%{opacity:.35}}
    .blink{animation:pulseDot 2.2s ease-in-out infinite}
""".strip()


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def est_mono_w(text: str, size: float = 10.5) -> float:
    return len(text) * size * 0.615


def est_sans_w(text: str, size: float = 12.0) -> float:
    total = 0.0
    for ch in text:
        if ch in "iltfjrI.,:;!'| ":
            total += 0.34
        elif ch in "mwMW@%&—":
            total += 0.80
        elif ch.isupper():
            total += 0.66
        else:
            total += 0.54
    return total * size


def fetch_graphql_user(query: str, login: str, user_agent: str) -> dict:
    """Fetch GitHub GraphQL user data via JSON cache, GITHUB_TOKEN, or the `gh` CLI."""
    json_path = os.getenv("GRAPHQL_JSON_PATH", "").strip()
    if json_path:
        with open(json_path, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
    else:
        token = os.getenv("GITHUB_TOKEN", "").strip()
        if token:
            req = urllib.request.Request(
                "https://api.github.com/graphql",
                data=json.dumps({"query": query, "variables": {"login": login}}).encode("utf-8"),
                headers={
                    "Authorization": f"Bearer {token}",
                    "Content-Type": "application/json",
                    "User-Agent": user_agent,
                },
            )
            with urllib.request.urlopen(req) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        else:
            gh_bin = shutil.which("gh")
            if not gh_bin:
                raise RuntimeError("Missing GITHUB_TOKEN environment variable and `gh` CLI is not installed.")
            raw = subprocess.check_output(
                [gh_bin, "api", "graphql", "-f", f"query={query}", "-F", f"login={login}"],
                text=True,
            )
            data = json.loads(raw)

    if "errors" in data:
        raise RuntimeError(data["errors"])
    return data["data"]["user"]


def wrap_svg_card(
    uid: str,
    height: int,
    aria_label: str,
    body: str,
    extra_styles: str = "",
    extra_defs: str = "",
    spine: bool = True,
    glow_cx: str = "14%",
    glow_cy: str = "16%",
) -> str:
    """Wrap card body in a transparent-corner Obsidian & Warm Gold SVG shell."""
    spine_svg = (
        f'<rect x="1.5" y="24" width="3.5" height="{height - 48}" rx="1.75" fill="url(#goldBar-{uid})"/>'
        if spine
        else ""
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{esc(aria_label)}">
<defs>
  <style>
{FONT_DEFS}
{extra_styles}
  </style>
  <clipPath id="clip-{uid}">
    <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="14" ry="14"/>
  </clipPath>
  <pattern id="grid-{uid}" width="24" height="24" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="0.8" fill="#272B3B" opacity="0.52"/>
  </pattern>
  <linearGradient id="borderGrad-{uid}" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{GOLD}" stop-opacity="0.72"/>
    <stop offset="35%" stop-color="{BORDER_SUBTLE}" stop-opacity="0.95"/>
    <stop offset="100%" stop-color="{GOLD_DIM}" stop-opacity="0.45"/>
  </linearGradient>
  <radialGradient id="glow-{uid}" cx="{glow_cx}" cy="{glow_cy}" r="58%">
    <stop offset="0%" stop-color="{GOLD}" stop-opacity="0.11"/>
    <stop offset="100%" stop-color="{BG_CARD}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="goldBar-{uid}" x1="0%" y1="0%" x2="0%" y2="100%">
    <stop offset="0%" stop-color="{GOLD_LIGHT}"/>
    <stop offset="50%" stop-color="{GOLD}"/>
    <stop offset="100%" stop-color="{GOLD_DIM}"/>
  </linearGradient>
{extra_defs}
</defs>

<g clip-path="url(#clip-{uid})">
  <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" fill="{BG_CARD}"/>
  <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" fill="url(#grid-{uid})"/>
  <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" fill="url(#glow-{uid})"/>
  {spine_svg}
  <path d="M 16 14 L 28 14 M 16 14 L 16 26" stroke="{GOLD}" stroke-width="1.2" opacity="0.55" fill="none"/>
  <path d="M {WIDTH - 16} {height - 14} L {WIDTH - 28} {height - 14} M {WIDTH - 16} {height - 14} L {WIDTH - 16} {height - 26}" stroke="{GOLD}" stroke-width="1.2" opacity="0.55" fill="none"/>
{body}
</g>

<rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="14" ry="14" fill="none" stroke="url(#borderGrad-{uid})" stroke-width="1.2"/>
</svg>'''


def top_header(
    index_label: str,
    cmd: str,
    badge: str = "",
    badge_color: str = GREEN,
    badge_bg: str = GREEN_BG,
    y: int = 24,
) -> str:
    """Render standard [index] $ command header and optional right status badge."""
    idx_w = max(34, int(est_mono_w(index_label, 11.5) + 18))
    parts = [
        f'<rect x="32" y="{y}" width="{idx_w}" height="22" rx="5" fill="#1C170D" stroke="{GOLD_DIM}" stroke-width="1"/>',
        f'<text x="{32 + idx_w / 2:.1f}" y="{y + 15}" text-anchor="middle" class="mono" fill="{GOLD}" font-size="11.5" font-weight="700">{esc(index_label)}</text>',
        f'<text x="{32 + idx_w + 12}" y="{y + 15}" class="mono" fill="{TEXT_MUTED}" font-size="11.5">$ {esc(cmd)}</text>',
    ]
    if badge:
        bw = max(142, est_mono_w(badge, 10.0) + 34)
        bx = 928 - bw
        parts.extend([
            f'<rect x="{bx:.1f}" y="{y - 1}" width="{bw:.1f}" height="24" rx="12" fill="{badge_bg}" stroke="{badge_color}" stroke-width="1"/>',
            f'<circle cx="{bx + 14:.1f}" cy="{y + 11}" r="3.4" fill="{badge_color}" class="blink"/>',
            f'<text x="{bx + 25:.1f}" y="{y + 14.5}" class="mono" fill="{badge_color}" font-size="10" font-weight="700">{esc(badge)}</text>',
        ])
    return "\n  ".join(parts)


def render_pills(
    items: list[str],
    x_start: float,
    y_start: float,
    max_x: float,
    font_size: float = 10.2,
    height: int = 23,
    gap_x: float = 7.0,
    gap_y: float = 7.0,
    pad_x: float = 16.0,
    fill: str = BG_PANEL,
    stroke: str = BORDER_SUBTLE,
    text_color: str = TEXT_PRIMARY,
) -> tuple[str, float]:
    """Lay out monospace pills with automatic line wrapping within max_x."""
    cx = float(x_start)
    cy = float(y_start)
    out = []
    for label in items:
        pw = round(est_mono_w(label, font_size) + pad_x, 1)
        if cx > x_start and cx + pw > max_x:
            cx = float(x_start)
            cy += height + gap_y
        out.append(
            f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{pw:.1f}" height="{height}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
            f'<text x="{cx + pw / 2:.1f}" y="{cy + height * 0.68:.1f}" text-anchor="middle" class="mono" fill="{text_color}" font-size="{font_size}">{esc(label)}</text>'
        )
        cx += pw + gap_x
    return "\n  ".join(out), cy + height
