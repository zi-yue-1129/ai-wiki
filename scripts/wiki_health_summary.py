"""Create a bounded issue summary; full reports are retained as Actions artifacts."""
import os
import re
from pathlib import Path

MAX_BODY_BYTES = 4096


def summarize(report: str, lychee: str, exit_code: str, run_url: str) -> str:
    lines = ["## Wiki health report", "", "Full page and link details are in the **wiki-health-reports** artifact:", f"[Actions run and artifacts]({run_url})", "", "## Page status"]
    overview = re.search(r"^\*\*(\d{1,12})\*\* English pages: [^\n]*? (\d{1,12}) complete[^\n]*? (\d{1,12}) draft[^\n]*? (\d{1,12}) stub", report, re.M)
    if overview:
        total, complete, draft, stub = overview.groups()
        lines.append(f"- English pages: {total} ({complete} complete, {draft} draft, {stub} stub)")
    unknown = re.search(r"^\*\*(\d{1,12})\*\* pages have no explicit review date", report, re.M)
    if unknown:
        lines.append(f"- Review date unknown: {unknown[1]}")
    sources = re.search(r"^(\d{1,12}) entries on (\d{1,12}) page\(s\)\.$", report, re.M)
    if sources:
        lines.append(f"- Source entries to fix: {sources[1]} on {sources[2]} pages")
    if not (overview or unknown or sources):
        lines.append("- Page counts unavailable; see report.md in the artifact.")
    lines.extend(["", "Completeness is writing progress, not factual verification.", "", "## External links"])
    if exit_code == "0":
        lines.append("- Lychee reported success.")
    elif re.fullmatch(r"[0-9]{1,3}", exit_code):
        lines.append(f"- Lychee exit code: {exit_code}; see lychee.md for details.")
    else:
        lines.append("- Lychee status unavailable; see lychee.md in the artifact.")
    for label in ("Total", "Successful", "Errors", "Timeouts", "Redirected", "Excluded", "Unknown", "Unsupported"):
        match = re.search(r"^\|[^|\n]*?\b" + label + r"\s*\|\s*(\d{1,12})\s*\|", lychee, re.M | re.I)
        if match:
            lines.append(f"- {label}: {match[1]}")
    body = "\n".join(lines) + "\n"
    if len(body.encode("utf-8")) > MAX_BODY_BYTES:
        raise ValueError("Health summary exceeded its fixed byte budget")
    return body


if __name__ == "__main__":
    run_url = f"{os.environ['GITHUB_SERVER_URL']}/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
    report = Path("report.md").read_text(encoding="utf-8")
    lychee_path = Path("lychee.md")
    lychee = lychee_path.read_text(encoding="utf-8") if lychee_path.exists() else ""
    Path("body.md").write_text(summarize(report, lychee, os.environ.get("LYCHEE_EXIT_CODE", ""), run_url), encoding="utf-8")
