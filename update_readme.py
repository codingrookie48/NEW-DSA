import re
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

REPO_ROOT = Path(__file__).resolve().parent
README_PATH = REPO_ROOT / "README.md"


def parse_existing_dates(readme_path: Path) -> dict[str, str]:
    """Read existing Date Solved values keyed by relative solution.py link so dates never reset."""
    dates: dict[str, str] = {}
    if not readme_path.exists():
        return dates

    row_pattern = re.compile(
        r"^\|\s*\d+\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|.*?\|\s*\[✅\]\(([^)]+)\)\s*\|"
    )
    for line in readme_path.read_text(encoding="utf-8").splitlines():
        match = row_pattern.match(line.strip())
        if match:
            date_str, encoded_link = match.groups()
            dates[encoded_link] = date_str
    return dates


def encode_github_path(rel_path: str) -> str:
    """URL-encode each segment so spaces and parentheses render cleanly on GitHub."""
    return "/".join(
        quote(part, safe="").replace("(", "%28").replace(")", "%29")
        for part in rel_path.split("/")
    )


def natural_key(text: str):
    """Sort '10. Foo' after '2. Bar' instead of alphabetically before '2. Bar'."""
    return [int(tok) if tok.isdigit() else tok.lower() for tok in re.split(r"(\d+)", text)]


def detect_platform(problem_name: str) -> str:
    if re.search(r"\(LC-\d+\)", problem_name, re.IGNORECASE):
        return "LeetCode"
    if re.search(r"\(GFG\)", problem_name, re.IGNORECASE):
        return "GeeksforGeeks"
    if re.search(r"\(HR\)", problem_name, re.IGNORECASE):
        return "HackerRank"
    if re.search(r"\(CF-", problem_name, re.IGNORECASE):
        return "Codeforces"
    if re.search(r"\(CC-", problem_name, re.IGNORECASE):
        return "CodeChef"
    return "Other"


def build_readme() -> None:
    existing_dates = parse_existing_dates(README_PATH)
    today = datetime.now().strftime("%Y-%m-%d")

    topic_dirs = sorted(
        [d for d in REPO_ROOT.iterdir() if d.is_dir() and not d.name.startswith(".")],
        key=lambda d: natural_key(d.name),
    )

    total_solved = sum(1 for _ in REPO_ROOT.rglob("solution.py"))

    lines = [
        "# NEW-DSA (Python)",
        "",
        f"Python Data Structures & Algorithms solutions organized by topic (**{total_solved} solved**).",
        "",
    ]

    for topic_dir in topic_dirs:
        prob_dirs = sorted(
            [
                p
                for p in topic_dir.iterdir()
                if p.is_dir() and (p / "solution.py").exists()
            ],
            key=lambda p: natural_key(p.name),
        )
        if not prob_dirs:
            continue

        topic_title = re.sub(r"\band\b", "&", topic_dir.name.replace("_", " "))
        lines.extend(
            [
                f"## {topic_title}",
                "",
                "| # | Date Solved | Problem | Platform | Question | Python |",
                "|---|---|---|---|---|---|",
            ]
        )

        for idx, prob_dir in enumerate(prob_dirs, start=1):
            clean_name = re.sub(r"^\d+\.\s*", "", prob_dir.name)
            platform = detect_platform(clean_name)

            q_link = encode_github_path(f"{topic_dir.name}/{prob_dir.name}/Question.md")
            py_link = encode_github_path(f"{topic_dir.name}/{prob_dir.name}/solution.py")

            date_solved = existing_dates.get(py_link, today)
            lines.append(
                f"| {idx} | {date_solved} | **{clean_name}** | {platform} | [View]({q_link}) | [✅]({py_link}) |"
            )

        lines.append("")

    README_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Updated README.md ({total_solved} Python solutions indexed).")


if __name__ == "__main__":
    build_readme()
