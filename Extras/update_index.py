import os
import urllib.parse

ROOT = "."
IGNORE = {".git", ".vscode", "Extras", "__pycache__"}

def natural_key(name):
    parts = name.split(".", 1)
    return (int(parts[0]), parts[1]) if parts[0].isdigit() else (9999, name)

topics = sorted(
    [d for d in os.listdir(ROOT) if os.path.isdir(d) and d not in IGNORE],
    key=natural_key
)

total_problems = 0
c_count = java_count = py_count = 0
sections = []

for topic in topics:
    probs = sorted(
        [p for p in os.listdir(topic) if os.path.isdir(os.path.join(topic, p))],
        key=natural_key
    )
    if not probs:
        continue

    rows = [
        "| # | Problem | Question | C | Java | Python |",
        "| :---: | :--- | :---: | :---: | :---: | :---: |"
    ]

    for idx, prob in enumerate(probs, 1):
        total_problems += 1
        p_path = os.path.join(topic, prob)
        files = set(os.listdir(p_path))

        t_enc = urllib.parse.quote(topic)
        p_enc = urllib.parse.quote(prob)

        q_cell = f"[View]({t_enc}/{p_enc}/Question.md)" if "Question.md" in files else "—"
        c_cell = f"[✅]({t_enc}/{p_enc}/solution.c)" if "solution.c" in files else "—"
        j_cell = f"[✅]({t_enc}/{p_enc}/solution.java)" if "solution.java" in files else "—"
        py_cell = f"[✅]({t_enc}/{p_enc}/solution.py)" if "solution.py" in files else "—"

        if "solution.c" in files: c_count += 1
        if "solution.java" in files: java_count += 1
        if "solution.py" in files: py_count += 1

        clean_name = prob.split(". ", 1)[1] if ". " in prob else prob
        rows.append(f"| {idx} | **{clean_name}** | {q_cell} | {c_cell} | {j_cell} | {py_cell} |")

    sections.append(f"## {topic}\n\n" + "\n".join(rows))

header = f"""# Multi-Language DSA Repository (C, Java, Python)

Structured topic-by-topic Data Structures and Algorithms solutions with separate problem statements (Question.md) and implementations in **C**, **Java**, and **Python**.

### Progress Summary
* **Total Problems:** {total_problems}
* **Java Solutions:** {java_count} | **Python Solutions:** {py_count} | **C Solutions:** {c_count}

---

"""

with open("README.md", "w", encoding="utf-8") as f:
    f.write(header + "\n\n".join(sections) + "\n")

print(f"Updated README.md with {total_problems} problems!")
