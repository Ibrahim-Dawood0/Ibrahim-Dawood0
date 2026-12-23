import os
from svg_theme import (
    BG_CARD,
    BG_INNER,
    BG_PANEL,
    BORDER_SUBTLE,
    GOLD,
    GOLD_DIM,
    GOLD_LIGHT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    esc,
    render_pills,
    top_header,
    wrap_svg_card,
)

OUTPUT_PATH = "assets/stack.svg"

QUADRANTS = [
    {
        "tag": "01 · MOBILE & DESKTOP",
        "accent": "Flutter · Offline-First",
        "items": [
            "Flutter (Mobile & POS)",
            "Dart & Isolates",
            "BLoC / Cubit",
            "Clean Arch & MVVM",
            "GetIt",
            "Dio",
            "Drift + FTS5",
            "Hive",
            "Material 3",
            "RTL / LTR",
        ],
    },
    {
        "tag": "02 · FRONTEND WEB",
        "accent": "Modern Web UI",
        "items": [
            "Next.js",
            "TypeScript",
            "Tailwind CSS",
            "Responsive Layouts",
            "Dark / Light Theming",
            "RTL / LTR Support",
        ],
    },
    {
        "tag": "03 · BACKEND & DATABASES",
        "accent": "APIs · Real-Time · SQL",
        "items": [
            "ASP.NET Core (C#)",
            "NestJS",
            "REST APIs",
            "SignalR",
            "JWT Auth & RBAC",
            "PostgreSQL",
            "SQL Server",
            "Supabase",
            "C++ & DSA",
        ],
    },
    {
        "tag": "04 · TESTING & CI/CD",
        "accent": "Quality & Delivery",
        "items": [
            "GitHub Actions (CI/CD)",
            "AAB & Split-ABI Builds",
            "Unit & Widget Testing",
            "Git & Code Reviews",
            "Postman",
            "Figma",
            "Technical Docs",
        ],
    },
]


def build_stack_svg() -> str:
    positions = [(32, 66), (488, 66), (32, 238), (488, 238)]
    card_w = 440
    card_h = 158

    quads_svg = []
    for (qx, qy), q in zip(positions, QUADRANTS):
        pills_svg, _ = render_pills(
            q["items"],
            x_start=qx + 16,
            y_start=qy + 48,
            max_x=qx + card_w - 16,
            font_size=10.0,
            height=24,
            gap_x=6.5,
            gap_y=7.0,
            pad_x=15.0,
            fill=BG_CARD,
            stroke=BORDER_SUBTLE,
            text_color=TEXT_PRIMARY,
        )
        quads_svg.append(
            f'<rect x="{qx}" y="{qy}" width="{card_w}" height="{card_h}" rx="10" fill="{BG_PANEL}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>\n'
            f'  <circle cx="{qx + 18}" cy="{qy + 22}" r="3" fill="{GOLD}"/>\n'
            f'  <text x="{qx + 28}" y="{qy + 26}" class="mono" fill="{GOLD_LIGHT}" font-size="10.8" font-weight="700" letter-spacing="0.8">{esc(q["tag"])}</text>\n'
            f'  <text x="{qx + card_w - 16}" y="{qy + 26}" text-anchor="end" class="mono" fill="{TEXT_MUTED}" font-size="9.5">{esc(q["accent"])}</text>\n'
            f'  <line x1="{qx + 16}" y1="{qy + 37}" x2="{qx + card_w - 16}" y2="{qy + 37}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>\n'
            f'  {pills_svg}'
        )

    body = f"""  {top_header("02", "cat stack.config.json --all", "FULL-STACK · OFFLINE-FIRST", GOLD, "#1E170B")}
  {chr(10) + "  ".join(quads_svg)}"""

    return wrap_svg_card(
        uid="stack",
        height=414,
        aria_label="Core Technical Stack — Mobile, Desktop, Web, Backend and CI/CD",
        body=body,
        glow_cx="50%",
        glow_cy="12%",
    )


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_stack_svg())
    print(f"Generated {OUTPUT_PATH} successfully!")


if __name__ == "__main__":
    main()
