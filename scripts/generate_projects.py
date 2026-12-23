import os
from svg_theme import (
    AMBER_BG,
    BG_CARD,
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

PROJECTS = [
    {
        "filename": "assets/project-mot7km.svg",
        "index": "01",
        "cmd": "mot7km --saas --pos",
        "title": "Mot7km — F&B SaaS & POS Platform",
        "role": "Co-Founder & Flutter Developer",
        "badge": "ACTIVE · PRODUCTION",
        "badge_color": GREEN,
        "badge_bg": GREEN_BG,
        "summary": "Restaurant & cafe platform uniting owner dashboards, QR menus & live branch ops.",
        "bullets": [
            "Offline-ready Flutter Desktop POS & mobile ops apps with RTL/LTR & Material 3.",
            "ASP.NET Core & NestJS APIs with JWT/Refresh auth, 4-role RBAC & SignalR sync.",
        ],
        "stack": [
            "Flutter",
            "Desktop POS",
            "ASP.NET Core",
            "NestJS",
            "SignalR",
            "Next.js",
            "PostgreSQL",
        ],
        "panel_title": "SYSTEM ARCHITECTURE",
        "kpis": [
            ("POS + QR", "Cross-Platform"),
            ("4 Roles", "RBAC Auth"),
            ("Real-Time", "SignalR Sync"),
        ],
        "flow_nodes": ["Desktop POS", ".NET + NestJS", "QR Menu"],
        "footer_tag": "mot7km.store",
    },
    {
        "filename": "assets/project-studysync.svg",
        "index": "02",
        "cmd": "studysync --scu --mobile",
        "title": "StudySync — University Academic Platform",
        "role": "Team Lead & Mobile Developer",
        "badge": "PRIVATE · SCU",
        "badge_color": GOLD,
        "badge_bg": AMBER_BG,
        "summary": "University platform for SCU combining a web portal, backend services & offline app.",
        "bullets": [
            "Flutter app for Students, Instructors & Admins with BLoC/Cubit & QR attendance.",
            "3-branch GitHub Actions CI/CD (dev -> test -> main) for Split-ABI & AAB builds.",
        ],
        "stack": [
            "Flutter",
            "BLoC / Cubit",
            "Offline-First",
            "GetIt",
            "Next.js",
            "GitHub Actions",
        ],
        "panel_title": "RELEASE PIPELINE",
        "kpis": [
            ("3 Roles", "Multi-Tenant"),
            ("3-Branch", "CI/CD Flow"),
            ("Offline", "Local Sync"),
        ],
        "flow_nodes": ["dev", "test", "main -> AAB"],
        "footer_tag": "3AMI Team · SCU",
    },
    {
        "filename": "assets/project-noorak.svg",
        "index": "03",
        "cmd": "noorak --open-source",
        "title": "Noorak — Offline-First Islamic Companion",
        "role": "Creator & Maintainer",
        "badge": "OPEN SOURCE · AD-FREE",
        "badge_color": GREEN,
        "badge_bg": GREEN_BG,
        "summary": "Open-source Islamic companion with native Adhan engines, FTS5 search & release portal.",
        "bullets": [
            "14-day rolling Adhan alarms (adhan2, AlarmManager), check-in & offline Qibla.",
            "114-Surah Mushaf, 16,674+ FTS5 Hadiths in Drift SQLite & Next.js/Supabase portal.",
        ],
        "stack": [
            "Flutter",
            "Drift + FTS5",
            "Kotlin / Swift",
            "Win32 / D2D",
            "Next.js",
            "Supabase",
        ],
        "panel_title": "NATIVE ENGINE & SCALE",
        "kpis": [
            ("16.6K+", "FTS5 Hadiths"),
            ("159", "Passing Tests"),
            ("14-Day", "Native Adhan"),
        ],
        "flow_nodes": ["Android Kt", "iOS Swift", "Win32 D2D"],
        "footer_tag": "noorak.vercel.app",
    },
]

ADDITIONAL_WORK = [
    {
        "title": "Donation Management System",
        "platforms": "Android · Windows · C# API",
        "desc": "End-to-end charity operations built with Clean Architecture, BLoC/Cubit & Dio.",
        "pills": ["Flutter Mobile", "Flutter Desktop", "C# API", "BLoC / Cubit"],
    },
    {
        "title": "Student Information System",
        "platforms": "Windows Desktop",
        "desc": "Desktop records manager built with MVVM + Cubit for 500+ students & export.",
        "pills": ["Windows Desktop", "MVVM + Cubit", "500+ Records", "Data Export"],
    },
]


def build_project_svg(p: dict) -> str:
    uid = f'proj-{p["index"]}'

    bullets_svg = []
    for i, bullet in enumerate(p["bullets"]):
        y = 171 + i * 29
        bullets_svg.append(
            f'<polygon points="36,{y - 8} 40,{y - 4} 36,{y} 32,{y - 4}" fill="{GOLD}"/>\n'
            f'  <text x="50" y="{y}" class="sans" fill="{TEXT_SECONDARY}" font-size="11.8">{esc(bullet)}</text>'
        )

    pills_svg, _ = render_pills(
        p["stack"],
        x_start=32,
        y_start=224,
        max_x=598,
        font_size=9.8,
        height=22,
        gap_x=6.0,
        gap_y=6.0,
        pad_x=14.0,
        fill=BG_PANEL,
        stroke=BORDER_SUBTLE,
        text_color=TEXT_PRIMARY,
    )

    kpi_svg = []
    kw = 88
    gap = 8
    start_x = 632
    for i, (val, lbl) in enumerate(p["kpis"]):
        kx = start_x + i * (kw + gap)
        kpi_svg.append(
            f'<rect x="{kx}" y="100" width="{kw}" height="56" rx="7" fill="{BG_CARD}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>\n'
            f'  <text x="{kx + kw / 2:.1f}" y="124" text-anchor="middle" class="mono" fill="{GOLD}" font-size="13" font-weight="700">{esc(val)}</text>\n'
            f'  <text x="{kx + kw / 2:.1f}" y="143" text-anchor="middle" class="sans" fill="{TEXT_MUTED}" font-size="9.5">{esc(lbl)}</text>'
        )

    flow_svg = []
    nw = 84
    n_gap = 14
    for i, node in enumerate(p["flow_nodes"]):
        nx = 632 + i * (nw + n_gap)
        flow_svg.append(
            f'<rect x="{nx}" y="176" width="{nw}" height="32" rx="6" fill="{BG_INNER}" stroke="{GOLD_DIM}" stroke-width="0.9"/>\n'
            f'  <text x="{nx + nw / 2:.1f}" y="195.5" text-anchor="middle" class="mono" fill="{TEXT_PRIMARY}" font-size="9.0">{esc(node)}</text>'
        )
        if i < len(p["flow_nodes"]) - 1:
            ax = nx + nw + 2
            flow_svg.append(
                f'<line x1="{ax}" y1="192" x2="{ax + 8}" y2="192" stroke="{GOLD}" stroke-width="1.2"/>\n'
                f'  <polygon points="{ax + 8},189 {ax + 11},192 {ax + 8},195" fill="{GOLD}"/>'
            )

    body = f"""  {top_header(p["index"], p["cmd"], p["badge"], p["badge_color"], p["badge_bg"], y=22)}

  <!-- Left Content -->
  <text x="32" y="82" class="sans" fill="{TEXT_PRIMARY}" font-size="20" font-weight="700">{esc(p["title"])}</text>
  <text x="32" y="104" class="mono" fill="{GOLD}" font-size="11.8" font-weight="600">{esc(p["role"])}</text>
  <text x="32" y="129" class="sans" fill="{TEXT_SECONDARY}" font-size="12.0">{esc(p["summary"])}</text>

  <line x1="32" y1="145" x2="596" y2="145" stroke="{BORDER_SUBTLE}" stroke-width="1"/>

  {chr(10) + "  ".join(bullets_svg)}
  {pills_svg}

  <!-- Right Telemetry Panel -->
  <rect x="616" y="64" width="312" height="210" rx="10" fill="{BG_PANEL}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <circle cx="632" cy="82" r="3" fill="{GOLD}"/>
  <text x="642" y="86" class="mono" fill="{GOLD_LIGHT}" font-size="10.2" font-weight="700" letter-spacing="0.9">{esc(p["panel_title"])}</text>

  {chr(10) + "  ".join(kpi_svg)}
  {chr(10) + "  ".join(flow_svg)}

  <line x1="632" y1="228" x2="912" y2="228" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <text x="632" y="252" class="mono" fill="{TEXT_MUTED}" font-size="10.2">PRODUCTION GRADE</text>
  <text x="912" y="252" text-anchor="end" class="mono" fill="{GOLD}" font-size="10.2" font-weight="600">{esc(p["footer_tag"])} &#8599;</text>"""

    return wrap_svg_card(
        uid=uid,
        height=296,
        aria_label=p["title"],
        body=body,
    )


def build_additional_work_svg() -> str:
    cards = []
    positions = [32, 488]
    card_w = 440
    card_h = 114
    for cx, item in zip(positions, ADDITIONAL_WORK):
        pills_svg, _ = render_pills(
            item["pills"],
            x_start=cx + 16,
            y_start=140,
            max_x=cx + card_w - 16,
            font_size=9.5,
            height=22,
            gap_x=6.0,
            pad_x=13.0,
            fill=BG_CARD,
            stroke=BORDER_SUBTLE,
            text_color=TEXT_PRIMARY,
        )
        cards.append(
            f'<rect x="{cx}" y="66" width="{card_w}" height="{card_h}" rx="10" fill="{BG_PANEL}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>\n'
            f'  <text x="{cx + 16}" y="90" class="sans" fill="{TEXT_PRIMARY}" font-size="14.5" font-weight="700">{esc(item["title"])}</text>\n'
            f'  <text x="{cx + 16}" y="108" class="mono" fill="{GOLD}" font-size="10.2" font-weight="600">{esc(item["platforms"])}</text>\n'
            f'  <text x="{cx + 16}" y="127" class="sans" fill="{TEXT_SECONDARY}" font-size="11.2">{esc(item["desc"])}</text>\n'
            f'  {pills_svg}'
        )

    body = f"""  {top_header("01+", "ls ./additional-work", "SHIPPED SYSTEMS", GOLD, AMBER_BG, y=22)}
  {chr(10) + "  ".join(cards)}"""

    return wrap_svg_card(
        uid="addwork",
        height=202,
        aria_label="Additional Software Engineering Work",
        body=body,
    )


def main() -> None:
    os.makedirs("assets", exist_ok=True)
    for project in PROJECTS:
        with open(project["filename"], "w", encoding="utf-8") as f:
            f.write(build_project_svg(project))
        print(f"Generated {project['filename']} successfully!")

    add_path = "assets/additional-work.svg"
    with open(add_path, "w", encoding="utf-8") as f:
        f.write(build_additional_work_svg())
    print(f"Generated {add_path} successfully!")


if __name__ == "__main__":
    main()
