"""Refresh the two independent public data sources. Run with Python 3.10+."""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
import json
import os
import re
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
REPOS = {"apache/nuttx": "Apache NuttX", "apache/nuttx-apps": "Apache NuttX Apps",
         "sympy/sympy": "SymPy"}
TITLES = {
    ("apache/nuttx", 24113): "Compacted the residual stdio buffer with `memmove()` and reset `fs_bufpos` after partial writes, preserving retry state across `fflush()` and `fclose()` failures.",
    ("apache/nuttx-apps", 4473): "Added a `fopencookie()` regression test with a constrained write callback that injects `EAGAIN` after partial progress and verifies byte-exact delivery on retry.",
    ("sympy/sympy", 31896): "Reworked sweep-line pruning and rotating-calipers comparisons to use exact squared distances, with symbolic tie handling and preservation of original point representations.",
    ("sympy/sympy", 32022): "Corrected `RegularPolygon.scale()` to transform the center around the reference point and preserve vertex traversal under negative uniform scaling through rotation adjustment.",
    ("sympy/sympy", 32015): "Removed tolerance-based zero classification from `Point.affine_rank()` and normalized retained floating-point coordinates to exact rationals before matrix rank evaluation.",
    ("sympy/sympy", 32068): "Extracted shared coordinate normalization and affine-rank helpers for `Point.is_concyclic()`, eliminating intermediate floating-point roundoff during coplanarity checks and matrix reduction.",
    ("sympy/sympy", 31914): "Introduced bounded algebraic-field selection in `heurisch` to solve coefficient systems over compact domains, retaining `EX` fallback when extension construction exceeds the degree limit.",
    ("sympy/sympy", 32082): "Scoped a NumPy dependency constraint to the TensorFlow CI job, preventing import-time `_tf_api_names` metadata failures during test collection while preserving other workflow environments.",
}
LEET = "https://leetcode.com/u/Anuragluck24/"


def request(url, payload=None):
    headers = {"User-Agent": "Anuragluck-profile"}
    if url.startswith("https://api.github.com/") and os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    data = None
    if payload:
        headers.update({"Content-Type": "application/json", "Referer": LEET})
        data = json.dumps(payload).encode()
    for delay in (2, 5, None):
        try:
            with urlopen(Request(url, data=data, headers=headers), timeout=20) as res:
                return json.load(res)
        except (OSError, ValueError):
            if delay is None:
                raise
            time.sleep(delay)


def pull_requests():
    query = "is:pr author:Anuragluck " + " ".join("repo:" + r for r in REPOS)
    posts = {}
    for page in range(1, 11):
        params = urlencode(dict(q=query, per_page=100, page=page, sort="created", order="asc"))
        result = request("https://api.github.com/search/issues?" + params)
        if result["incomplete_results"] or result["total_count"] > 1000:
            raise ValueError("Incomplete GitHub query")
        for item in result["items"]:
            repo = item["repository_url"].split("/repos/")[-1]
            number = int(item["number"])
            if repo not in REPOS or item["user"]["login"].lower() != "anuragluck":
                raise ValueError("Unexpected repository or author")
            posts[repo, number] = item
        if len(posts) == result["total_count"]:
            break
    if len(posts) != result["total_count"] or not TITLES.keys() <= posts.keys():
        raise ValueError("Missing known PRs")
    return posts


def render_prs(posts):
    groups = {"Merged": [], "In review": [], "Drafts": []}
    for (repo, n), item in posts.items():
        merged = item["pull_request"].get("merged_at")
        if merged:
            group = "Merged"
        elif item["state"] == "open":
            group = "Drafts" if item.get("draft") else "In review"
        else:
            continue
        title = TITLES.get((repo, n))
        if not title:
            title = re.sub(r"([^\w\s])", r"\\\1", " ".join(item["title"].split()))
        link = f"[{REPOS[repo]} #{n}](https://github.com/{repo}/pull/{n})"
        groups[group].append((merged or item["created_at"], f"| **{link}** | {title} |"))
    rows = []
    for label, items in groups.items():
        if not items:
            continue
        rows.extend([f"| {label} · {len(items):02} | Change |", "| :--- | :--- |"])
        rows.extend(line for date, line in sorted(items, reverse=True))
        rows.append("")
    return "\n".join(rows).strip()


def leetcode():
    query = '{ matchedUser(username: "Anuragluck24") { submitStatsGlobal { acSubmissionNum { difficulty count } } } }'
    data = request("https://leetcode.com/graphql/", {"query": query})
    counts = data["data"]["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]
    return {item["difficulty"]: item["count"] for item in counts}


def scorecard(counts):
    total, easy, medium, hard = values = [counts[k] for k in ("All", "Easy", "Medium", "Hard")]
    if not all(type(x) is int and x >= 0 for x in values) or not total or sum(values[1:]) != total:
        raise ValueError("Incomplete problem counts")
    title = f"LeetCode · {total} solved · {easy} easy · {medium} medium · {hard} hard"
    colors = ("#58d4bc", "#f3b46b", "#f08599")
    segments = ""
    for i in range(60):
        pos = (i + .5) * total / 60
        color = colors[0 if pos < easy else 1 if pos < easy + medium else 2]
        segments += f'<rect x="{331+i*10}" y="91" width="7" height="24" fill="{color}"/>\n'
    labels = "".join(f'<text x="{331+i*207}" y="65" font-size="22" fill="{colors[i]}">{word} {value}</text>\n'
                     for i, (word, value) in enumerate(zip(("EASY", "MEDIUM", "HARD"), values[1:])))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 184" width="960" height="184" role="img">
<title>{title}</title>
<style>
text {{font-family:"Segoe UI","Helvetica Neue",Arial,sans-serif;font-weight:600;letter-spacing:.6px}}
@media (prefers-reduced-motion:no-preference) {{
#runner {{animation:run 14s ease-in-out infinite alternate}}
@keyframes run {{to {{transform:translateX(581px)}}}}
}}
</style>
<defs>
  <linearGradient id="slate" x2="1" y2=".5"><stop stop-color="#090c11"/><stop offset=".68" stop-color="#121a25"/><stop offset="1" stop-color="#0b1017"/></linearGradient>
  <pattern id="weave" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M-1 1l2 -2M0 7l7 -7M6 8l2 -2" stroke="#e1eaff" stroke-opacity=".042"/></pattern>
</defs>
<rect width="960" height="184" fill="url(#slate)"/>
<rect width="960" height="184" fill="url(#weave)"/>
<path d="M53 25L33 45L46 58H60" stroke="#f3b46b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M46 45H63" stroke="#ecf0f5" stroke-width="4" stroke-linecap="round"/>
<text x="79" y="53" font-size="25" fill="#ecf0f5">LeetCode</text>
<text x="27" y="123" font-size="63" fill="#ecf0f5">{total}</text>
<text x="262" y="121" text-anchor="end" fill="#a0b4df" font-size="19">SOLVED</text>
<text x="31" y="159" font-size="18" fill="#9eb5cf">@Anuragluck24</text>
<path d="M293 26V158" stroke="#43505f"/>
{labels}{segments}<path d="M331 143H928" stroke="#47566a" stroke-width="1"/>
<g id="runner">
<path d="M339 136l7 7 -7 7 -7 -7Z" fill="#121a25" stroke="#f3b46b" stroke-width="2"/>
</g></svg>
""", title


def replace_block(doc, name, text):
    start = f"<!-- {name}:start -->"
    end = f"<!-- {name}:end -->"
    if doc.count(start) != 1 or doc.count(end) != 1 or doc.index(start) >= doc.index(end):
        raise ValueError(f"Check {name} markers")
    return doc.split(start)[0] + start + "\n\n" + text + "\n\n" + end + doc.split(end)[1]


def main():
    readme = ROOT / "README.md"
    original = doc = readme.read_text(encoding="utf-8")
    errors = []
    try:
        doc = replace_block(doc, "prs", render_prs(pull_requests()))
    except Exception as exc:
        errors.append(f"Keeping previous PRs ({exc})")
    try:
        svg, title = scorecard(leetcode())
        card = f'<a href="{LEET}"><img src="./assets/steel-leetcode.svg" width="100%" alt="{title}" /></a>'
        updated = replace_block(doc, "leetcode", card)
        (ROOT / "assets/steel-leetcode.svg").write_text(svg, encoding="utf-8", newline="\n")
        doc = updated
    except Exception as exc:
        errors.append(f"Keeping previous LeetCode card ({exc})")
    if doc != original:
        readme.write_text(doc, encoding="utf-8", newline="\n")
    for warning in errors:
        print(warning, file=sys.stderr)
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
