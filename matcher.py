"""Resume Skill Matcher.

Compares the skills mentioned in a resume with the skills requested in a
job description. The matcher is intentionally dependency-free so it can run
anywhere Python 3.10+ is available.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

# Canonical skill -> aliases commonly found in resumes and job descriptions.
SKILL_ALIASES: dict[str, tuple[str, ...]] = {
    "Python": ("python",),
    "Java": ("java",),
    "SQL": ("sql",),
    "MySQL": ("mysql",),
    "MongoDB": ("mongodb", "mongo db"),
    "JavaScript": ("javascript", "js"),
    "HTML": ("html", "html5"),
    "CSS": ("css", "css3"),
    "Flask": ("flask",),
    "REST APIs": ("rest api", "rest apis", "restful api", "restful apis"),
    "Machine Learning": ("machine learning", "ml"),
    "Deep Learning": ("deep learning",),
    "NLP": ("nlp", "natural language processing"),
    "Generative AI": ("generative ai", "genai", "gen ai"),
    "Large Language Models": ("large language model", "large language models", "llm", "llms"),
    "scikit-learn": ("scikit-learn", "sklearn"),
    "TensorFlow": ("tensorflow",),
    "Pandas": ("pandas",),
    "NumPy": ("numpy",),
    "Git": ("git",),
    "GitHub": ("github",),
    "Data Structures": ("data structures", "dsa"),
    "Android Studio": ("android studio",),
    "Unity": ("unity",),
    "C#": ("c#", "c sharp"),
    "C": ("c programming",),
    "Docker": ("docker",),
    "AWS": ("aws", "amazon web services"),
    "React": ("react", "react.js", "reactjs"),
    "Node.js": ("node.js", "nodejs", "node"),
}


@dataclass(frozen=True)
class MatchResult:
    score_percent: float
    matched_skills: list[str]
    missing_skills: list[str]
    additional_skills: list[str]
    resume_skills: list[str]
    job_skills: list[str]


def _contains_alias(text: str, alias: str) -> bool:
    """Return True when *alias* appears as a standalone term in *text*."""
    pattern = r"(?<![a-z0-9+#.])" + re.escape(alias) + r"(?![a-z0-9+#])"
    return re.search(pattern, text) is not None


def extract_skills(text: str) -> set[str]:
    """Extract canonical skills from free text."""
    normalised = " ".join(text.lower().split())
    return {
        skill
        for skill, aliases in SKILL_ALIASES.items()
        if any(_contains_alias(normalised, alias) for alias in aliases)
    }


def compare(resume_text: str, job_text: str) -> MatchResult:
    """Compare a resume with a job description."""
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)
    matched = resume_skills & job_skills
    missing = job_skills - resume_skills
    additional = resume_skills - job_skills
    score = round((len(matched) / len(job_skills) * 100) if job_skills else 0.0, 1)
    return MatchResult(
        score_percent=score,
        matched_skills=sorted(matched),
        missing_skills=sorted(missing),
        additional_skills=sorted(additional),
        resume_skills=sorted(resume_skills),
        job_skills=sorted(job_skills),
    )


def format_report(result: MatchResult) -> str:
    def joined(items: list[str]) -> str:
        return ", ".join(items) if items else "None detected"

    return "\n".join(
        [
            f"Match score: {result.score_percent:.1f}%",
            f"Matched skills: {joined(result.matched_skills)}",
            f"Missing skills: {joined(result.missing_skills)}",
            f"Additional resume skills: {joined(result.additional_skills)}",
        ]
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compare resume skills with a job description.")
    parser.add_argument("resume", type=Path, help="Path to a plain-text resume")
    parser.add_argument("job", type=Path, help="Path to a plain-text job description")
    parser.add_argument("--json", action="store_true", help="Print the result as JSON")
    args = parser.parse_args(argv)

    try:
        result = compare(
            args.resume.read_text(encoding="utf-8"),
            args.job.read_text(encoding="utf-8"),
        )
    except OSError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(asdict(result), indent=2) if args.json else format_report(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
