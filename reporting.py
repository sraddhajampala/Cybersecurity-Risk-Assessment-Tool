import csv
from io import StringIO
from pathlib import Path
from datetime import datetime, timezone

from database import get_assessments
from recommendations import get_recommendations


REPORTS_DIR = Path(__file__).resolve().parent / "reports"


# Reduce the risk of spreadsheet formula injection
def csv_safe_text(value):

    text = str(value)

    if text.lstrip().startswith(("=", "+", "-", "@")) or text.startswith(
        ("\t", "\r", "\n")
    ):
        return "'" + text

    return text


# Convert assessments into CSV format
def build_csv(assessments):

    buffer = StringIO(newline="")
    writer = csv.writer(buffer)

    writer.writerow([
        "ID",
        "Asset",
        "Threat",
        "Likelihood",
        "Impact",
        "Risk Score",
        "Severity",
        "Created At (UTC)",
        "Mitigation Recommendations"
    ])

    for risk in assessments:

        recommendations = get_recommendations(
            risk["threat"],
            risk["severity"]
        )

        writer.writerow([
            risk["id"],
            csv_safe_text(risk["asset"]),
            csv_safe_text(risk["threat"]),
            risk["likelihood"],
            risk["impact"],
            risk["score"],
            risk["severity"],
            risk["created_at"],
            "; ".join(recommendations)
        ])

    return buffer.getvalue()


# Export the CSV report
def export_report():

    assessments = get_assessments()

    if not assessments:
        print("No assessments available to export.")
        return

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    path = REPORTS_DIR / f"risk_report_{timestamp}.csv"

    try:
        REPORTS_DIR.mkdir(exist_ok=True)

        with path.open("x", encoding="utf-8-sig", newline="") as file:
            file.write(build_csv(assessments))

    except OSError as error:
        print(f"Unable to export report: {error}")
        return

    print("\nReport exported successfully!")
    print(f"Assessments exported: {len(assessments)}")
    print(f"Saved to: {path}")

    return path