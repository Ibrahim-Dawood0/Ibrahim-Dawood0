import os
from datetime import datetime, timezone
from svg_theme import (
    AMBER_BG,
    BG_ELEV,
    BG_INNER,
    BORDER_SUBTLE,
    GOLD,
    GOLD_LIGHT,
    TEAL,
    TEAL_DARK,
    TEAL_LIGHT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    esc,
    fetch_graphql_user,
    top_header,
    wrap_svg_card,
)

USERNAME = os.getenv("GITHUB_USERNAME", "Ibrahim-Dawood0")
OUTPUT_PATH = "assets/projects.svg"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    pinnedItems(first: 4, types: REPOSITORY) {
      nodes {
        ... on Repository {
          name
          description
          isPrivate
          stargazerCount
          forkCount
          primaryLanguage { name color }
        }
      }
    }
    repositories(first: 4, ownerAffiliations: OWNER, isFork: false, orderBy: {field: STARGAZERS, direction: DESC}) {
      nodes {
        name
        description
        isPrivate
        stargazerCount
        forkCount
        primaryLanguage { name color }
      }
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
      }
    }
  }
}
"""


def fetch_data() -> dict:
    return fetch_graphql_user(GRAPHQL_QUERY, USERNAME, "ibrahim-profile-projects")


def truncate(text: str, max_len: int = 58) -> str:
    if not text:
        return "Clean Architecture · Production Software"
    cleaned = " ".join(text.strip().split())
    if len(cleaned) <= max_len:
        return cleaned
    cut = cleaned[: max_len - 1]
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    return cut.rstrip(" ,;—-") + "…"


def build_cards(repos: list[dict]) -> str:
    positions = [(32, 64), (488, 64), (32, 184), (488, 184)]
    card_w = 440
    card_h = 108
    meter_colors = [TEAL_DARK, TEAL_LIGHT, GOLD, GOLD_LIGHT]
    out = []
    for idx, ((x, y), repo) in enumerate(zip(positions, repos[:4])):
        raw_name = repo["name"]
        display_name = raw_name if len(raw_name) <= 34 else f"{raw_name[:22]}…{raw_name[-10:]}"
        name = esc(display_name)
        desc = esc(truncate(repo.get("description") or "", 58))
        vis = "Private" if repo.get("isPrivate") else "Public"
        lang_obj = repo.get("primaryLanguage") or {}
        lang = esc(lang_obj.get("name") or "Dart")
        lang_color = lang_obj.get("color") or GOLD
        stars = repo.get("stargazerCount", 0)
        forks = repo.get("forkCount", 0)

        meter_rects = []
        for m_idx, m_fill in enumerate(meter_colors):
            md = round(idx * 0.35 + m_idx * 0.22, 2)
            meter_rects.append(
                f'<rect x="{x + 382 + m_idx * 10}" y="{y + 20}" width="7" height="7" rx="1.5" fill="{m_fill}" '
                f'style="animation:meterWave 2.4s ease-in-out infinite {md}s"/>'
            )

        star_x = x + card_w - 64
        fork_x = x + card_w - 30
        out.append(
            f'<rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="11" fill="{BG_ELEV}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>\n'
            f'  <text x="{x + 18}" y="{y + 28}" class="mono" fill="{GOLD_LIGHT}" font-size="12.2" font-weight="700">{name}</text>\n'
            f'  <rect x="{x + 314}" y="{y + 15}" width="54" height="17" rx="8.5" fill="{BG_INNER}" stroke="{TEAL}" stroke-opacity="0.55" stroke-width="0.9"/>\n'
            f'  <text x="{x + 341}" y="{y + 26.5}" text-anchor="middle" class="mono" fill="{TEXT_SECONDARY}" font-size="9.3">{vis}</text>\n'
            f'  {"".join(meter_rects)}\n'
            f'  <text x="{x + 18}" y="{y + 54}" class="sans" fill="{TEXT_SECONDARY}" font-size="11.8">{desc}</text>\n'
            f'  <circle cx="{x + 22}" cy="{y + 84}" r="4.5" fill="{lang_color}"/>\n'
            f'  <text x="{x + 34}" y="{y + 88}" class="mono" fill="{TEXT_PRIMARY}" font-size="11.2">{lang}</text>\n'
            f'  <path d="M{star_x} {y + 79}l1.5 3.1 3.4.5-2.5 2.4.6 3.4-3-1.6-3 1.6.6-3.4-2.5-2.4 3.4-.5z" fill="{GOLD}"/>\n'
            f'  <text x="{star_x + 8}" y="{y + 88}" class="mono" fill="{TEXT_MUTED}" font-size="10.8">{stars}</text>\n'
            f'  <circle cx="{fork_x}" cy="{y + 80.5}" r="1.4" fill="none" stroke="{TEAL_LIGHT}" stroke-width="1.2"/>\n'
            f'  <circle cx="{fork_x + 5}" cy="{y + 80.5}" r="1.4" fill="none" stroke="{TEAL_LIGHT}" stroke-width="1.2"/>\n'
            f'  <circle cx="{fork_x + 2.5}" cy="{y + 87.5}" r="1.4" fill="none" stroke="{TEAL_LIGHT}" stroke-width="1.2"/>\n'
            f'  <path d="M{fork_x} {y + 82}v1.5c0 1.2 2.5 1.2 2.5 2.5m2.5-4v1.5c0 1.2-2.5 1.2-2.5 2.5" fill="none" stroke="{TEAL_LIGHT}" stroke-width="1.1"/>\n'
            f'  <text x="{fork_x + 10}" y="{y + 88}" class="mono" fill="{TEXT_MUTED}" font-size="10.8">{forks}</text>'
        )
    return "\n  ".join(out)


def build_terminal_bar() -> str:
    bars = []
    for i in range(51):
        bx = 50 + i * 17
        delay = round(i * 0.04, 2)
        if i < 16:
            fill = TEAL
        elif i < 32:
            fill = TEAL_LIGHT
        elif i < 45:
            fill = GOLD
        else:
            fill = GOLD_LIGHT
        bars.append(
            f'<rect x="{bx}" y="368" width="12" height="12" rx="2" fill="{fill}" '
            f'style="opacity:.32;animation:termBar 3.6s ease-in-out infinite {delay}s"/>'
        )
    return "\n  ".join(bars)


def main() -> None:
    user = fetch_data()
    pinned = [n for n in user["pinnedItems"]["nodes"] if n]
    seen = {r["name"] for r in pinned}
    for r in user["repositories"]["nodes"]:
        if len(pinned) >= 4:
            break
        if r["name"] not in seen:
            pinned.append(r)
            seen.add(r["name"])

    total_contribs = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    extra_styles = """
    @keyframes termBar{0%,100%{opacity:.28}25%,75%{opacity:1}}
    @keyframes meterWave{0%,100%{opacity:1}50%{opacity:.35}}
    @keyframes cursorBlink{0%,49%{opacity:1}50%,100%{opacity:0}}
    """.strip()

    body = f"""  {top_header("01*", "gh repo list --pinned", "LIVE PINNED REPOS", GOLD, AMBER_BG, y=22)}
  {build_cards(pinned)}

  <rect x="32" y="308" width="896" height="90" rx="11" fill="{BG_ELEV}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <text x="50" y="332" class="mono" fill="{TEAL_LIGHT}" font-size="12.5" font-weight="700">$ <tspan fill="{TEXT_PRIMARY}">git push origin main</tspan></text>
  <rect x="218" y="321" width="7" height="13" rx="1" fill="{GOLD}" style="animation:cursorBlink 1.1s steps(1) infinite"/>
  <text x="50" y="353" class="mono" fill="{TEXT_MUTED}" font-size="11.5">Writing objects: 100% ({total_contribs}/{total_contribs}), done.</text>
  {build_terminal_bar()}
  <text x="914" y="421" text-anchor="end" class="mono" fill="{TEXT_MUTED}" font-size="9.5">Updated {updated}</text>"""

    svg = wrap_svg_card(
        uid="projgrid",
        height=434,
        aria_label="Pinned GitHub Repositories and Activity",
        body=body,
        extra_styles=extra_styles,
        glow_cx="82%",
        glow_cy="16%",
        teal_cx="18%",
        teal_cy="84%",
    )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {OUTPUT_PATH} successfully!")


if __name__ == "__main__":
    main()
