import os
from svg_theme import (
    BG_ELEV,
    BG_HOVER,
    BG_INNER,
    BORDER_SUBTLE,
    GOLD,
    GOLD_DIM,
    GOLD_LIGHT,
    GREEN,
    GREEN_BG,
    TEAL,
    TEAL_LIGHT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    esc,
    render_pills,
    top_header,
    wrap_svg_card,
)

OUTPUT_PATH = "assets/about.svg"

HEADLINE = "Offline-First Mobile, Desktop POS & Full-Stack Engineering"
SUBTITLE = (
    "Computer Science @ Suez Canal University (2027) · Focusing on Clean Architecture, "
    "local SQLite & automated CI/CD."
)

HIGHLIGHTS = [
    "Clean Architecture",
    "BLoC / Cubit · GetIt",
    "Drift SQLite + FTS5",
    "ASP.NET Core & NestJS",
    "GitHub Actions CI/CD",
]

COMMITS = [
    (
        "a9f4c12",
        "(HEAD -> main)",
        "maintaining Noorak — 114-Surah Mushaf, 16,674+ FTS5 Hadiths & native Adhan",
        "Open Source",
    ),
    (
        "7e3b201",
        "",
        "co-building Mot7km — offline Flutter Desktop POS, ASP.NET Core & SignalR sync",
        "Active",
    ),
    (
        "4d8e910",
        "",
        "leading StudySync — multi-role SCU mobile app & 3-branch CI/CD pipeline",
        "SCU",
    ),
    (
        "0b7d3e9",
        "",
        "mentoring Flutter & Clean Architecture as Mobile Track Organizer @ GDG SCU",
        "Community",
    ),
]


def build_about_svg() -> str:
    extra_styles = """
    @keyframes nodeGlow{0%,100%{opacity:1}50%{opacity:.45}}
    """.strip()

    pills_svg, _ = render_pills(
        HIGHLIGHTS,
        x_start=32,
        y_start=114,
        max_x=928,
        font_size=10.2,
        height=23,
        fill=BG_HOVER,
        stroke=BORDER_SUBTLE,
        text_color=TEXT_PRIMARY,
    )

    commit_rows = []
    for idx, (sha, branch, msg, tag) in enumerate(COMMITS):
        cy = 188 + idx * 29
        delay = round(idx * 0.45, 2)
        node_fill = TEAL_LIGHT if idx == 0 else GOLD
        tag_color = TEAL_LIGHT if idx == 0 else GOLD_LIGHT
        branch_tspan = (
            f'<tspan fill="{GOLD}" font-weight="700">{esc(branch)} </tspan>' if branch else ""
        )
        ping_svg = (
            f'<g transform="translate(56.5, {cy + 4.5})">'
            f'<circle cx="0" cy="0" r="4.5" fill="{TEAL_LIGHT}" class="ping-ring"/>'
            f'</g>\n  '
            if idx == 0
            else ""
        )
        commit_rows.append(
            f'{ping_svg}'
            f'<rect x="52" y="{cy}" width="9" height="9" rx="2.2" fill="{node_fill}" '
            f'style="animation:nodeGlow 2.8s ease-in-out infinite {delay}s"/>\n'
            f'  <text x="72" y="{cy + 8.5}" class="mono" fill="{TEXT_MUTED}" font-size="11.3">'
            f'{esc(sha)} {branch_tspan}<tspan fill="{TEXT_PRIMARY}">{esc(msg)}</tspan></text>\n'
            f'  <text x="908" y="{cy + 8.5}" text-anchor="end" class="mono" fill="{tag_color}" font-size="10.2">{esc(tag)}</text>'
        )

    body = f"""  {top_header("00", "whoami --engineering-log", "AVAILABLE FOR SELECT PROJECTS", GREEN, GREEN_BG)}

  <text x="32" y="75" class="sans" fill="{TEXT_PRIMARY}" font-size="18.5" font-weight="700">{esc(HEADLINE)}</text>
  <text x="32" y="99" class="sans" fill="{TEXT_SECONDARY}" font-size="12.2">{esc(SUBTITLE)}</text>

  {pills_svg}

  <!-- Elevated Git Log Panel -->
  <rect x="32" y="150" width="896" height="156" rx="12" fill="{BG_ELEV}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <rect x="48" y="164" width="8" height="8" rx="1.5" fill="{TEAL_LIGHT}" class="blink"/>
  <text x="64" y="172" class="mono" fill="{TEXT_PRIMARY}" font-size="11.5" font-weight="700">about</text>
  <text x="112" y="172" class="mono" fill="{TEXT_MUTED}" font-size="11">git log --graph --oneline -n 4</text>
  <rect x="826" y="160" width="82" height="18" rx="9" fill="{BG_INNER}" stroke="{TEAL}" stroke-opacity="0.7" stroke-width="0.9"/>
  <text x="867" y="172.5" text-anchor="middle" class="mono" fill="{GOLD_LIGHT}" font-size="9.3">ISMAILIA, EG</text>

  <line x1="56.5" y1="192" x2="56.5" y2="279" stroke="{TEAL}" stroke-width="1.5" stroke-opacity="0.45"/>
  <line x1="56.5" y1="192" x2="56.5" y2="279" stroke="{GOLD}" stroke-width="1.5" class="dash-flow"/>
  {chr(10) + "  ".join(commit_rows)}"""

    return wrap_svg_card(
        uid="about",
        height=322,
        aria_label="Ibrahim Dawood — Engineering Overview and Git Log",
        body=body,
        extra_styles=extra_styles,
        glow_cx="86%",
        glow_cy="14%",
        teal_cx="12%",
        teal_cy="84%",
    )


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_about_svg())
    print(f"Generated {OUTPUT_PATH} successfully!")


if __name__ == "__main__":
    main()
