import os
from svg_theme import (
    AMBER_BG,
    BG_INNER,
    BG_PANEL,
    BORDER_SUBTLE,
    GOLD,
    GOLD_DIM,
    GOLD_LIGHT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    esc,
    est_mono_w,
    top_header,
    wrap_svg_card,
)

OUTPUT_PATH = "assets/credentials.svg"

FEATURED = {
    "org": "GDG ON CAMPUS (SCU)",
    "title": "Mobile Track Organizer",
    "focus": "Flutter Mentorship, State Management & Clean Architecture",
}

CERTS = [
    (
        "UDEMY",
        "Deep Dive into Clean Architecture in Flutter",
        "Modularity, UseCases & Error Handling",
    ),
    (
        "SPRINTS × MICROSOFT",
        "Sprints × Microsoft Summer Camp",
        "Mobile Development & UI/UX Design",
    ),
    (
        "UDEMY",
        "Advanced Flutter: BLoC & MVVM Pattern",
        "Scalable State & UI Separation",
    ),
    (
        "CREATIVA INNOVATION HUB",
        "Mobile App Development Training",
        "End-to-End Flutter Delivery",
    ),
    (
        "UDEMY · 81.5 HRS",
        "Mobile App Development with Flutter",
        "Dart, Cross-Platform Apps & REST APIs",
    ),
    (
        "MANARA",
        "Database Systems",
        "Relational SQL, NoSQL & MongoDB",
    ),
]


def build_credentials_svg() -> str:
    # Featured leadership card
    org_w = round(est_mono_w(FEATURED["org"], 9.5) + 18, 1)
    featured_svg = (
        f'<rect x="32" y="66" width="896" height="66" rx="10" fill="{BG_PANEL}" stroke="{GOLD_DIM}" stroke-width="1"/>\n'
        f'  <rect x="32" y="76" width="3" height="46" rx="1.5" fill="{GOLD}"/>\n'
        f'  <text x="50" y="94" class="sans" fill="{TEXT_PRIMARY}" font-size="15.5" font-weight="700">{esc(FEATURED["title"])}</text>\n'
        f'  <text x="50" y="116" class="sans" fill="{TEXT_SECONDARY}" font-size="12">{esc(FEATURED["focus"])}</text>\n'
        f'  <rect x="{912 - org_w:.1f}" y="84" width="{org_w:.1f}" height="24" rx="5" fill="#1C170D" stroke="{GOLD_DIM}" stroke-width="1"/>\n'
        f'  <text x="{912 - org_w / 2:.1f}" y="99.5" text-anchor="middle" class="mono" fill="{GOLD_LIGHT}" font-size="9.5" font-weight="700">{esc(FEATURED["org"])}</text>'
    )

    cards_svg = []
    card_w = 440
    card_h = 66
    for idx, (org, title, focus) in enumerate(CERTS):
        row, col = divmod(idx, 2)
        cx = 32 if col == 0 else 488
        cy = 146 + row * 78
        tag_w = round(est_mono_w(org, 9.0) + 16, 1)
        cards_svg.append(
            f'<rect x="{cx}" y="{cy}" width="{card_w}" height="{card_h}" rx="9" fill="{BG_PANEL}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>\n'
            f'  <rect x="{cx + 14}" y="{cy + 12}" width="{tag_w:.1f}" height="18" rx="4" fill="{BG_INNER}" stroke="{BORDER_SUBTLE}" stroke-width="0.9"/>\n'
            f'  <text x="{cx + 14 + tag_w / 2:.1f}" y="{cy + 24}" text-anchor="middle" class="mono" fill="{GOLD}" font-size="9" font-weight="700">{esc(org)}</text>\n'
            f'  <text x="{cx + 14}" y="{cy + 42}" class="sans" fill="{TEXT_PRIMARY}" font-size="12.5" font-weight="600">{esc(title)}</text>\n'
            f'  <text x="{cx + 14}" y="{cy + 57}" class="sans" fill="{TEXT_MUTED}" font-size="10.8">{esc(focus)}</text>'
        )

    body = f"""  {top_header("04", "cat credentials.log --verified", "COMMUNITY & TRAINING", GOLD, AMBER_BG)}
  {featured_svg}
  {chr(10) + "  ".join(cards_svg)}"""

    return wrap_svg_card(
        uid="certs",
        height=388,
        aria_label="Certifications and Community Involvement",
        body=body,
        glow_cx="85%",
        glow_cy="15%",
    )


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_credentials_svg())
    print(f"Generated {OUTPUT_PATH} successfully!")


if __name__ == "__main__":
    main()
