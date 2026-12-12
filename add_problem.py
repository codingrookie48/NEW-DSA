import html
import re
import sys
import urllib.request
from pathlib import Path
from update_readme import build_all_readmes, natural_key

REPO_ROOT = Path(__file__).resolve().parent

DEFAULT_TOPICS = {
    "1": "1. Basic_Maths_and_Bit_Manipulation",
    "2": "2. Arrays_and_Hashing",
    "3": "3. Two_Pointers_and_Sorting",
    "4": "4. Binary_Search",
    "5": "5. Matrices_2D_Arrays",
    "6": "6. Linked_Lists",
    "7": "7. Dynamic_Programming_and_Game_Theory",
    "8": "8. Stacks_and_Queues",
    "9": "9. Trees_and_Graphs",
}


def parse_url(url: str) -> tuple[str, str, str]:
    m = re.search(
        r"codeforces\.com/(?:contest|problemset/problem)/(\d+)/(?:problem/)?([A-Za-z0-9]+)",
        url,
    )
    if m:
        contest_id, idx = m.group(1), m.group(2).upper()
        title = fetch_cf_title(contest_id, idx) or f"Problem {contest_id}{idx}"
        return "Codeforces", f"CF-{contest_id}{idx}", title

    m = re.search(r"codechef\.com/(?:[A-Z0-9]+/)?problems/([A-Za-z0-9_]+)", url, re.IGNORECASE)
    if m:
        code = m.group(1).upper()
        return "CodeChef", f"CC-{code}", code

    m = re.search(r"hackerrank\.com/challenges/([a-z0-9-]+)", url, re.IGNORECASE)
    if m:
        slug = m.group(1)
        title = " ".join(w.capitalize() for w in slug.split("-"))
        return "HackerRank", "HR", title

    m = re.search(r"leetcode\.com/problems/([a-z0-9-]+)", url, re.IGNORECASE)
    if m:
        slug = m.group(1)
        title = " ".join(w.capitalize() for w in slug.split("-"))
        return "LeetCode", "LC", title

    m = re.search(r"geeksforgeeks\.org/problems/([a-z0-9-]+)", url, re.IGNORECASE)
    if m:
        slug = m.group(1)
        title = " ".join(w.capitalize() for w in slug.split("-"))
        return "GeeksforGeeks", "GFG", title

    raise ValueError(f"Unsupported URL format: {url}")


def fetch_cf_title(contest_id: str, idx: str) -> str | None:
    try:
        req = urllib.request.Request(
            f"https://codeforces.com/contest/{contest_id}/problem/{idx}",
            headers={"User-Agent": "Mozilla/5.0"},
        )
        with urllib.request.urlopen(req, timeout=6) as resp:
            page = resp.read().decode("utf-8", errors="ignore")
        m = re.search(r'<div class="title">\s*[A-Za-z0-9]+\.\s*(.*?)</div>', page)
        if m:
            return html.unescape(m.group(1)).strip()
    except Exception:
        return None
    return None


def resolve_topic_dir(platform_dir: Path, topic_query: str) -> Path:
    existing = sorted(
        [d for d in platform_dir.iterdir() if d.is_dir() and not d.name.startswith(".")],
        key=lambda d: natural_key(d.name),
    )
    for d in existing:
        if d.name.lower().startswith(topic_query.lower()) or topic_query.lower() in d.name.lower():
            return d

    for key, folder_name in DEFAULT_TOPICS.items():
        if topic_query == key or topic_query.lower() in folder_name.lower():
            new_topic = platform_dir / folder_name
            new_topic.mkdir(parents=True, exist_ok=True)
            return new_topic

    raise FileNotFoundError(
        f"Topic '{topic_query}' not recognized. Use 1-9 or a topic keyword."
    )


def next_problem_number(topic_dir: Path) -> int:
    nums = []
    for d in topic_dir.iterdir():
        if d.is_dir():
            m = re.match(r"^(\d+)\.", d.name)
            if m:
                nums.append(int(m.group(1)))
    return max(nums, default=0) + 1


def main() -> None:
    if len(sys.argv) < 3:
        print('Usage: python add_problem.py "<topic_number_or_name>" "<problem_url>" ["Optional Custom Title"]')
        sys.exit(1)

    topic_query = sys.argv[1]
    url = sys.argv[2].strip()
    custom_title = sys.argv[3].strip() if len(sys.argv) >= 4 else None

    platform, tag, parsed_title = parse_url(url)
    title = custom_title or parsed_title

    platform_dir = REPO_ROOT / platform
    platform_dir.mkdir(exist_ok=True)

    topic_dir = resolve_topic_dir(platform_dir, topic_query)
    num = next_problem_number(topic_dir)

    safe_title = re.sub(r'[<>:"/\\|?*]', "", title).strip()
    folder_name = f"{num}. {safe_title} ({tag})"
    prob_dir = topic_dir / folder_name
    prob_dir.mkdir(parents=True, exist_ok=True)

    question_md = prob_dir / "Question.md"
    if not question_md.exists():
        question_md.write_text(
            f"# {safe_title} ({tag})\n\n"
            f"- **Platform:** {platform}\n"
            f"- **Topic:** {topic_dir.name}\n"
            f"- **Problem Link:** [{url}]({url})\n\n"
            f"## Problem Statement\n\n"
            f"<!-- Paste problem statement or notes here -->\n",
            encoding="utf-8",
        )

    solution_py = prob_dir / "solution.py"
    if not solution_py.exists():
        solution_py.write_text(
            f"# {safe_title} ({tag}) - {platform}\n"
            f"# Link: {url}\n\n"
            f"import sys\n\n\n"
            f"def solve() -> None:\n"
            f"    pass\n\n\n"
            f"if __name__ == '__main__':\n"
            f"    solve()\n",
            encoding="utf-8",
        )

    build_all_readmes()
    print(f"Created: {platform}/{topic_dir.name}/{folder_name}")


if __name__ == "__main__":
    main()
