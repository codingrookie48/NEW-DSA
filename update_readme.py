import re
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

REPO_ROOT = Path(__file__).resolve().parent
PLATFORMS = ["LeetCode", "GeeksforGeeks", "Codeforces", "CodeChef", "HackerRank"]


def parse_existing_dates() -> dict[str, str]:
    dates: dict[str, str] = {}
    row_pattern = re.compile(
        r"^\|\s*\d+\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|.*?\|\s*\[✅\]\(([^)]+)\)\s*\|"
    )
    for platform in PLATFORMS:
        readme_path = REPO_ROOT / platform / "README.md"
        if not readme_path.exists():
            continue
        for line in readme_path.read_text(encoding="utf-8").splitlines():
            match = row_pattern.match(line.strip())
            if match:
                date_str, encoded_link = match.groups()
                dates[f"{platform}/{encoded_link}"] = date_str
    return dates


def encode_github_path(rel_path: str) -> str:
    return "/".join(
        quote(part, safe="").replace("(", "%28").replace(")", "%29")
        for part in rel_path.split("/")
    )


def natural_key(text: str):
    return [int(tok) if tok.isdigit() else tok.lower() for tok in re.split(r"(\d+)", text)]


def build_all_readmes() -> None:
    existing_dates = parse_existing_dates()
    initial_migration_date = "2026-12-10"
    today = datetime.now().strftime("%Y-%m-%d")

    platform_counts: dict[str, int] = {}

    for platform in PLATFORMS:
        plat_dir = REPO_ROOT / platform
        plat_dir.mkdir(exist_ok=True)

        topic_dirs = sorted(
            [d for d in plat_dir.iterdir() if d.is_dir() and not d.name.startswith(".")],
            key=lambda d: natural_key(d.name),
        )

        plat_solutions = list(plat_dir.rglob("solution.py"))
        platform_counts[platform] = len(plat_solutions)

        lines = [
            f"# {platform} Solutions (Python)",
            "",
            f"Solved problems on **{platform}** (**{len(plat_solutions)} solved**). [← Back to Master Index](../README.md)",
            "",
        ]

        if not plat_solutions:
            lines.append("_No problems added yet._")
        else:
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
                        "| # | Date Solved | Problem | Question | Python |",
                        "|---|---|---|---|---|",
                    ]
                )

                for idx, prob_dir in enumerate(prob_dirs, start=1):
                    clean_name = re.sub(r"^\d+\.\s*", "", prob_dir.name)
                    q_link = encode_github_path(f"{topic_dir.name}/{prob_dir.name}/Question.md")
                    py_link = encode_github_path(f"{topic_dir.name}/{prob_dir.name}/solution.py")

                    lookup_key = f"{platform}/{py_link}"
                    default_date = (
                        initial_migration_date
                        if not (plat_dir / "README.md").exists()
                        else today
                    )
                    date_solved = existing_dates.get(lookup_key, default_date)

                    lines.append(
                        f"| {idx} | {date_solved} | **{clean_name}** | [View]({q_link}) | [✅]({py_link}) |"
                    )

                lines.append("")

        (plat_dir / "README.md").write_text("\n".join(lines), encoding="utf-8")

    total_solved = sum(platform_counts.values())
    master_lines = [
        "# NEW-DSA (Python)",
        "",
        f"Multi-platform Data Structures & Algorithms repository in Python (**{total_solved} total solved**).",
        "",
        "## Platforms",
        "",
        "| Platform | Problems Solved | Index |",
        "|---|---|---|",
    ]
    for platform in PLATFORMS:
        count = platform_counts[platform]
        master_lines.append(
            f"| **{platform}** | {count} | [Open {platform} Index](./{platform}/README.md) |"
        )
    master_lines.append("")

    (REPO_ROOT / "README.md").write_text("\n".join(master_lines), encoding="utf-8")
    print(f"Updated all platform indexes and master README.md ({total_solved} total solutions).")


if __name__ == "__main__":
    build_all_readmes()
