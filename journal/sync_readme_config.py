#!/usr/bin/env python3
"""Sync project configuration from README.md §0 YAML block into journal/project-config.tex."""

from pathlib import Path
import re
import sys


def latex_escape(text: str) -> str:
    replacements = {
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
    }
    for char, escaped in replacements.items():
        text = text.replace(char, escaped)
    return text


def extract_yaml_block(readme_text: str) -> str:
    match = re.search(r"```yaml\s*\n(.*?)\n```", readme_text, re.DOTALL)
    if not match:
        raise ValueError("Could not locate ```yaml ... ``` configuration block in README.md")
    return match.group(1)


def parse_scalar(yaml_text: str, key: str) -> str:
    pattern = rf'^{re.escape(key)}:\s*"(.*)"\s*$'
    match = re.search(pattern, yaml_text, re.MULTILINE)
    if not match:
        raise ValueError(f"Missing scalar key {key} in README.md YAML block")
    return match.group(1).strip()


def parse_list(yaml_text: str, key: str) -> list[str]:
    lines = yaml_text.splitlines()
    collecting = False
    items: list[str] = []
    for line in lines:
        if re.match(rf"^{re.escape(key)}:\s*$", line):
            collecting = True
            continue
        if collecting:
            item_match = re.match(r'^\s*-\s*"(.*)"\s*$', line)
            if item_match:
                items.append(item_match.group(1).strip())
            elif re.match(r"^[A-Z0-9_]+:", line):
                break
    return items


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    readme_path = root / "README.md"
    out_path = root / "journal" / "project-config.tex"

    yaml_text = extract_yaml_block(readme_path.read_text(encoding="utf-8"))
    topic = latex_escape(parse_scalar(yaml_text, "RESEARCH_TOPIC"))
    authors = latex_escape(parse_scalar(yaml_text, "AUTHORS"))
    theory_name = latex_escape(parse_scalar(yaml_text, "THEORY_NAME"))
    target_journals = [latex_escape(j) for j in parse_list(yaml_text, "TARGET_JOURNALS")]
    journals_str = " \\textbullet{} ".join(target_journals[:4])

    tex_content = (
        "% Auto-generated from README.md §0 by journal/sync_readme_config.py — DO NOT EDIT DIRECTLY\n"
        f"\\newcommand{{\\ManuscriptTitle}}{{{topic}}}\n"
        f"\\newcommand{{\\ManuscriptAuthors}}{{{authors}}}\n"
        f"\\newcommand{{\\TheoryName}}{{{theory_name}}}\n"
        f"\\newcommand{{\\TargetJournalsList}}{{{journals_str}}}\n"
    )
    out_path.write_text(tex_content, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
