import os
from svg_theme import (
    AMBER_BG,
    BG_CARD,
    BG_DEEP,
    BG_ELEV,
    BG_HOVER,
    BG_TAB,
    BORDER_STRONG,
    BORDER_SUBTLE,
    GOLD,
    GOLD_DIM,
    GOLD_LIGHT,
    GREEN,
    GREEN_BG,
    TEAL,
    TEAL_BG,
    TEAL_LIGHT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    esc,
    est_mono_w,
    live_badge,
    render_pills,
    top_header,
    wrap_svg_card,
)

PROJECTS = [
    {
        "filename": "assets/project-mot7km.svg",
        "index": "01",
        "tab_label": "01  ·  MOT7KM",
        "platforms": ["Mobile", "Desktop", "Web"],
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
        "tab_label": "02  ·  STUDYSYNC",
        "platforms": ["Mobile", "Web"],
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
        "tab_label": "03  ·  NOORAK",
        "platforms": ["Mobile", "Desktop", "Web"],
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
    extra_styles = """
    @keyframes kpiPulse{0%,100%{stroke-opacity:.85}50%{stroke-opacity:.35}}
    @keyframes nodeBeat{0%,100%{border-color:#2A6F7D;opacity:1}50%{opacity:.78}}
    """.strip()

    # Folder-tab geometry modeled after FolderProjectCard.tsx
    tab_w = max(148, round(est_mono_w(p["tab_label"], 10.5) + 34))
    tab_path = (
        f"M 32 50 L 32 30 Q 32 21 41 21 L {32 + tab_w - 14} 21 "
        f"Q {32 + tab_w - 2} 21 {32 + tab_w} 33 L {32 + tab_w + 8} 50"
    )
    sheet_path = (
        f"M 32 50 L 916 50 Q 928 50 928 62 L 928 282 Q 928 294 916 294 "
        f"L 44 294 Q 32 294 32 282 Z"
    )

    # Platform chips opposite the stepped tab
    plat_chips = []
    px = 32.0 + tab_w + 22.0
    for plat in p["platforms"]:
        pw = round(est_mono_w(plat, 9.5) + 24, 1)
        plat_chips.append(
            f'<rect x="{px:.1f}" y="22" width="{pw:.1f}" height="21" rx="10.5" fill="{BG_ELEV}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>\n'
            f'  <circle cx="{px + 10:.1f}" cy="32.5" r="2.6" fill="{TEAL_LIGHT}"/>\n'
            f'  <text x="{px + 17:.1f}" y="35.8" class="mono" fill="{TEXT_SECONDARY}" font-size="9.5">{esc(plat)}</text>'
        )
        px += pw + 6

    bullets_svg = []
    for i, bullet in enumerate(p["bullets"]):
        y = 177 + i * 29
        b_color = TEAL_LIGHT if i == 0 else GOLD
        bullets_svg.append(
            f'<polygon points="52,{y - 8} 56,{y - 4} 52,{y} 48,{y - 4}" fill="{b_color}"/>\n'
            f'  <text x="66" y="{y}" class="sans" fill="{TEXT_SECONDARY}" font-size="11.6">{esc(bullet)}</text>'
        )

    pills_svg, _ = render_pills(
        p["stack"],
        x_start=48,
        y_start=230,
        max_x=594,
        font_size=9.7,
        height=22,
        gap_x=6.0,
        gap_y=6.0,
        pad_x=13.5,
        fill=BG_HOVER,
        stroke=BORDER_SUBTLE,
        text_color=TEXT_PRIMARY,
    )

    kpi_svg = []
    kw = 84
    gap = 8
    start_x = 626
    for i, (val, lbl) in enumerate(p["kpis"]):
        kx = start_x + i * (kw + gap)
        delay = round(i * 0.55, 2)
        stroke_col = TEAL_LIGHT if i == 1 else GOLD_DIM
        kpi_svg.append(
            f'<rect x="{kx}" y="104" width="{kw}" height="56" rx="8" fill="{BG_ELEV}" stroke="{stroke_col}" stroke-width="1" '
            f'style="animation:kpiPulse 3.6s ease-in-out infinite {delay}s"/>\n'
            f'  <text x="{kx + kw / 2:.1f}" y="128" text-anchor="middle" class="mono" fill="{GOLD_LIGHT}" font-size="12.6" font-weight="700">{esc(val)}</text>\n'
            f'  <text x="{kx + kw / 2:.1f}" y="146" text-anchor="middle" class="sans" fill="{TEXT_MUTED}" font-size="9.3">{esc(lbl)}</text>'
        )

    flow_svg = []
    nw = 80
    n_gap = 14
    for i, node in enumerate(p["flow_nodes"]):
        nx = 626 + i * (nw + n_gap)
        delay = round(i * 0.4, 2)
        flow_svg.append(
            f'<rect x="{nx}" y="180" width="{nw}" height="32" rx="7" fill="{BG_TAB}" stroke="{TEAL}" stroke-width="1" '
            f'style="animation:nodeBeat 3s ease-in-out infinite {delay}s"/>\n'
            f'  <text x="{nx + nw / 2:.1f}" y="199.5" text-anchor="middle" class="mono" fill="{TEXT_PRIMARY}" font-size="8.8">{esc(node)}</text>'
        )
        if i < len(p["flow_nodes"]) - 1:
            ax = nx + nw + 1
            flow_svg.append(
                f'<line x1="{ax}" y1="196" x2="{ax + 10}" y2="196" stroke="{TEAL_LIGHT}" stroke-width="1.3" class="dash-flow"/>\n'
                f'  <polygon points="{ax + 9},193 {ax + 13},196 {ax + 9},199" fill="{GOLD}"/>'
            )

    body = f"""  <!-- Stepped Architectural Folder Tab (Portfolio FolderProjectCard Style) -->
  <path d="{tab_path}" fill="{BG_TAB}" stroke="{GOLD_DIM}" stroke-width="1.1"/>
  <circle cx="48" cy="35.5" r="3" fill="{GOLD}" class="blink"/>
  <text x="59" y="39" class="mono" fill="{GOLD_LIGHT}" font-size="10.2" font-weight="700">{esc(p["tab_label"])}</text>

  <!-- Platform Chips & Live Ping Badge -->
  {chr(10) + "  ".join(plat_chips)}
  {live_badge(928, 20.5, p["badge"], p["badge_color"], p["badge_bg"])}

  <!-- Main Elevated Folder Sheet -->
  <path d="{sheet_path}" fill="{BG_ELEV}" stroke="{BORDER_STRONG}" stroke-width="1.1"/>
  <path d="M 32.5 50 L {32 + tab_w + 7} 50" stroke="{BG_TAB}" stroke-width="2.2"/>

  <!-- Left Content -->
  <text x="48" y="88" class="sans" fill="{TEXT_PRIMARY}" font-size="19.5" font-weight="700">{esc(p["title"])}</text>
  <text x="48" y="110" class="mono" fill="{GOLD}" font-size="11.5" font-weight="600">{esc(p["role"])}</text>
  <text x="48" y="135" class="sans" fill="{TEXT_SECONDARY}" font-size="11.8">{esc(p["summary"])}</text>

  <line x1="48" y1="151" x2="594" y2="151" stroke="{BORDER_SUBTLE}" stroke-width="1"/>

  {chr(10) + "  ".join(bullets_svg)}
  {pills_svg}

  <!-- Right Deep Visual Telemetry Stage -->
  <rect x="612" y="66" width="298" height="212" rx="12" fill="{BG_DEEP}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <circle cx="628" cy="84" r="3" fill="{TEAL_LIGHT}" class="blink"/>
  <text x="639" y="88" class="mono" fill="{GOLD_LIGHT}" font-size="10" font-weight="700" letter-spacing="0.9">{esc(p["panel_title"])}</text>

  {chr(10) + "  ".join(kpi_svg)}
  {chr(10) + "  ".join(flow_svg)}

  <line x1="626" y1="232" x2="896" y2="232" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <text x="626" y="256" class="mono" fill="{TEXT_MUTED}" font-size="9.8">PRODUCTION GRADE</text>
  <text x="896" y="256" text-anchor="end" class="mono" fill="{GOLD}" font-size="10" font-weight="600">{esc(p["footer_tag"])} &#8599;</text>"""

    return wrap_svg_card(
        uid=uid,
        height=312,
        aria_label=p["title"],
        body=body,
        extra_styles=extra_styles,
        spine=False,
        glow_cx="82%",
        glow_cy="24%",
        teal_cx="18%",
        teal_cy="80%",
    )


def build_additional_work_svg() -> str:
    cards = []
    positions = [32, 488]
    card_w = 440
    card_h = 114
    for idx, (cx, item) in enumerate(zip(positions, ADDITIONAL_WORK)):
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
        accent_c = TEAL_LIGHT if idx == 0 else GOLD
        cards.append(
            f'<rect x="{cx}" y="66" width="{card_w}" height="{card_h}" rx="11" fill="{BG_ELEV}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>\n'
            f'  <rect x="{cx}" y="78" width="2.8" height="{card_h - 24}" rx="1.4" fill="{accent_c}"/>\n'
            f'  <text x="{cx + 16}" y="90" class="sans" fill="{TEXT_PRIMARY}" font-size="14.5" font-weight="700">{esc(item["title"])}</text>\n'
            f'  <text x="{cx + 16}" y="108" class="mono" fill="{TEAL_LIGHT}" font-size="10.2" font-weight="600">{esc(item["platforms"])}</text>\n'
            f'  <text x="{cx + 16}" y="127" class="sans" fill="{TEXT_SECONDARY}" font-size="11.2">{esc(item["desc"])}</text>\n'
            f'  {pills_svg}'
        )

    body = f"""  {top_header("01+", "ls ./additional-work", "SHIPPED SYSTEMS", TEAL_LIGHT, TEAL_BG, y=22)}
  {chr(10) + "  ".join(cards)}"""

    return wrap_svg_card(
        uid="addwork",
        height=202,
        aria_label="Additional Software Engineering Work",
        body=body,
        glow_cx="82%",
        glow_cy="20%",
        teal_cx="18%",
        teal_cy="80%",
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
