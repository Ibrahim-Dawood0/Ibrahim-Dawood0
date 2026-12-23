import os
from svg_theme import (
    BG_CARD,
    BG_DEEP,
    BG_ELEV,
    BG_HOVER,
    BG_INNER,
    BORDER_STRONG,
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
    top_header,
    wrap_svg_card,
)

OUTPUT_PATH = "assets/stack.svg"

ARCH_LAYERS = [
    {
        "num": "01",
        "layer": "PRESENTATION",
        "title": "Flutter · Next.js 16",
        "sub": "Material 3 · Tailwind · RTL/LTR",
        "accent": GOLD,
        "icon": "ui",
    },
    {
        "num": "02",
        "layer": "DOMAIN & STATE",
        "title": "Clean Arch · BLoC / Cubit",
        "sub": "GetIt DI · UseCases · MVVM",
        "accent": TEAL_LIGHT,
        "icon": "arch",
    },
    {
        "num": "03",
        "layer": "DATA & REAL-TIME",
        "title": "Drift FTS5 · .NET · NestJS",
        "sub": "PostgreSQL · SignalR · Supabase",
        "accent": GOLD_LIGHT,
        "icon": "db",
    },
]

DOMAINS = [
    {
        "num": "01",
        "title": "MOBILE & DESKTOP",
        "badge": "8 MODULES",
        "accent": GOLD,
        "icon": "phone",
        "skills": [
            "Flutter (Mobile & POS)",
            "Dart & Isolates",
            "BLoC / Cubit",
            "Clean Arch & MVVM",
            "GetIt & Dio",
            "Drift SQLite + FTS5",
            "Hive Local Cache",
            "Material 3 · RTL/LTR",
        ],
    },
    {
        "num": "02",
        "title": "FRONTEND WEB",
        "badge": "6 MODULES",
        "accent": TEAL_LIGHT,
        "icon": "globe",
        "skills": [
            "Next.js (App Router)",
            "TypeScript",
            "Tailwind CSS",
            "Responsive Layouts",
            "Dark / Light Theming",
            "RTL / LTR Localization",
        ],
    },
    {
        "num": "03",
        "title": "BACKEND & DATABASES",
        "badge": "8 MODULES",
        "accent": TEAL_LIGHT,
        "icon": "server",
        "skills": [
            "ASP.NET Core (C#)",
            "NestJS",
            "REST APIs & SignalR",
            "JWT Auth & RBAC",
            "PostgreSQL",
            "SQL Server",
            "Supabase",
            "C++ & Data Structures",
        ],
    },
    {
        "num": "04",
        "title": "TESTING & CI/CD",
        "badge": "6 MODULES",
        "accent": GOLD,
        "icon": "shield",
        "skills": [
            "GitHub Actions CI/CD",
            "AAB & Split-ABI Builds",
            "Unit & Widget Testing",
            "Git & Code Reviews",
            "Postman & API Specs",
            "Figma & Tech Docs",
        ],
    },
]

LEDGER_BAR = [
    ("01", "Adaptive UI", "Responsive · RTL/LTR"),
    ("02", "Local-First DB", "Drift · FTS5 · Hive"),
    ("03", "Real-Time Ops", "SignalR · JWT · RBAC"),
    ("04", "Release Flow", "3-Branch CI/CD · AAB"),
]


def render_icon(kind: str, x: float, y: float, color: str) -> str:
    if kind == "ui":
        return (
            f'<rect x="{x}" y="{y}" width="14" height="11" rx="2" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<line x1="{x + 3}" y1="{y + 14}" x2="{x + 11}" y2="{y + 14}" stroke="{color}" stroke-width="1.3"/>'
        )
    if kind == "arch":
        return (
            f'<polygon points="{x + 7},{y + 1} {x + 14},{y + 5} {x + 7},{y + 9} {x},{y + 5}" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<polyline points="{x},{y + 9} {x + 7},{y + 13} {x + 14},{y + 9}" fill="none" stroke="{color}" stroke-width="1.3"/>'
        )
    if kind == "db":
        return (
            f'<ellipse cx="{x + 7}" cy="{y + 3}" rx="6.5" ry="2.5" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<path d="M{x + 0.5} {y + 3}v8c0 1.4 2.9 2.5 6.5 2.5s6.5-1.1 6.5-2.5v-8" fill="none" stroke="{color}" stroke-width="1.3"/>'
        )
    if kind == "phone":
        return (
            f'<rect x="{x + 3}" y="{y + 1}" width="8" height="13" rx="1.6" fill="none" stroke="{color}" stroke-width="1.25"/>'
            f'<circle cx="{x + 7}" cy="{y + 11.5}" r="0.8" fill="{color}"/>'
        )
    if kind == "globe":
        return (
            f'<circle cx="{x + 7}" cy="{y + 7.5}" r="6" fill="none" stroke="{color}" stroke-width="1.25"/>'
            f'<ellipse cx="{x + 7}" cy="{y + 7.5}" rx="2.7" ry="6" fill="none" stroke="{color}" stroke-width="1.1"/>'
            f'<line x1="{x + 1}" y1="{y + 7.5}" x2="{x + 13}" y2="{y + 7.5}" stroke="{color}" stroke-width="1.1"/>'
        )
    if kind == "server":
        return (
            f'<rect x="{x + 1}" y="{y + 2}" width="12" height="4.5" rx="1.2" fill="none" stroke="{color}" stroke-width="1.2"/>'
            f'<rect x="{x + 1}" y="{y + 8.5}" width="12" height="4.5" rx="1.2" fill="none" stroke="{color}" stroke-width="1.2"/>'
            f'<circle cx="{x + 3.5}" cy="{y + 4.2}" r="0.8" fill="{color}"/>'
            f'<circle cx="{x + 3.5}" cy="{y + 10.7}" r="0.8" fill="{color}"/>'
        )
    # shield
    return (
        f'<path d="M{x + 7} {y + 1}l5.5 2.2v4.2c0 3.3-2.3 5.7-5.5 6.8-3.2-1.1-5.5-3.5-5.5-6.8v-4.2z" '
        f'fill="none" stroke="{color}" stroke-width="1.25"/>'
        f'<polyline points="{x + 4.5},{y + 7.5} {x + 6.5},{y + 9.5} {x + 9.8},{y + 5.5}" fill="none" stroke="{color}" stroke-width="1.2"/>'
    )


def build_architecture_strip() -> str:
    card_w = 278
    card_h = 68
    xs = [32, 341, 650]
    out = []
    for idx, (lx, layer) in enumerate(zip(xs, ARCH_LAYERS)):
        delay = round(idx * 0.5, 2)
        accent = layer["accent"]
        out.append(
            f'<rect x="{lx}" y="62" width="{card_w}" height="{card_h}" rx="10" fill="{BG_ELEV}" stroke="{BORDER_SUBTLE}" stroke-width="1" '
            f'style="animation:layerGlow 4.2s ease-in-out infinite {delay}s"/>\n'
            f'  <rect x="{lx + 14}" y="62" width="52" height="2" rx="1" fill="{accent}"/>\n'
            f'  <rect x="{lx + 14}" y="75" width="28" height="28" rx="8" fill="{BG_INNER}" stroke="{BORDER_STRONG}" stroke-width="1"/>\n'
            f'  {render_icon(layer["icon"], lx + 21, 82, accent)}\n'
            f'  <text x="{lx + 52}" y="84" class="mono" fill="{accent}" font-size="8.8" font-weight="700" letter-spacing="0.9">{esc(layer["num"])} · {esc(layer["layer"])}</text>\n'
            f'  <text x="{lx + 52}" y="101" class="sans" fill="{TEXT_PRIMARY}" font-size="13.2" font-weight="700">{esc(layer["title"])}</text>\n'
            f'  <text x="{lx + 52}" y="117" class="mono" fill="{TEXT_MUTED}" font-size="9.5">{esc(layer["sub"])}</text>'
        )
        if idx < len(ARCH_LAYERS) - 1:
            ax = lx + card_w + 3
            out.append(
                f'<line x1="{ax}" y1="96" x2="{ax + 21}" y2="96" stroke="{TEAL_LIGHT}" stroke-width="1.4" class="dash-flow"/>\n'
                f'  <polygon points="{ax + 20},92.5 {ax + 26},96 {ax + 20},99.5" fill="{GOLD}"/>'
            )
    return "\n  ".join(out)


def build_domain_matrices() -> str:
    positions = [(32, 146), (488, 146), (32, 310), (488, 310)]
    card_w = 440
    header_h = 34
    matrix_h = 114
    card_h = header_h + matrix_h  # 148px
    half_w = card_w / 2  # 220px

    out = []
    for d_idx, ((dx, dy), dom) in enumerate(zip(positions, DOMAINS)):
        delay = round(d_idx * 0.6, 2)
        accent = dom["accent"]
        skills = dom["skills"]
        rows = (len(skills) + 1) // 2
        row_h = matrix_h / rows

        cells = []
        for s_idx, skill in enumerate(skills):
            r, c = divmod(s_idx, 2)
            cx = dx + c * half_w
            cy = dy + header_h + r * row_h
            num_str = f"{s_idx + 1:02d}"
            cell_delay = round(d_idx * 0.35 + (r + c) * 0.25, 2)
            dot_col = TEAL_LIGHT if (s_idx + d_idx) % 2 == 0 else GOLD
            text_y = cy + row_h * 0.5 + 3.5

            cells.append(
                f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{half_w:.1f}" height="{row_h:.2f}" fill="{BG_CARD}" fill-opacity="0.72"/>\n'
                f'  <text x="{cx + 14:.1f}" y="{text_y:.1f}" class="mono" fill="{GOLD_DIM}" font-size="9.5" font-weight="700">{num_str}</text>\n'
                f'  <text x="{cx + 34:.1f}" y="{text_y:.1f}" class="mono" fill="{TEXT_PRIMARY}" font-size="10.4">{esc(skill)}</text>\n'
                f'  <g transform="translate({cx + half_w - 14:.1f}, {cy + row_h * 0.5:.1f})">\n'
                f'    <circle cx="0" cy="0" r="2.6" fill="{dot_col}" style="animation:dotWave 2.8s ease-in-out infinite {cell_delay}s"/>\n'
                f'  </g>'
            )

        # 1px Hairline dividers inside matrix (vertical center + horizontal row rules)
        grid_lines = [
            f'<line x1="{dx + half_w:.1f}" y1="{dy + header_h}" x2="{dx + half_w:.1f}" y2="{dy + card_h}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>'
        ]
        for r in range(1, rows):
            ly = dy + header_h + r * row_h
            grid_lines.append(
                f'<line x1="{dx}" y1="{ly:.2f}" x2="{dx + card_w}" y2="{ly:.2f}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>'
            )

        badge_w = 78
        out.append(
            f'<clipPath id="dclip-{d_idx}"><rect x="{dx}" y="{dy}" width="{card_w}" height="{card_h}" rx="11"/></clipPath>\n'
            f'  <g clip-path="url(#dclip-{d_idx})">\n'
            f'    <rect x="{dx}" y="{dy}" width="{card_w}" height="{header_h}" fill="{BG_ELEV}"/>\n'
            f'    {render_icon(dom["icon"], dx + 14, dy + 9.5, accent)}\n'
            f'    <text x="{dx + 36}" y="{dy + 21.5}" class="serif" fill="{accent}" font-size="13.5" font-weight="700">{esc(dom["num"])}</text>\n'
            f'    <text x="{dx + 58}" y="{dy + 21}" class="mono" fill="{TEXT_PRIMARY}" font-size="10.6" font-weight="700" letter-spacing="0.7">{esc(dom["title"])}</text>\n'
            f'    <rect x="{dx + card_w - badge_w - 12}" y="{dy + 8}" width="{badge_w}" height="18" rx="9" fill="{BG_INNER}" stroke="{BORDER_SUBTLE}" stroke-width="0.9"/>\n'
            f'    <text x="{dx + card_w - badge_w / 2 - 12:.1f}" y="{dy + 20}" text-anchor="middle" class="mono" fill="{TEAL_LIGHT}" font-size="8.6" font-weight="700">{esc(dom["badge"])}</text>\n'
            f'    {"".join(cells)}\n'
            f'    <line x1="{dx}" y1="{dy + header_h}" x2="{dx + card_w}" y2="{dy + header_h}" stroke="{BORDER_STRONG}" stroke-width="1"/>\n'
            f'    <rect x="{dx}" y="{dy + header_h - 0.8}" width="92" height="1.6" fill="{accent}" '
            f'style="animation:scanGlow 5.4s ease-in-out infinite {delay}s"/>\n'
            f'    {"".join(grid_lines)}\n'
            f'  </g>\n'
            f'  <rect x="{dx}" y="{dy}" width="{card_w}" height="{card_h}" rx="11" fill="none" stroke="{BORDER_SUBTLE}" stroke-width="1"/>'
        )
    return "\n  ".join(out)


def build_tooling_ledger() -> str:
    lx = 32
    ly = 474
    lw = 896
    lh = 48
    col_w = lw / 4  # 224px

    cols = []
    for idx, (num, title, sub) in enumerate(LEDGER_BAR):
        cx = lx + idx * col_w
        accent = GOLD if idx % 2 == 0 else TEAL_LIGHT
        cols.append(
            f'<text x="{cx + 16:.1f}" y="{ly + 20}" class="mono" fill="{accent}" font-size="10" font-weight="700">{num}</text>\n'
            f'  <text x="{cx + 36:.1f}" y="{ly + 20}" class="sans" fill="{TEXT_PRIMARY}" font-size="12" font-weight="700">{esc(title)}</text>\n'
            f'  <text x="{cx + 36:.1f}" y="{ly + 36}" class="mono" fill="{TEXT_MUTED}" font-size="9.5">{esc(sub)}</text>'
        )
        if idx > 0:
            cols.append(
                f'<line x1="{cx:.1f}" y1="{ly}" x2="{cx:.1f}" y2="{ly + lh}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>'
            )

    return (
        f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="10" fill="{BG_DEEP}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>\n'
        f'  {"".join(cols)}'
    )


def build_stack_svg() -> str:
    extra_styles = """
    @keyframes scanGlow{0%{transform:translateX(-95px);opacity:0}25%,75%{opacity:.85}100%{transform:translateX(440px);opacity:0}}
    @keyframes dotWave{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(.85)}}
    @keyframes layerGlow{0%,100%{stroke:#1E2830}50%{stroke:#2A6F7D}}
    """.strip()

    body = f"""  {top_header("02", "cat stack.config.json --architecture", "28 MODULES · PROD VERIFIED", GREEN, GREEN_BG)}

  <!-- Clean Architecture 3-Layer Signal Pipeline -->
  {build_architecture_strip()}

  <!-- 2x2 Asymmetric Hairline Specification Matrices -->
  {build_domain_matrices()}

  <!-- Seamless Bottom Tooling Ledger -->
  {build_tooling_ledger()}"""

    return wrap_svg_card(
        uid="stack",
        height=540,
        aria_label="Core Technical Stack — Architecture, Mobile, Web, Backend and CI/CD",
        body=body,
        extra_styles=extra_styles,
        glow_cx="80%",
        glow_cy="14%",
        teal_cx="20%",
        teal_cy="86%",
    )


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_stack_svg())
    print(f"Generated {OUTPUT_PATH} successfully!")


if __name__ == "__main__":
    main()
