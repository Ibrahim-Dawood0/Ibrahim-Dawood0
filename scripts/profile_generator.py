"""
Central Profile & README Generator
----------------------------------
Single source of truth for:
  1. Theme & background colors (presets + per-token overrides).
  2. Animated SVG components (banner, profile bar, CTA buttons, section headers,
     about git-log, project cards, clickable project link pills, core stack,
     stats/pinned repos, credentials, and footer).
  3. Generating the root `README.md` so every visual block and link pill
     matches the active background and accent palette.

Usage:
  python scripts/profile_generator.py
  python scripts/profile_generator.py --theme petrol_abyss
  python scripts/profile_generator.py --bg "#0B0E14" --elev "#121822" --accent "#DDA15E"
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import urllib.parse

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPTS_DIR)

if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

# ==============================================================================
# CENTRAL THEME & PROFILE CONFIGURATION (Edit here to change background/palette)
# ==============================================================================
PROFILE_CONFIG = {
    # Presets: "obsidian_studio" (portfolio-next), "midnight_carbon", "petrol_abyss"
    "theme": "obsidian_studio",
    # Override any token from svg_theme.THEME_PRESETS (e.g. {"bg_card": "#0B0F14", "gold": "#E2B46E"})
    "theme_overrides": {},
    "username": "Ibrahim-Dawood0",
    "meta": {
        "university": "Computer Science @ Suez Canal University",
        "grad_year": "2027",
        "location": "Ismailia, Egypt",
        "specialties": [
            "Flutter Mobile",
            "Desktop POS",
            "Web & Next.js",
            "ASP.NET Core & NestJS",
        ],
    },
    "cta_buttons": [
        {
            "file": "assets/btn-portfolio.svg",
            "url": "https://ibrahim-nasser.vercel.app/",
            "title": "PORTFOLIO",
            "sub": "Visit Site ↗",
            "icon": "globe",
            "primary": True,
        },
        {
            "file": "assets/btn-linkedin.svg",
            "url": "https://linkedin.com/in/ibrahim-Nasser-mobile",
            "title": "LINKEDIN",
            "sub": "Ibrahim Dawood",
            "icon": "linkedin",
            "primary": False,
        },
        {
            "file": "assets/btn-github.svg",
            "url": "https://github.com/Ibrahim-Dawood0",
            "title": "GITHUB",
            "sub": "Ibrahim-Dawood0",
            "icon": "github",
            "primary": False,
        },
        {
            "file": "assets/btn-email.svg",
            "url": "mailto:12baraka34@gmail.com",
            "title": "EMAIL",
            "sub": "Contact Me",
            "icon": "mail",
            "primary": False,
        },
    ],
    "sections": [
        {
            "file": "assets/section-01.svg",
            "anchor": "selected-work",
            "index": "01",
            "title": "SELECTED WORK",
            "subtitle": "Production Systems & Open Source",
        },
        {
            "file": "assets/section-02.svg",
            "anchor": "core-stack",
            "index": "02",
            "title": "CORE STACK",
            "subtitle": "Architecture & Engineering Matrix",
        },
        {
            "file": "assets/section-03.svg",
            "anchor": "github-activity",
            "index": "03",
            "title": "GITHUB ACTIVITY",
            "subtitle": "Live Telemetry & Contribution Streak",
        },
        {
            "file": "assets/section-04.svg",
            "anchor": "certifications",
            "index": "04",
            "title": "CERTIFICATIONS & COMMUNITY",
            "subtitle": "Leadership & Verified Training",
        },
    ],
    "noorak_links": [
        {
            "file": "assets/link-noorak-live.svg",
            "url": "https://noorak.vercel.app",
            "label": "LIVE WEBSITE ↗",
            "sub": "noorak.vercel.app",
            "icon": "globe",
            "primary": True,
        },
        {
            "file": "assets/link-noorak-app.svg",
            "url": "https://github.com/Ibrahim-Dawood0/islamic_app",
            "label": "FLUTTER APP",
            "sub": "islamic_app",
            "icon": "phone",
            "primary": False,
        },
        {
            "file": "assets/link-noorak-web.svg",
            "url": "https://github.com/Ibrahim-Dawood0/islamic_app_landing",
            "label": "WEB PORTAL",
            "sub": "islamic_app_landing",
            "icon": "web",
            "primary": False,
        },
        {
            "file": "assets/link-noorak-apis.svg",
            "url": "https://github.com/Ibrahim-Dawood0/Islamic-APIs",
            "label": "OPEN APIS",
            "sub": "Islamic-APIs",
            "icon": "api",
            "primary": False,
        },
    ],
    "additional_links": [
        {
            "file": "assets/link-dms-mobile.svg",
            "url": "https://github.com/Ibrahim-Dawood0/donation_management_system_mobile",
            "label": "DONATION · MOBILE",
            "sub": "Flutter Android",
            "icon": "phone",
            "primary": False,
        },
        {
            "file": "assets/link-dms-desktop.svg",
            "url": "https://github.com/Ibrahim-Dawood0/donation_management_system",
            "label": "DONATION · DESKTOP",
            "sub": "Flutter Windows",
            "icon": "desktop",
            "primary": False,
        },
        {
            "file": "assets/link-dms-api.svg",
            "url": "https://github.com/Ibrahim-Dawood0/Donatation-Management-backend",
            "label": "DONATION · C# API",
            "sub": "ASP.NET Backend",
            "icon": "api",
            "primary": False,
        },
        {
            "file": "assets/link-sis-repo.svg",
            "url": "https://github.com/Ibrahim-Dawood0/student_info_system",
            "label": "STUDENT INFO · REPO",
            "sub": "MVVM + Cubit",
            "icon": "desktop",
            "primary": False,
        },
    ],
}

STATIC_SCRIPTS = [
    "generate_banner.py",
    "generate_about.py",
    "generate_projects.py",
    "generate_stack.py",
    "generate_credentials.py",
    "generate_footer.py",
]

DYNAMIC_SCRIPTS = [
    "generate_stats.py",
    "generate_projects_grid.py",
]


def _icon_svg(kind: str, x: float, y: float, color: str) -> str:
    if kind == "globe":
        return (
            f'<circle cx="{x + 8}" cy="{y + 8}" r="6.2" fill="none" stroke="{color}" stroke-width="1.35"/>'
            f'<ellipse cx="{x + 8}" cy="{y + 8}" rx="2.8" ry="6.2" fill="none" stroke="{color}" stroke-width="1.15"/>'
            f'<line x1="{x + 1.8}" y1="{y + 8}" x2="{x + 14.2}" y2="{y + 8}" stroke="{color}" stroke-width="1.15"/>'
        )
    if kind == "linkedin":
        return (
            f'<rect x="{x + 1.5}" y="{y + 1.5}" width="13" height="13" rx="3" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<circle cx="{x + 5.2}" cy="{y + 5.2}" r="1" fill="{color}"/>'
            f'<line x1="{x + 5.2}" y1="{y + 7.5}" x2="{x + 5.2}" y2="{y + 11.5}" stroke="{color}" stroke-width="1.4" stroke-linecap="round"/>'
            f'<path d="M{x + 8} {y + 11.5}v-4m0 1.4a1.7 1.7 0 0 1 3.3 0v2.6" fill="none" stroke="{color}" stroke-width="1.35" stroke-linecap="round"/>'
        )
    if kind == "github":
        return (
            f'<path d="M{x + 8} {y + 1.6}a6.4 6.4 0 0 0-2 12.5c.3.05.4-.14.4-.3v-1.1c-1.8.4-2.2-.8-2.2-.8-.3-.7-.7-.9-.7-.9-.6-.4.04-.4.04-.4.6.05 1 .65 1 .65.58 1 1.52.7 1.9.54.06-.42.22-.7.4-.86-1.44-.16-2.95-.72-2.95-3.2 0-.7.25-1.28.66-1.73-.06-.16-.28-.82.06-1.7 0 0 .54-.17 1.76.66a6.1 6.1 0 0 1 3.2 0c1.22-.83 1.76-.66 1.76-.66.34.88.12 1.54.06 1.7.41.45.66 1.03.66 1.73 0 2.49-1.52 3.04-2.96 3.2.23.2.44.6.44 1.2v1.78c0 .17.1.36.41.3A6.4 6.4 0 0 0 {x + 8} {y + 1.6}Z" '
            f'fill="{color}"/>'
        )
    if kind == "mail":
        return (
            f'<rect x="{x + 1.5}" y="{y + 3}" width="13" height="10" rx="2" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<polyline points="{x + 2},{y + 4} {x + 8},{y + 9} {x + 14},{y + 4}" fill="none" stroke="{color}" stroke-width="1.3"/>'
        )
    if kind == "phone":
        return (
            f'<rect x="{x + 4}" y="{y + 1.5}" width="8" height="13" rx="1.7" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<circle cx="{x + 8}" cy="{y + 12}" r="0.8" fill="{color}"/>'
        )
    if kind == "desktop":
        return (
            f'<rect x="{x + 1.5}" y="{y + 2}" width="13" height="9.5" rx="1.8" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<line x1="{x + 5}" y1="{y + 14}" x2="{x + 11}" y2="{y + 14}" stroke="{color}" stroke-width="1.3"/>'
        )
    if kind == "web":
        return (
            f'<rect x="{x + 1.5}" y="{y + 2.5}" width="13" height="11" rx="2" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<line x1="{x + 1.5}" y1="{y + 6}" x2="{x + 14.5}" y2="{y + 6}" stroke="{color}" stroke-width="1.1"/>'
        )
    # api
    return (
        f'<polyline points="{x + 5},{y + 4.5} {x + 2},{y + 8} {x + 5},{y + 11.5}" fill="none" stroke="{color}" stroke-width="1.3" stroke-linecap="round"/>'
        f'<polyline points="{x + 11},{y + 4.5} {x + 14},{y + 8} {x + 11},{y + 11.5}" fill="none" stroke="{color}" stroke-width="1.3" stroke-linecap="round"/>'
        f'<line x1="{x + 9}" y1="{y + 3.5}" x2="{x + 7}" y2="{y + 12.5}" stroke="{color}" stroke-width="1.2" stroke-linecap="round"/>'
    )


def generate_profile_bar(theme: dict, config: dict) -> None:
    import svg_theme as st

    meta = config["meta"]
    specs = meta["specialties"]

    chips = []
    chip_w = 212
    gap = 16
    start_x = 32
    for idx, label in enumerate(specs[:4]):
        cx = start_x + idx * (chip_w + gap)
        dot = st.GOLD if idx % 2 == 0 else st.TEAL_LIGHT
        delay = round(idx * 0.55, 2)
        chips.append(
            f'<rect x="{cx}" y="46" width="{chip_w}" height="24" rx="12" fill="{st.BG_HOVER}" stroke="{st.BORDER_SUBTLE}" stroke-width="1"/>\n'
            f'  <circle cx="{cx + 15}" cy="58" r="2.8" fill="{dot}" class="blink" style="animation-delay:{delay}s"/>\n'
            f'  <text x="{cx + 26}" y="61.5" class="mono" fill="{st.TEXT_PRIMARY}" font-size="10.2">{st.esc(label)}</text>'
        )

    body = f"""  <!-- Top Identity Line -->
  <g transform="translate(32, 17)">
    <polygon points="8,1 16,5 8,9 0,5" fill="none" stroke="{st.GOLD}" stroke-width="1.2"/>
    <path d="M3 7v4c0 1.4 2.2 2.4 5 2.4s5-1 5-2.4V7" fill="none" stroke="{st.TEAL_LIGHT}" stroke-width="1.15"/>
  </g>
  <text x="56" y="28.5" class="sans" fill="{st.TEXT_PRIMARY}" font-size="13.5" font-weight="700">{st.esc(meta["university"])}</text>

  <rect x="364" y="14" width="96" height="20" rx="10" fill="{st.BG_HOVER}" stroke="{st.GOLD_DIM}" stroke-width="0.9"/>
  <text x="412" y="27" text-anchor="middle" class="mono" fill="{st.GOLD_LIGHT}" font-size="9.5" font-weight="700">CLASS · {st.esc(meta["grad_year"])}</text>

  <circle cx="480" cy="24" r="2" fill="{st.TEAL_LIGHT}"/>
  <text x="492" y="28.5" class="sans" fill="{st.TEXT_SECONDARY}" font-size="13">{st.esc(meta["location"])}</text>

  <g transform="translate(918, 24)">
    <circle cx="0" cy="0" r="3.2" fill="{st.GREEN}" class="ping-ring"/>
    <circle cx="0" cy="0" r="3.2" fill="{st.GREEN}"/>
  </g>
  <text x="904" y="27.5" text-anchor="end" class="mono" fill="{st.TEXT_MUTED}" font-size="9.8">EET · UTC+2</text>

  <line x1="32" y1="39" x2="928" y2="39" stroke="{st.BORDER_SUBTLE}" stroke-width="0.9"/>
  {chr(10) + "  ".join(chips)}"""

    svg = st.wrap_svg_card(
        uid="pbar",
        height=82,
        aria_label="Academic Background and Core Specialties",
        body=body,
        spine=False,
        glow_cx="80%",
        glow_cy="20%",
        teal_cx="20%",
        teal_cy="80%",
    )
    out_path = os.path.join(ROOT_DIR, "assets/profile-bar.svg")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print("Generated assets/profile-bar.svg successfully!")


def generate_pill_button_svg(
    uid: str,
    out_rel: str,
    title: str,
    sub: str,
    icon: str,
    primary: bool,
    width: int = 216,
    height: int = 44,
) -> None:
    import svg_theme as st

    fill_bg = st.GOLD if primary else st.BG_ELEV
    stroke_col = st.GOLD_LIGHT if primary else st.BORDER_STRONG
    title_col = st.BG_CARD if primary else st.TEXT_PRIMARY
    sub_col = st.BG_INNER if primary else st.TEXT_SECONDARY
    icon_box_fill = st.BG_CARD if primary else st.BG_INNER
    icon_col = st.GOLD_LIGHT if primary else st.TEAL_LIGHT
    dot_col = st.TEAL if primary else st.GOLD

    sheen_svg = (
        f'<rect x="0" y="0" width="60" height="{height}" fill="url(#btnSheen-{uid})" '
        f'style="animation:btnSweep 4.6s cubic-bezier(.4,0,.2,1) infinite 0.9s"/>'
        if primary
        else ""
    )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{st.esc(title)} — {st.esc(sub)}">
<defs>
  <style>
    .mono{{font-family:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;}}
    .sans{{font-family:"Plus Jakarta Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;}}
    @keyframes btnSweep{{0%{{transform:translateX(-80px) skewX(-14deg)}}55%,100%{{transform:translateX({width + 80}px) skewX(-14deg)}}}}
    @keyframes btnPulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
    .blink{{animation:btnPulse 2.4s ease-in-out infinite}}
  </style>
  <clipPath id="bclip-{uid}"><rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="11"/></clipPath>
  <linearGradient id="btnSheen-{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
    <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.35"/>
    <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
  </linearGradient>
</defs>
<g clip-path="url(#bclip-{uid})">
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="11" fill="{fill_bg}"/>
  {sheen_svg}
  <rect x="9" y="{(height - 26) / 2:.1f}" width="26" height="26" rx="7" fill="{icon_box_fill}" stroke="{st.BORDER_SUBTLE}" stroke-opacity="{0.25 if primary else 0.9}" stroke-width="1"/>
  {_icon_svg(icon, 14, (height - 16) / 2, icon_col)}
  <text x="44" y="{height * 0.44:.1f}" class="mono" fill="{title_col}" font-size="9.6" font-weight="800" letter-spacing="0.6">{st.esc(title)}</text>
  <text x="44" y="{height * 0.76:.1f}" class="sans" fill="{sub_col}" font-size="10.2" font-weight="{700 if primary else 500}">{st.esc(sub)}</text>
  <circle cx="{width - 14}" cy="{height / 2:.1f}" r="2.6" fill="{dot_col}" class="blink"/>
</g>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="11" fill="none" stroke="{stroke_col}" stroke-width="1.15"/>
</svg>'''

    out_path = os.path.join(ROOT_DIR, out_rel)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)


def generate_section_header_svg(sec: dict) -> None:
    import svg_theme as st

    uid = f'sec-{sec["index"]}'
    idx_txt = f'SEC · {sec["index"]}'
    title_txt = sec["title"]
    sub_txt = sec["subtitle"]
    width = 960
    height = 46

    title_x = 122
    line_start = title_x + st.est_mono_w(title_txt, 13.0) + 28
    sub_w = st.est_mono_w(sub_txt, 10.0)
    line_end = max(line_start + 40, 928 - sub_w - 22)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{st.esc(sec["index"])} {st.esc(title_txt)}">
<defs>
  <style>
    .mono{{font-family:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;}}
    .serif{{font-family:"Fraunces",Georgia,"Times New Roman",serif;}}
    @keyframes ruleScan{{0%{{transform:translateX(-80px);opacity:0}}25%,75%{{opacity:.9}}100%{{transform:translateX({line_end - line_start:.1f}px);opacity:0}}}}
    @keyframes dotBeat{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
    .blink{{animation:dotBeat 2.4s ease-in-out infinite}}
  </style>
  <clipPath id="sclip-{uid}"><rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="12"/></clipPath>
  <clipPath id="lclip-{uid}"><rect x="{line_start:.1f}" y="21" width="{line_end - line_start:.1f}" height="4"/></clipPath>
  <linearGradient id="sborder-{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{st.TEAL}" stop-opacity="0.7"/>
    <stop offset="50%" stop-color="{st.GOLD}" stop-opacity="0.55"/>
    <stop offset="100%" stop-color="{st.TEAL}" stop-opacity="0.7"/>
  </linearGradient>
  <linearGradient id="ruleGrad-{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{st.GOLD}" stop-opacity="0.7"/>
    <stop offset="55%" stop-color="{st.TEAL_LIGHT}" stop-opacity="0.45"/>
    <stop offset="100%" stop-color="{st.TEAL_LIGHT}" stop-opacity="0"/>
  </linearGradient>
</defs>
<g clip-path="url(#sclip-{uid})">
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="12" fill="{st.BG_ELEV}"/>
  <rect x="20" y="11" width="84" height="24" rx="12" fill="{st.BG_INNER}" stroke="{st.GOLD_DIM}" stroke-width="1"/>
  <circle cx="34" cy="23" r="2.8" fill="{st.TEAL_LIGHT}" class="blink"/>
  <text x="68" y="26.5" text-anchor="middle" class="mono" fill="{st.GOLD_LIGHT}" font-size="10.2" font-weight="700">{st.esc(idx_txt)}</text>
  <text x="{title_x}" y="28" class="serif" fill="{st.TEXT_PRIMARY}" font-size="15.5" font-weight="700" letter-spacing="1.2">{st.esc(title_txt)}</text>
  <line x1="{line_start:.1f}" y1="23" x2="{line_end:.1f}" y2="23" stroke="url(#ruleGrad-{uid})" stroke-width="1.2"/>
  <g clip-path="url(#lclip-{uid})">
    <rect x="{line_start:.1f}" y="22" width="76" height="2" fill="{st.GOLD_LIGHT}" style="animation:ruleScan 4.8s ease-in-out infinite"/>
  </g>
  <text x="940" y="26.5" text-anchor="end" class="mono" fill="{st.TEXT_SECONDARY}" font-size="10">{st.esc(sub_txt)}</text>
</g>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="12" fill="none" stroke="url(#sborder-{uid})" stroke-width="1"/>
</svg>'''

    out_path = os.path.join(ROOT_DIR, sec["file"])
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)


def generate_readme(config: dict) -> None:
    import svg_theme as st

    username = config["username"]
    left_col = urllib.parse.quote(st.BG_ELEV)
    right_col = urllib.parse.quote(st.GOLD)

    cta_html = "\n".join(
        f'<a href="{btn["url"]}"><img src="./{btn["file"]}" alt="{btn["title"]} — {btn["sub"]}" width="214" /></a>'
        for btn in config["cta_buttons"]
    )
    noorak_html = "\n".join(
        f'<a href="{lnk["url"]}"><img src="./{lnk["file"]}" alt="{lnk["label"]} — {lnk["sub"]}" width="214" /></a>'
        for lnk in config["noorak_links"]
    )
    add_html = "\n".join(
        f'<a href="{lnk["url"]}"><img src="./{lnk["file"]}" alt="{lnk["label"]} — {lnk["sub"]}" width="214" /></a>'
        for lnk in config["additional_links"]
    )

    sec_map = {s["index"]: s for s in config["sections"]}

    readme = f"""<div align="center">

<img src="./assets/banner.svg" alt="Ibrahim Dawood — Software Engineer" width="100%" />

<img src="./assets/profile-bar.svg" alt="Computer Science @ Suez Canal University (2027) · Ismailia, Egypt" width="100%" />

<p align="center">
{cta_html}
</p>

<img src="./assets/about.svg" alt="About Ibrahim Dawood — Engineering Overview and Git Log" width="100%" />

<a id="{sec_map['01']['anchor']}"></a>
<img src="./{sec_map['01']['file']}" alt="01 Selected Work" width="100%" />

<img src="./assets/project-mot7km.svg" alt="Mot7km — F&B SaaS & POS Platform" width="100%" />

<img src="./assets/project-studysync.svg" alt="StudySync — University Academic Platform" width="100%" />

<a href="https://noorak.vercel.app">
  <img src="./assets/project-noorak.svg" alt="Noorak — Offline-First Islamic Companion" width="100%" />
</a>

<p align="center">
{noorak_html}
</p>

<img src="./assets/additional-work.svg" alt="Additional Work — Donation Management System and Student Information System" width="100%" />

<p align="center">
{add_html}
</p>

<a href="https://github.com/{username}?tab=repositories">
  <img src="./assets/projects.svg" alt="Pinned GitHub Repositories" width="100%" />
</a>

<a id="{sec_map['02']['anchor']}"></a>
<img src="./{sec_map['02']['file']}" alt="02 Core Stack" width="100%" />

<img src="./assets/stack.svg" alt="Core Stack — Mobile, Desktop, Web, Backend and CI/CD" width="100%" />

<a id="{sec_map['03']['anchor']}"></a>
<img src="./{sec_map['03']['file']}" alt="03 GitHub Activity" width="100%" />

<img src="./assets/stats.svg" alt="GitHub Activity, Top Languages and Contribution Streak" width="100%" />

<a id="{sec_map['04']['anchor']}"></a>
<img src="./{sec_map['04']['file']}" alt="04 Certifications & Community" width="100%" />

<img src="./assets/credentials.svg" alt="Certifications and Community Involvement" width="100%" />

<img src="./assets/footer.svg" alt="Clean architecture isn't about more files — it's about making change predictable." width="100%" />

<br/>

<img src="https://visitor-badge.laobi.icu/badge?page_id={username}.{username}&left_color={left_col}&right_color={right_col}" alt="Profile Visitors" />

</div>
"""
    readme_path = os.path.join(ROOT_DIR, "README.md")
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(readme)
    print("Generated README.md successfully!")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate all animated profile SVGs and README.md")
    parser.add_argument("--theme", help="Theme preset name (obsidian_studio, midnight_carbon, petrol_abyss)")
    parser.add_argument("--bg", help="Override primary card background hex (e.g. #090D10)")
    parser.add_argument("--elev", help="Override elevated panel hex (e.g. #10171D)")
    parser.add_argument("--accent", help="Override primary accent hex (e.g. #DDA15E)")
    parser.add_argument("--secondary", help="Override secondary accent hex (e.g. #2A6F7D)")
    parser.add_argument("--skip-dynamic", action="store_true", help="Skip live GitHub GraphQL SVGs")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    theme_name = args.theme or os.getenv("PROFILE_THEME", PROFILE_CONFIG["theme"])
    overrides = dict(PROFILE_CONFIG.get("theme_overrides", {}))
    if args.bg:
        overrides["bg_card"] = args.bg
    if args.elev:
        overrides["bg_elev"] = args.elev
    if args.accent:
        overrides["gold"] = args.accent
    if args.secondary:
        overrides["teal"] = args.secondary

    os.environ["PROFILE_THEME"] = theme_name
    if overrides:
        os.environ["PROFILE_THEME_OVERRIDES"] = json.dumps(overrides)
    elif "PROFILE_THEME_OVERRIDES" in os.environ:
        del os.environ["PROFILE_THEME_OVERRIDES"]

    import svg_theme as st

    print(f"Building profile with theme='{theme_name}', bg='{st.BG_CARD}', accent='{st.GOLD}', secondary='{st.TEAL}'")

    # 1. Generate UI Chrome SVGs (profile bar, CTA buttons, section headers, link pills)
    generate_profile_bar(st.ACTIVE_THEME, PROFILE_CONFIG)

    for idx, btn in enumerate(PROFILE_CONFIG["cta_buttons"]):
        generate_pill_button_svg(
            uid=f"cta-{idx}",
            out_rel=btn["file"],
            title=btn["title"],
            sub=btn["sub"],
            icon=btn["icon"],
            primary=btn["primary"],
            width=216,
            height=44,
        )
    print(f"Generated {len(PROFILE_CONFIG['cta_buttons'])} CTA button SVGs.")

    for sec in PROFILE_CONFIG["sections"]:
        generate_section_header_svg(sec)
    print(f"Generated {len(PROFILE_CONFIG['sections'])} section header SVGs.")

    for idx, lnk in enumerate(PROFILE_CONFIG["noorak_links"]):
        generate_pill_button_svg(
            uid=f"nrk-{idx}",
            out_rel=lnk["file"],
            title=lnk["label"],
            sub=lnk["sub"],
            icon=lnk["icon"],
            primary=lnk["primary"],
            width=216,
            height=42,
        )
    for idx, lnk in enumerate(PROFILE_CONFIG["additional_links"]):
        generate_pill_button_svg(
            uid=f"add-{idx}",
            out_rel=lnk["file"],
            title=lnk["label"],
            sub=lnk["sub"],
            icon=lnk["icon"],
            primary=lnk["primary"],
            width=216,
            height=42,
        )
    print("Generated project link pill SVGs.")

    # 2. Run static section generators with shared theme env
    for script in STATIC_SCRIPTS:
        subprocess.run([sys.executable, "-B", os.path.join(SCRIPTS_DIR, script)], cwd=ROOT_DIR, check=True)

    # 3. Run dynamic GraphQL generators when credentials/cache are present
    if not args.skip_dynamic:
        has_auth = bool(
            os.getenv("GITHUB_TOKEN", "").strip()
            or os.getenv("GRAPHQL_JSON_PATH", "").strip()
            or shutil.which("gh")
        )
        if has_auth:
            for script in DYNAMIC_SCRIPTS:
                try:
                    subprocess.run([sys.executable, "-B", os.path.join(SCRIPTS_DIR, script)], cwd=ROOT_DIR, check=True)
                except subprocess.CalledProcessError as exc:
                    print(f"Skipped/failed dynamic generator {script}: {exc}")
        else:
            print("Skipping dynamic generators (no GITHUB_TOKEN, GRAPHQL_JSON_PATH, or gh CLI).")

    # 4. Generate README.md
    generate_readme(PROFILE_CONFIG)


if __name__ == "__main__":
    main()
