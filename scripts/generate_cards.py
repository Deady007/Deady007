#!/usr/bin/env python3
"""Generate matte dark monospace SVG showcase cards for Deady007/README.md."""

from pathlib import Path
import json
import subprocess

ASSETS = Path(__file__).resolve().parent.parent / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)


def query_github():
    query = """
    {
      user(login: "Deady007") {
        repositories(first: 100, isFork: false, ownerAffiliations: OWNER) {
          totalCount
          nodes {
            isPrivate
            stargazerCount
            languages(first: 10) {
              edges {
                size
                node { name color }
              }
            }
          }
        }
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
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
    out = subprocess.check_output(["gh", "api", "graphql", "-f", f"query={query}"], text=True)
    return json.loads(out)["data"]["user"]


def build_banner():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="164" viewBox="0 0 900 164" role="img" aria-label="Viral Parmar - Product Owner, Business Analyst and Systems Builder">
  <rect width="900" height="164" rx="4" fill="#181816"/>
  <rect x="1" y="1" width="898" height="162" rx="3" fill="none" stroke="#363631" stroke-width="1.5"/>
  <path d="M 12 28 V 12 H 28 M 872 12 H 888 V 28 M 12 136 V 152 H 28 M 872 152 H 888 V 136" fill="none" stroke="#2563eb" stroke-width="2"/>
  <rect x="34" y="34" width="6" height="96" fill="#2563eb"/>
  <rect x="54" y="36" width="52" height="52" rx="4" fill="#20201d" stroke="#52524a" stroke-width="1.2"/>
  <text x="80" y="69" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="22" font-weight="700" fill="#f3f2ee">VP</text>
  <rect x="94" y="36" width="12" height="12" fill="#dc2626"/>
  <text x="122" y="64" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="28" font-weight="700" letter-spacing="1.5" fill="#f3f2ee">VIRAL PARMAR</text>
  <text x="122" y="88" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13.5" fill="#93c5fd">Product Owner &amp; Business Analyst @ Fiscal Ox  &#8226;  AI MCP Workflows  &#8226;  QA &amp; Security</text>
  <g font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5" font-weight="600">
    <rect x="54" y="106" width="184" height="26" rx="3" fill="#1e2d4f" stroke="#2563eb"/>
    <text x="146" y="123" text-anchor="middle" fill="#93c5fd">PHARMA ERP &amp; ISO 17025</text>
    <rect x="248" y="106" width="152" height="26" rx="3" fill="#20201d" stroke="#363631"/>
    <text x="324" y="123" text-anchor="middle" fill="#f3f2ee">CHROME MV3 &amp; PWA</text>
    <rect x="410" y="106" width="146" height="26" rx="3" fill="#133123" stroke="#166534"/>
    <text x="483" y="123" text-anchor="middle" fill="#6ee7b7">LINUX &amp; HOMELAB</text>
    <rect x="566" y="106" width="152" height="26" rx="3" fill="#3b1818" stroke="#b91c1c"/>
    <text x="642" y="123" text-anchor="middle" fill="#fca5a5">RBAC &amp; AUDIT QA</text>
  </g>
</svg>"""
    (ASSETS / "banner.svg").write_text(svg, encoding="utf-8")


def build_stats_card(data):
    c = data["contributionsCollection"]
    repos = data["repositories"]["nodes"]
    total_repos = data["repositories"]["totalCount"]
    pub_repos = sum(1 for r in repos if not r["isPrivate"])
    total_stars = sum(r["stargazerCount"] for r in repos)
    cal_total = c["contributionCalendar"]["totalContributions"]
    commits = c["totalCommitContributions"] + c["restrictedContributionsCount"]
    prs = c["totalPullRequestContributions"]

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="440" height="195" viewBox="0 0 440 195" role="img" aria-label="GitHub Activity Metrics">
  <rect width="440" height="195" rx="4" fill="#181816"/>
  <rect x="1" y="1" width="438" height="193" rx="3" fill="none" stroke="#363631" stroke-width="1.2"/>
  <text x="20" y="30" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="14" font-weight="700" fill="#93c5fd">DEADY007 // SNAPSHOT</text>
  <line x1="20" y1="42" x2="420" y2="42" stroke="#363631" stroke-width="1"/>
  <g font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12.5">
    <text x="22" y="68" fill="#a6a49b">12-Month Contributions</text>
    <text x="418" y="68" text-anchor="end" font-weight="700" fill="#f3f2ee">{cal_total}</text>

    <text x="22" y="96" fill="#a6a49b">Total Commits (Public + Private)</text>
    <text x="418" y="96" text-anchor="end" font-weight="700" fill="#6ee7b7">{commits}</text>

    <text x="22" y="124" fill="#a6a49b">Owned Repositories ({pub_repos} Public)</text>
    <text x="418" y="124" text-anchor="end" font-weight="700" fill="#f3f2ee">{total_repos}</text>

    <text x="22" y="152" fill="#a6a49b">Pull Requests Merged / Opened</text>
    <text x="418" y="152" text-anchor="end" font-weight="700" fill="#f3f2ee">{prs}</text>

    <text x="22" y="178" fill="#a6a49b">Stars Earned</text>
    <text x="418" y="178" text-anchor="end" font-weight="700" fill="#fcd34d">{total_stars}</text>
  </g>
</svg>"""
    (ASSETS / "stats-card.svg").write_text(svg, encoding="utf-8")


def build_languages_card(data):
    langs = {}
    for r in data["repositories"]["nodes"]:
        for edge in r["languages"]["edges"]:
            n = edge["node"]["name"]
            col = edge["node"]["color"] or "#60a5fa"
            if n not in langs:
                langs[n] = {"size": 0, "color": col}
            langs[n]["size"] += edge["size"]

    top = sorted(langs.items(), key=lambda x: x[1]["size"], reverse=True)[:6]
    total = sum(v["size"] for _, v in top) or 1

    bar_x = 20
    bar_w = 400
    segments = []
    cur_x = float(bar_x)
    for idx, (name, info) in enumerate(top):
        seg_w = (info["size"] / total) * bar_w
        segments.append(
            f'<rect x="{cur_x:.1f}" y="52" width="{max(2.0, seg_w):.1f}" height="10" fill="{info["color"]}"/>'
        )
        cur_x += seg_w

    legend = []
    for idx, (name, info) in enumerate(top):
        col = idx % 2
        row = idx // 2
        lx = 22 + col * 205
        ly = 92 + row * 34
        pct = info["size"] * 100 / total
        legend.append(f'<circle cx="{lx}" cy="{ly - 4}" r="5" fill="{info["color"]}"/>')
        legend.append(
            f'<text x="{lx + 12}" y="{ly}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" fill="#f3f2ee">{name}</text>'
        )
        legend.append(
            f'<text x="{lx + 178}" y="{ly}" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5" fill="#a6a49b">{pct:.1f}%</text>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="440" height="195" viewBox="0 0 440 195" role="img" aria-label="Language Breakdown">
  <rect width="440" height="195" rx="4" fill="#181816"/>
  <rect x="1" y="1" width="438" height="193" rx="3" fill="none" stroke="#363631" stroke-width="1.2"/>
  <text x="20" y="30" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="14" font-weight="700" fill="#93c5fd">TOP LANGUAGES // ACROSS REPOS</text>
  <rect x="20" y="52" width="400" height="10" rx="2" fill="#20201d"/>
  {''.join(segments)}
  {''.join(legend)}
</svg>"""
    (ASSETS / "languages-card.svg").write_text(svg, encoding="utf-8")


def build_contrib_graph(data):
    weeks = data["contributionsCollection"]["contributionCalendar"]["weeks"][-26:]
    max_cnt = max(
        (d["contributionCount"] for w in weeks for d in w["contributionDays"]),
        default=1,
    ) or 1

    cells = []
    cell = 13
    gap = 3
    ox = 22
    oy = 54
    for wi, w in enumerate(weeks):
        for di, d in enumerate(w["contributionDays"]):
            cnt = d["contributionCount"]
            if cnt == 0:
                fill = "#242420"
            else:
                ratio = cnt / max_cnt
                if ratio >= 0.65:
                    fill = "#60a5fa"
                elif ratio >= 0.35:
                    fill = "#2563eb"
                else:
                    fill = "#1e3a8a"
            x = ox + wi * (cell + gap)
            y = oy + di * (cell + gap)
            cells.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{fill}"/>')

    recent_total = sum(d["contributionCount"] for w in weeks for d in w["contributionDays"])
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="460" height="195" viewBox="0 0 460 195" role="img" aria-label="26-Week Contribution Heatmap">
  <rect width="460" height="195" rx="4" fill="#181816"/>
  <rect x="1" y="1" width="458" height="193" rx="3" fill="none" stroke="#363631" stroke-width="1.2"/>
  <text x="22" y="30" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="14" font-weight="700" fill="#93c5fd">COMMIT PULSE // LAST 26 WEEKS ({recent_total})</text>
  <line x1="22" y1="40" x2="438" y2="40" stroke="#363631" stroke-width="1"/>
  {''.join(cells)}
  <g font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" fill="#a6a49b">
    <text x="22" y="182">Less</text>
    <rect x="56" y="173" width="10" height="10" rx="2" fill="#242420"/>
    <rect x="70" y="173" width="10" height="10" rx="2" fill="#1e3a8a"/>
    <rect x="84" y="173" width="10" height="10" rx="2" fill="#2563eb"/>
    <rect x="98" y="173" width="10" height="10" rx="2" fill="#60a5fa"/>
    <text x="114" y="182">More</text>
  </g>
</svg>"""
    (ASSETS / "contrib-graph.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    user_data = query_github()
    build_banner()
    build_stats_card(user_data)
    build_languages_card(user_data)
    build_contrib_graph(user_data)
    print("Generated SVG cards in", ASSETS)