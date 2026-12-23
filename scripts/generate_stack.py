import os
from svg_theme import (
    AMBER_BG,
    BG_ELEV,
    BG_HOVER,
    BORDER_SUBTLE,
    GOLD,
    GOLD_LIGHT,
    TEAL,
    TEAL_LIGHT,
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
        "dot": GOLD,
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
        "dot": TEAL_LIGHT,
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
        "dot": TEAL_LIGHT,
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
        "dot": GOLD,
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
    extra_styles = """
    @keyframes scanGlow{0%{transform:translateX(-90px);opacity:0}25%,75%{opacity:.85}100%{transform:translateX(440px);opacity:0}}
    """.strip()

    positions = [(32, 66), (488, 66), (32, 238), (488, 238)]
    card_w = 440
    card_h = 158

    quads_svg = []
    for idx, ((qx, qy), q) in enumerate(zip(positions, QUADRANTS)):
        delay = round(idx * 0.65, 2)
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
            fill=BG_HOVER,
            stroke=BORDER_SUBTLE,
            text_color=TEXT_PRIMARY,
        )
        quads_svg.append(
            f'<clipPath id="qclip-{idx}"><rect x="{qx + 16}" y="{qy + 36}" width="{card_w - 32}" height="3"/></clipPath>\n'
            f'  <rect x="{qx}" y="{qy}" width="{card_w}" height="{card_h}" rx="11" fill="{BG_ELEV}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>\n'
            f'  <circle cx="{qx + 18}" cy="{qy + 22}" r="3.2" fill="{q["dot"]}" class="blink" style="animation-delay:{delay}s"/>\n'
            f'  <text x="{qx + 29}" y="{qy + 26}" class="mono" fill="{GOLD_LIGHT}" font-size="10.8" font-weight="700" letter-spacing="0.8">{esc(q["tag"])}</text>\n'
            f'  <text x="{qx + card_w - 16}" y="{qy + 26}" text-anchor="end" class="mono" fill="{TEXT_MUTED}" font-size="9.5">{esc(q["accent"])}</text>\n'
            f'  <line x1="{qx + 16}" y1="{qy + 37}" x2="{qx + card_w - 16}" y2="{qy + 37}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>\n'
            f'  <g clip-path="url(#qclip-{idx})">\n'
            f'    <rect x="{qx + 16}" y="{qy + 36.3}" width="80" height="1.5" fill="{q["dot"]}" '
            f'style="animation:scanGlow 5.2s ease-in-out infinite {delay}s"/>\n'
            f'  </g>\n'
            f'  {pills_svg}'
        )

    body = f"""  {top_header("02", "cat stack.config.json --all", "FULL-STACK · OFFLINE-FIRST", GOLD, AMBER_BG)}
  {chr(10) + "  ".join(quads_svg)}"""

    return wrap_svg_card(
        uid="stack",
        height=414,
        aria_label="Core Technical Stack — Mobile, Desktop, Web, Backend and CI/CD",
        body=body,
        extra_styles=extra_styles,
        glow_cx="80%",
        glow_cy="16%",
        teal_cx="20%",
        teal_cy="84%",
    )


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_stack_svg())
    print(f"Generated {OUTPUT_PATH} successfully!")


if __name__ == "__main__":
    main()
