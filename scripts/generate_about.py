import os
from svg_theme import (
    BG_INNER,
    BG_PANEL,
    BORDER_SUBTLE,
    GOLD,
    GOLD_DIM,
    GOLD_LIGHT,
    GREEN,
    GREEN_BG,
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
    pills_svg, _ = render_pills(
        HIGHLIGHTS,
        x_start=32,
        y_start=114,
        max_x=928,
        font_size=10.2,
        height=23,
        fill=BG_PANEL,
        stroke=BORDER_SUBTLE,
        text_color=TEXT_PRIMARY,
    )

    commit_rows = []
    for idx, (sha, branch, msg, tag) in enumerate(COMMITS):
        cy = 188 + idx * 29
        branch_tspan = (
            f'<tspan fill="{GOLD}" font-weight="700">{esc(branch)} </tspan>' if branch else ""
        )
        commit_rows.append(
            f'<rect x="52" y="{cy}" width="9" height="9" rx="2" fill="{GOLD}"/>\n'
            f'  <text x="72" y="{cy + 8.5}" class="mono" fill="{TEXT_MUTED}" font-size="11.5">'
            f'{esc(sha)} {branch_tspan}<tspan fill="{TEXT_PRIMARY}">{esc(msg)}</tspan></text>\n'
            f'  <text x="908" y="{cy + 8.5}" text-anchor="end" class="mono" fill="{GOLD_LIGHT}" font-size="10.2">{esc(tag)}</text>'
        )

    body = f"""  {top_header("00", "whoami --engineering-log", "AVAILABLE FOR SELECT PROJECTS", GREEN, GREEN_BG)}

  <text x="32" y="75" class="sans" fill="{TEXT_PRIMARY}" font-size="18.5" font-weight="700">{esc(HEADLINE)}</text>
  <text x="32" y="99" class="sans" fill="{TEXT_SECONDARY}" font-size="12.2">{esc(SUBTITLE)}</text>

  {pills_svg}

  <!-- Git Log Panel -->
  <rect x="32" y="150" width="896" height="156" rx="10" fill="{BG_PANEL}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <rect x="48" y="164" width="8" height="8" rx="1.5" fill="{GOLD}" class="blink"/>
  <text x="64" y="172" class="mono" fill="{TEXT_PRIMARY}" font-size="11.5" font-weight="700">about</text>
  <text x="112" y="172" class="mono" fill="{TEXT_MUTED}" font-size="11">git log --graph --oneline -n 4</text>
  <rect x="832" y="160" width="76" height="18" rx="4" fill="{BG_INNER}" stroke="{GOLD_DIM}" stroke-width="0.8"/>
  <text x="870" y="172.5" text-anchor="middle" class="mono" fill="{GOLD}" font-size="9.5">ISMAILIA, EG</text>

  <line x1="56.5" y1="192" x2="56.5" y2="279" stroke="{GOLD_DIM}" stroke-width="2"/>
  {chr(10) + "  ".join(commit_rows)}"""

    return wrap_svg_card(
        uid="about",
        height=322,
        aria_label="Ibrahim Dawood — Engineering Overview and Git Log",
        body=body,
    )


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_about_svg())
    print(f"Generated {OUTPUT_PATH} successfully!")


if __name__ == "__main__":
    main()
