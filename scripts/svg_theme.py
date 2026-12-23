import html
import json
import os
import shutil
import subprocess
import urllib.request

# === Portfolio Identity Presets ===
# Default "obsidian_studio" matches portfolio-next (`globals.css`, `BrandLogo.tsx`, `AuroraBackground.tsx`)
WIDTH = 960

THEME_PRESETS = {
    "obsidian_studio": {
        "bg_card": "#090D10",
        "bg_elev": "#10171D",
        "bg_hover": "#152129",
        "bg_inner": "#0B1116",
        "bg_deep": "#070B0E",
        "bg_tab": "#121A21",
        "border_subtle": "#1E2830",
        "border_strong": "#2C3A45",
        "gold": "#DDA15E",
        "gold_light": "#E9B97E",
        "gold_dim": "#8F6534",
        "gold_dark": "#4A341B",
        "teal": "#2A6F7D",
        "teal_light": "#46A1B3",
        "teal_dark": "#163840",
        "text_primary": "#F3F5F6",
        "text_secondary": "#98A8B3",
        "text_muted": "#64748B",
        "green": "#34D399",
        "green_bg": "#081C18",
        "amber_bg": "#1A140C",
        "teal_bg": "#0B1D22",
        "empty_cell": "#111920",
    },
    "midnight_carbon": {
        "bg_card": "#0B0D12",
        "bg_elev": "#12161F",
        "bg_hover": "#181E2A",
        "bg_inner": "#0D1017",
        "bg_deep": "#080A0E",
        "bg_tab": "#141924",
        "border_subtle": "#232938",
        "border_strong": "#313A4D",
        "gold": "#E2B46E",
        "gold_light": "#F5D79E",
        "gold_dim": "#8C6A35",
        "gold_dark": "#4F3A1A",
        "teal": "#3B8296",
        "teal_light": "#5AB0C7",
        "teal_dark": "#1A3F4A",
        "text_primary": "#F4F1EA",
        "text_secondary": "#A5AEBC",
        "text_muted": "#6F7785",
        "green": "#34D399",
        "green_bg": "#0A1F18",
        "amber_bg": "#1E170B",
        "teal_bg": "#0D2026",
        "empty_cell": "#151A24",
    },
    "petrol_abyss": {
        "bg_card": "#061116",
        "bg_elev": "#0B1C24",
        "bg_hover": "#112833",
        "bg_inner": "#08161C",
        "bg_deep": "#040C10",
        "bg_tab": "#0E222B",
        "border_subtle": "#1A333F",
        "border_strong": "#264757",
        "gold": "#E4AC66",
        "gold_light": "#F2C88E",
        "gold_dim": "#8E6838",
        "gold_dark": "#4B361B",
        "teal": "#2E8A99",
        "teal_light": "#56B9C9",
        "teal_dark": "#14434B",
        "text_primary": "#F1F6F8",
        "text_secondary": "#96B3BE",
        "text_muted": "#5E7C87",
        "green": "#34D399",
        "green_bg": "#07201B",
        "amber_bg": "#1B150C",
        "teal_bg": "#0A232B",
        "empty_cell": "#0E2028",
    },
}


def resolve_theme() -> dict[str, str]:
    preset_name = os.getenv("PROFILE_THEME", "obsidian_studio").strip()
    theme = dict(THEME_PRESETS.get(preset_name, THEME_PRESETS["obsidian_studio"]))
    raw_overrides = os.getenv("PROFILE_THEME_OVERRIDES", "").strip()
    if raw_overrides:
        try:
            overrides = json.loads(raw_overrides)
            if isinstance(overrides, dict):
                for k, v in overrides.items():
                    if k in theme and isinstance(v, str) and v.strip():
                        theme[k] = v.strip()
        except json.JSONDecodeError:
            pass
    return theme


ACTIVE_THEME = resolve_theme()

BG_CARD = ACTIVE_THEME["bg_card"]
BG_ELEV = ACTIVE_THEME["bg_elev"]
BG_PANEL = ACTIVE_THEME["bg_elev"]
BG_HOVER = ACTIVE_THEME["bg_hover"]
BG_INNER = ACTIVE_THEME["bg_inner"]
BG_DEEP = ACTIVE_THEME["bg_deep"]
BG_TAB = ACTIVE_THEME["bg_tab"]

BORDER_SUBTLE = ACTIVE_THEME["border_subtle"]
BORDER_STRONG = ACTIVE_THEME["border_strong"]

GOLD = ACTIVE_THEME["gold"]
GOLD_LIGHT = ACTIVE_THEME["gold_light"]
GOLD_DIM = ACTIVE_THEME["gold_dim"]
GOLD_DARK = ACTIVE_THEME["gold_dark"]

TEAL = ACTIVE_THEME["teal"]
TEAL_LIGHT = ACTIVE_THEME["teal_light"]
TEAL_DARK = ACTIVE_THEME["teal_dark"]

TEXT_PRIMARY = ACTIVE_THEME["text_primary"]
TEXT_SECONDARY = ACTIVE_THEME["text_secondary"]
TEXT_MUTED = ACTIVE_THEME["text_muted"]

GREEN = ACTIVE_THEME["green"]
GREEN_BG = ACTIVE_THEME["green_bg"]
AMBER = ACTIVE_THEME["gold"]
AMBER_BG = ACTIVE_THEME["amber_bg"]
TEAL_BG = ACTIVE_THEME["teal_bg"]
EMPTY_CELL = ACTIVE_THEME["empty_cell"]

FONT_DEFS = """
    .serif{font-family:"Fraunces",Georgia,"Times New Roman",serif;}
    .sans{font-family:"Plus Jakarta Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;}
    .mono,.px{font-family:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;}
    @keyframes pulseDot{0%,100%{opacity:1}50%{opacity:.4}}
    @keyframes pingRing{0%{transform:scale(1);opacity:.78}75%,100%{transform:scale(2.5);opacity:0}}
    @keyframes haloBreath{0%,100%{opacity:.85}50%{opacity:.45}}
    @keyframes dustTwinkle{0%,100%{opacity:.18}50%{opacity:.78}}
    @keyframes sheenSweep{0%{transform:translateX(-180px)}65%,100%{transform:translateX(1140px)}}
    @keyframes dashFlow{from{stroke-dashoffset:24}to{stroke-dashoffset:0}}
    @keyframes spinSlow{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}
    @keyframes spinRev{from{transform:rotate(360deg)}to{transform:rotate(0deg)}}
    .blink{animation:pulseDot 2.4s ease-in-out infinite}
    .ping-ring{animation:pingRing 2.2s cubic-bezier(0,0,.2,1) infinite}
    .halo-breath{animation:haloBreath 5.5s ease-in-out infinite}
    .dash-flow{stroke-dasharray:4 4;animation:dashFlow 1.1s linear infinite}
    .spin-slow{animation:spinSlow 54s linear infinite}
    .spin-rev{animation:spinRev 48s linear infinite}
""".strip()

DUST_SPECKS = [
    (0.08, 0.22, 1.0, True, 0.0, 3.8),
    (0.18, 0.78, 0.85, False, 0.9, 4.4),
    (0.27, 0.14, 1.1, False, 1.7, 3.5),
    (0.39, 0.86, 0.9, True, 0.5, 4.9),
    (0.52, 0.19, 0.85, False, 2.2, 4.1),
    (0.64, 0.81, 1.05, True, 1.1, 3.7),
    (0.76, 0.16, 0.9, False, 2.7, 4.6),
    (0.87, 0.68, 1.1, True, 0.4, 3.9),
    (0.93, 0.30, 0.85, False, 1.9, 4.3),
    (0.13, 0.52, 0.8, False, 2.4, 5.1),
]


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
                [gh_bin, "api", "graphql", "--input", "-"],
                input=json.dumps({"query": query, "variables": {"login": login}}),
                text=True,
            )
            data = json.loads(raw)

    if "errors" in data:
        raise RuntimeError(data["errors"])
    return data["data"]["user"]


def render_brand_mark(x: float, y: float, uid: str, size: float = 28.0) -> str:
    """Render portfolio-next 'ID' BrandLogo SVG scaled cleanly to `size`."""
    scale = size / 40.0
    return f"""<g transform="translate({x}, {y}) scale({scale:.4f})">
    <rect x="1.5" y="1.5" width="37" height="37" rx="10" fill="{BG_INNER}" stroke="url(#idFrame-{uid})" stroke-width="1.35"/>
    <rect x="7.5" y="10.5" width="4.4" height="19" rx="1.1" fill="{TEXT_PRIMARY}"/>
    <path d="M15.6 10.5H22.4C29.1 10.5 33.4 14.3 33.4 20C33.4 25.7 29.1 29.5 22.4 29.5H15.6V25.4H22C26.4 25.4 29 23.3 29 20C29 16.7 26.4 14.6 22 14.6H15.6V10.5Z" fill="{GOLD}"/>
    <path d="M15.6 16.3H19.4L23.1 20L19.4 23.7H15.6V16.3Z" fill="{TEAL_LIGHT}"/>
  </g>"""


def render_dust_field(width: int, height: int) -> str:
    out = []
    for xp, yp, r, is_gold, delay, dur in DUST_SPECKS:
        cx = round(xp * width, 1)
        cy = round(yp * height, 1)
        fill = GOLD if is_gold else TEXT_PRIMARY
        out.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" '
            f'style="animation:dustTwinkle {dur}s ease-in-out infinite {delay}s"/>'
        )
    return "\n  ".join(out)


def wrap_svg_card(
    uid: str,
    height: int,
    aria_label: str,
    body: str,
    extra_styles: str = "",
    extra_defs: str = "",
    spine: bool = True,
    glow_cx: str = "84%",
    glow_cy: str = "16%",
    teal_cx: str = "14%",
    teal_cy: str = "86%",
    width: int = WIDTH,
    top_sheen: bool = True,
) -> str:
    """Wrap card body in an animated Obsidian Studio + Gold + Petrol Teal SVG shell."""
    spine_svg = (
        f'<rect x="1.5" y="22" width="3" height="{height - 44}" rx="1.5" fill="url(#accentSpine-{uid})"/>'
        if spine
        else ""
    )
    sheen_svg = (
        f'<rect x="0" y="1" width="160" height="1.5" fill="url(#sheenGrad-{uid})" '
        f'style="animation:sheenSweep 7.5s cubic-bezier(.4,0,.2,1) infinite 1.2s"/>'
        if top_sheen
        else ""
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(aria_label)}">
<defs>
  <style>
{FONT_DEFS}
{extra_styles}
  </style>
  <clipPath id="clip-{uid}">
    <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="16" ry="16"/>
  </clipPath>
  <pattern id="grid-{uid}" width="64" height="64" patternUnits="userSpaceOnUse">
    <path d="M 64 0 L 0 0 0 64" fill="none" stroke="{TEXT_PRIMARY}" stroke-width="0.6" stroke-opacity="0.045"/>
  </pattern>
  <linearGradient id="borderGrad-{uid}" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{TEAL}" stop-opacity="0.72"/>
    <stop offset="48%" stop-color="{GOLD}" stop-opacity="0.52"/>
    <stop offset="100%" stop-color="{TEAL}" stop-opacity="0.65"/>
  </linearGradient>
  <linearGradient id="idFrame-{uid}" x1="2" y1="2" x2="38" y2="38" gradientUnits="userSpaceOnUse">
    <stop offset="0%" stop-color="{TEAL_LIGHT}" stop-opacity="0.95"/>
    <stop offset="55%" stop-color="{GOLD}" stop-opacity="0.7"/>
    <stop offset="100%" stop-color="{TEAL}" stop-opacity="0.85"/>
  </linearGradient>
  <radialGradient id="glowGold-{uid}" cx="{glow_cx}" cy="{glow_cy}" r="54%">
    <stop offset="0%" stop-color="{GOLD}" stop-opacity="0.14"/>
    <stop offset="52%" stop-color="{GOLD}" stop-opacity="0.04"/>
    <stop offset="100%" stop-color="{BG_CARD}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glowTeal-{uid}" cx="{teal_cx}" cy="{teal_cy}" r="56%">
    <stop offset="0%" stop-color="{TEAL}" stop-opacity="0.22"/>
    <stop offset="50%" stop-color="{TEAL}" stop-opacity="0.06"/>
    <stop offset="100%" stop-color="{BG_CARD}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="accentSpine-{uid}" x1="0%" y1="0%" x2="0%" y2="100%">
    <stop offset="0%" stop-color="{TEAL_LIGHT}"/>
    <stop offset="50%" stop-color="{GOLD}"/>
    <stop offset="100%" stop-color="{TEAL}"/>
  </linearGradient>
  <linearGradient id="sheenGrad-{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{GOLD}" stop-opacity="0"/>
    <stop offset="50%" stop-color="{GOLD_LIGHT}" stop-opacity="0.75"/>
    <stop offset="100%" stop-color="{TEAL_LIGHT}" stop-opacity="0"/>
  </linearGradient>
{extra_defs}
</defs>

<g clip-path="url(#clip-{uid})">
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" fill="{BG_CARD}"/>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" fill="url(#grid-{uid})"/>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" fill="url(#glowTeal-{uid})" class="halo-breath"/>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" fill="url(#glowGold-{uid})" class="halo-breath" style="animation-delay:2.6s"/>
  {render_dust_field(width, height)}
  {spine_svg}
  {sheen_svg}
  <path d="M 16 14 L 27 14 M 16 14 L 16 25" stroke="{TEAL_LIGHT}" stroke-width="1.2" opacity="0.55" fill="none"/>
  <path d="M {width - 16} {height - 14} L {width - 27} {height - 14} M {width - 16} {height - 14} L {width - 16} {height - 25}" stroke="{GOLD}" stroke-width="1.2" opacity="0.55" fill="none"/>
{body}
</g>

<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="16" ry="16" fill="none" stroke="url(#borderGrad-{uid})" stroke-width="1.25"/>
</svg>'''


def live_badge(
    x_right: float,
    y: float,
    text: str,
    color: str = GREEN,
    bg: str = GREEN_BG,
) -> str:
    """Render an animated ping-ripple status pill aligned to x_right."""
    bw = max(144, est_mono_w(text, 9.8) + 36)
    bx = x_right - bw
    cx = bx + 15
    cy = y + 12
    return (
        f'<rect x="{bx:.1f}" y="{y}" width="{bw:.1f}" height="24" rx="12" fill="{bg}" stroke="{color}" stroke-opacity="0.55" stroke-width="1"/>\n'
        f'  <g transform="translate({cx:.1f}, {cy:.1f})">\n'
        f'    <circle cx="0" cy="0" r="3.4" fill="{color}" class="ping-ring"/>\n'
        f'    <circle cx="0" cy="0" r="3.4" fill="{color}"/>\n'
        f'  </g>\n'
        f'  <text x="{bx + 26:.1f}" y="{y + 15.5}" class="mono" fill="{color}" font-size="9.8" font-weight="700">{esc(text)}</text>'
    )


def top_header(
    index_label: str,
    cmd: str,
    badge: str = "",
    badge_color: str = GREEN,
    badge_bg: str = GREEN_BG,
    y: int = 22,
) -> str:
    """Render portfolio-style // index | cmd header and animated live badge."""
    idx_txt = f"// {index_label}"
    idx_w = max(46, int(est_mono_w(idx_txt, 10.8) + 18))
    parts = [
        f'<rect x="32" y="{y}" width="{idx_w}" height="23" rx="11.5" fill="{BG_HOVER}" stroke="{GOLD_DIM}" stroke-width="1"/>',
        f'<text x="{32 + idx_w / 2:.1f}" y="{y + 15}" text-anchor="middle" class="mono" fill="{GOLD_LIGHT}" font-size="10.5" font-weight="700">{esc(idx_txt)}</text>',
        f'<text x="{32 + idx_w + 12}" y="{y + 15}" class="mono" fill="{TEXT_SECONDARY}" font-size="11">$ {esc(cmd)}</text>',
    ]
    if badge:
        parts.append(live_badge(928, y - 0.5, badge, badge_color, badge_bg))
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
    fill: str = BG_ELEV,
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
            f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{pw:.1f}" height="{height}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
            f'<text x="{cx + pw / 2:.1f}" y="{cy + height * 0.68:.1f}" text-anchor="middle" class="mono" fill="{text_color}" font-size="{font_size}">{esc(label)}</text>'
        )
        cx += pw + gap_x
    return "\n  ".join(out), cy + height
