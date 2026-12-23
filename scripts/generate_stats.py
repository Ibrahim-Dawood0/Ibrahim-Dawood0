import math
import os
from datetime import datetime, timezone
from svg_theme import (
    BG_ELEV,
    BORDER_SUBTLE,
    EMPTY_CELL,
    GOLD,
    GOLD_LIGHT,
    GREEN,
    GREEN_BG,
    TEAL,
    TEAL_DARK,
    TEAL_LIGHT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    esc,
    fetch_graphql_user,
    top_header,
    wrap_svg_card,
)

USERNAME = os.getenv("GITHUB_USERNAME", "Ibrahim-Dawood0")
OUTPUT_PATH = "assets/stats.svg"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, orderBy: {field: UPDATED_AT, direction: DESC}) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
    pullRequests(first: 1) { totalCount }
    issues(first: 1) { totalCount }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
"""


def fetch_github_data() -> dict:
    return fetch_graphql_user(GRAPHQL_QUERY, USERNAME, "ibrahim-profile-stats")


def compute_streak(days: list[dict]) -> int:
    streak = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx]["contributionCount"] == 0:
        idx -= 1
    while idx >= 0 and days[idx]["contributionCount"] > 0:
        streak += 1
        idx -= 1
    return streak


def build_stats_bars(stats: list[tuple[str, int]]) -> str:
    # Log-scaled bar heights with Petrol Teal base rising into Champagne Gold crown
    max_log = max(1.0, max(math.log1p(v) for _, v in stats))
    out = []
    for i, (label, val) in enumerate(stats):
        bx = 54 + i * 88
        cx = bx + 27
        if val <= 0:
            blocks = 1
        else:
            blocks = max(2, min(11, round((math.log1p(val) / max_log) * 11)))
        top_y = 208 - (blocks - 1) * 9
        out.append(
            f'<text x="{cx:.1f}" y="{top_y - 7}" text-anchor="middle" class="mono" fill="{TEXT_PRIMARY}" font-size="13" font-weight="700">{val}</text>'
        )
        for b in range(blocks):
            y = 208 - b * 9
            ratio = b / max(1, blocks - 1)
            if b == blocks - 1:
                fill = GOLD_LIGHT
            elif ratio > 0.65:
                fill = GOLD
            elif ratio > 0.35:
                fill = TEAL_LIGHT
            else:
                fill = TEAL
            d_wave = round(0.4 + i * 0.18 + b * 0.08, 2)
            out.append(
                f'<rect x="{bx}" y="{y}" width="54" height="7" rx="1.5" fill="{fill}" '
                f'style="animation:pxWave 2.8s ease-in-out infinite {d_wave}s"/>'
            )
        out.append(
            f'<text x="{cx:.1f}" y="232" text-anchor="middle" class="mono" fill="{TEXT_MUTED}" font-size="11">{esc(label)}</text>'
        )
    return "\n  ".join(out)


def allocate_waffle_counts(top_langs: list[tuple[str, int]]) -> list[int]:
    total = sum(size for _, size in top_langs) or 1
    raw = [(size / total) * 100.0 for _, size in top_langs]
    counts = [int(x) for x in raw]
    for i, c in enumerate(counts):
        if c == 0 and raw[i] > 0:
            counts[i] = 1
    diff = 100 - sum(counts)
    if diff > 0:
        order = sorted(range(len(raw)), key=lambda idx: raw[idx] - counts[idx], reverse=True)
        for k in range(diff):
            counts[order[k % len(order)]] += 1
    elif diff < 0:
        order = sorted(range(len(raw)), key=lambda idx: (counts[idx], raw[idx] - counts[idx]), reverse=True)
        for k in range(-diff):
            for idx in order:
                if counts[idx] > 1:
                    counts[idx] -= 1
                    break
    return counts


def build_languages_waffle(lang_totals: dict[str, int]) -> str:
    total_bytes = sum(lang_totals.values()) or 1
    top5 = sorted(lang_totals.items(), key=lambda x: x[1], reverse=True)[:5]
    colors = [GOLD, TEAL_LIGHT, TEXT_PRIMARY, TEAL, TEXT_MUTED]

    counts = allocate_waffle_counts(top5) if top5 else []
    cells = []
    for idx, cnt in enumerate(counts):
        cells.extend([colors[idx]] * cnt)
    cells = (cells + [EMPTY_CELL] * 100)[:100]

    out = []
    for i, fill in enumerate(cells):
        r, c = divmod(i, 10)
        x = 538 + c * 15
        y = 97 + r * 14.5
        d_wave = round(0.4 + (r + c) * 0.06, 2)
        out.append(
            f'<rect x="{x}" y="{y:.1f}" width="12" height="11.5" rx="1.8" fill="{fill}" '
            f'style="animation:pxWave 3.6s ease-in-out infinite {d_wave}s"/>'
        )

    for idx, (name, size) in enumerate(top5):
        pct = (size / total_bytes) * 100
        ly = 104 + idx * 27
        disp_name = name if len(name) <= 13 else name[:12] + "…"
        out.append(f'<rect x="706" y="{ly}" width="10" height="10" rx="2" fill="{colors[idx]}"/>')
        out.append(f'<text x="724" y="{ly + 9.5}" class="mono" fill="{TEXT_PRIMARY}" font-size="12">{esc(disp_name)}</text>')
        out.append(f'<text x="908" y="{ly + 9.5}" text-anchor="end" class="mono" fill="{TEXT_MUTED}" font-size="12">{pct:.1f}%</text>')
    return "\n  ".join(out)


def build_heatmap(weeks: list[dict], total_contribs: int, current_streak: int) -> str:
    recent_weeks = weeks[-46:]
    out = []
    last_month = ""
    for w_idx, week in enumerate(recent_weeks):
        x = 84 + w_idx * 14
        days = week["contributionDays"]
        if days:
            dt = datetime.strptime(days[0]["date"], "%Y-%m-%d")
            m = dt.strftime("%b")
            if m != last_month and w_idx < 44:
                out.append(f'<text x="{x}" y="298" class="mono" fill="{TEXT_MUTED}" font-size="9.5">{m}</text>')
                last_month = m
        for d_idx, day in enumerate(days):
            y = 307 + d_idx * 13.0
            cnt = day["contributionCount"]
            # Petrol Teal -> Champagne Gold activity intensity ramp
            fill = (
                EMPTY_CELL
                if cnt == 0
                else (TEAL_DARK if cnt <= 2 else (TEAL if cnt <= 5 else (GOLD if cnt <= 9 else GOLD_LIGHT)))
            )
            out.append(
                f'<rect x="{x}" y="{y:.1f}" width="11" height="10.2" rx="1.8" fill="{fill}"/>'
            )

    # Highlight box around the latest 5 weeks
    out.append(
        f'<rect x="655" y="304" width="73" height="94" rx="4" fill="none" stroke="{GOLD_LIGHT}" stroke-width="1.4" '
        f'style="animation:glowBox 2.2s ease-in-out infinite"/>'
    )
    out.append(f'<text x="752" y="330" class="mono" fill="{GOLD_LIGHT}" font-size="22" font-weight="800">{total_contribs}</text>')
    out.append(f'<text x="752" y="348" class="mono" fill="{TEXT_MUTED}" font-size="10.8">contributions this year</text>')
    out.append(f'<text x="752" y="380" class="mono" fill="{TEXT_PRIMARY}" font-size="18" font-weight="700">{current_streak} days</text>')
    out.append(f'<text x="752" y="396" class="mono" fill="{TEAL_LIGHT}" font-size="10.8">current streak</text>')
    return "\n  ".join(out)


def main() -> None:
    user = fetch_github_data()
    repos = user["repositories"]["nodes"]
    total_repos = user["repositories"]["totalCount"]
    total_stars = sum(r["stargazerCount"] for r in repos)
    total_prs = user["pullRequests"]["totalCount"]
    total_issues = user["issues"]["totalCount"]
    cc = user["contributionsCollection"]
    total_commits = cc["totalCommitContributions"] + cc["restrictedContributionsCount"]

    lang_totals = {}
    for r in repos:
        for edge in r["languages"]["edges"]:
            name = edge["node"]["name"]
            lang_totals[name] = lang_totals.get(name, 0) + edge["size"]

    cal = cc["contributionCalendar"]
    all_days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    streak = compute_streak(all_days)
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    stats = [
        ("commits", total_commits),
        ("PRs", total_prs),
        ("issues", total_issues),
        ("stars", total_stars),
        ("repos", total_repos),
    ]

    extra_styles = (
        f"@keyframes pxWave{{0%,100%{{opacity:1}}50%{{opacity:.52}}}}"
        f"@keyframes glowBox{{0%,100%{{stroke:{GOLD_LIGHT};opacity:1}}50%{{stroke:{TEAL_LIGHT};opacity:.5}}}}"
    )

    body = f"""  {top_header("03", f"gh api graphql --user {USERNAME}", "AUTO-UPDATED · 12H", GREEN, GREEN_BG, y=22)}

  <!-- Top Left: Stats Bars -->
  <rect x="32" y="64" width="472" height="184" rx="11" fill="{BG_ELEV}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <rect x="48" y="78" width="8" height="8" rx="1.5" fill="{GOLD}" class="blink"/>
  <text x="64" y="86" class="mono" fill="{TEXT_PRIMARY}" font-size="12.5" font-weight="700">stats</text>
  {build_stats_bars(stats)}

  <!-- Top Right: Languages Waffle -->
  <rect x="518" y="64" width="410" height="184" rx="11" fill="{BG_ELEV}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <rect x="534" y="78" width="8" height="8" rx="1.5" fill="{TEAL_LIGHT}" class="blink"/>
  <text x="550" y="86" class="mono" fill="{TEXT_PRIMARY}" font-size="12.5" font-weight="700">languages</text>
  {build_languages_waffle(lang_totals)}

  <!-- Bottom: Heatmap & Streak -->
  <rect x="32" y="262" width="896" height="150" rx="11" fill="{BG_ELEV}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <rect x="48" y="276" width="8" height="8" rx="1.5" fill="{GOLD}" class="blink"/>
  <text x="64" y="284" class="mono" fill="{TEXT_PRIMARY}" font-size="12.5" font-weight="700">streak</text>
  <text x="48" y="324" class="mono" fill="{TEXT_MUTED}" font-size="9.5">Mon</text>
  <text x="48" y="351" class="mono" fill="{TEXT_MUTED}" font-size="9.5">Wed</text>
  <text x="48" y="378" class="mono" fill="{TEXT_MUTED}" font-size="9.5">Fri</text>
  {build_heatmap(cal["weeks"], cal["totalContributions"], streak)}

  <text x="914" y="428" text-anchor="end" class="mono" fill="{TEXT_MUTED}" font-size="9.5">Updated {updated}</text>"""

    svg = wrap_svg_card(
        uid="stats",
        height=442,
        aria_label="GitHub Activity, Languages and Contribution Streak",
        body=body,
        extra_styles=extra_styles,
        glow_cx="84%",
        glow_cy="16%",
        teal_cx="16%",
        teal_cy="84%",
    )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {OUTPUT_PATH} successfully!")


if __name__ == "__main__":
    main()
