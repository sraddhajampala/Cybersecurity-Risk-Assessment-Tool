"""Cybersecurity Risk Assessment Tool - Stage 1: risk scoring."""

from reporting import export_report

from visualization import show_visualizations

from recommendations import display_recommendations

from database import (
    initialize_database,
    save_assessment,
    get_assessments,
    get_assessment,
    update_assessment,
    delete_assessment
)

def get_rating(prompt):
    """Ask for an integer rating between 1 and 5."""
    while True:
        try:
            rating = int(input(prompt))
            if 1 <= rating <= 5:
                return rating
        except ValueError:
            pass
        print("Please enter a whole number from 1 to 5.")
        
        
def calculate_risk(likelihood, impact):
    """Calculate a risk score on a scale from 1 to 25."""
    return likelihood * impact


def classify_risk(score):
    """Assign a severity using the project's example risk thresholds."""
    if score >= 20:
        return "Critical"
    elif score >= 12:
        return "High"
    elif score >= 5:
        return "Moderate"
    return "Low"


def get_description(prompt):
    """Ask fo a non-empty description."""
    while True:
        description = input(prompt).strip()
        if description:
            return description
        print("Please enter a description.")


def add_assessment():
    print("\n=== Cybersecurity Risk Assessment Tool ===\n")
    
    asset = get_description("Enter the asset name: ")
    threat = get_description("Enter the cybersecurity threat: ")
    
    print("\nLikelihood: 1 = Very unlikely, 5 = Very Likely")
    likelihood = get_rating("Enter likelihood (1-5): ")
    
    print("\nImpact: 1 = Negligible, 5 = Severe")
    impact = get_rating("Enter impact (1-5): ")
    
    score = calculate_risk(likelihood, impact)
    severity = classify_risk(score)
    
    print("\n=== Risk Assessment Results ===")
    print(f"Asset: {asset}")
    print(f"Threat: {threat}")
    print(f"Likelihood: {likelihood}/5")
    print(f"Impact: {impact}/5")
    print(f"Risk score: {score}/25")
    print(f"Risk level: {severity}")
    
    display_recommendations(threat, severity)
    
    save_assessment(asset, threat, likelihood, impact, score, severity)
    print("Assessment saved successfully.")
    
    
def view_assessments():
    assessments = get_assessments()

    if not assessments:
        print("No assessments saved yet.")
        return

    for risk in assessments:
        print("\n------------------------------")
        print(f"ID: {risk['id']}")
        print(f"Asset: {risk['asset']}")
        print(f"Threat: {risk['threat']}")
        print(f"Risk Score: {risk['score']}/25")
        print(f"Severity: {risk['severity']}")

        display_recommendations(risk['threat'], risk['severity'])
        
        
def select_assessment():

    assessments = get_assessments()

    if not assessments:
        print("No assessments available.")
        return None

    print("\n=== Available Assessments ===")

    for risk in assessments:
        print(f"{risk['id']}. {risk['asset']} | "
              f"{risk['threat']} | {risk['severity']}")

    try:
        assessment_id = int(input("\nEnter assessment ID: "))

    except ValueError:
        print("Invalid ID. Please enter a number.")
        return None

    assessment = get_assessment(assessment_id)

    if assessment is None:
        print("Assessment not found.")
        return None

    return assessment


def edit_assessment():

    assessment = select_assessment()

    if assessment is None:
        return

    print("\n=== Edit Risk Assessment ===")

    print(f"Current asset: {assessment['asset']}")
    asset = get_description("Enter new asset name: ")

    print(f"Current threat: {assessment['threat']}")
    threat = get_description("Enter new threat: ")

    print(f"Current likelihood: {assessment['likelihood']}")
    likelihood = get_rating("Enter new likelihood (1-5): ")

    print(f"Current impact: {assessment['impact']}")
    impact = get_rating("Enter new impact (1-5): ")

    score = calculate_risk(likelihood, impact)
    severity = classify_risk(score)

    updated = update_assessment(
        assessment['id'],
        asset,
        threat,
        likelihood,
        impact,
        score,
        severity
    )

    if updated:
        print("\nAssessment updated successfully.")
        print(f"New risk score: {score}/25")
        print(f"New severity: {severity}")

        display_recommendations(threat, severity)

    else:
        print("Unable to update assessment.")


def edit_assessment():

    assessment = select_assessment()

    if assessment is None:
        return

    print("\n=== Edit Risk Assessment ===")

    print(f"Current asset: {assessment['asset']}")
    asset = get_description("Enter new asset name: ")

    print(f"Current threat: {assessment['threat']}")
    threat = get_description("Enter new threat: ")

    print(f"Current likelihood: {assessment['likelihood']}")
    likelihood = get_rating("Enter new likelihood (1-5): ")

    print(f"Current impact: {assessment['impact']}")
    impact = get_rating("Enter new impact (1-5): ")

    score = calculate_risk(likelihood, impact)
    severity = classify_risk(score)

    updated = update_assessment(
        assessment['id'],
        asset,
        threat,
        likelihood,
        impact,
        score,
        severity
    )

    if updated:
        print("\nAssessment updated successfully.")
        print(f"New risk score: {score}/25")
        print(f"New severity: {severity}")

        display_recommendations(threat, severity)

    else:
        print("Unable to update assessment.")            


def main():
    initialize_database()

    while True:

        print("\n=== Cybersecurity Risk Assessment Tool ===")
        print("1. Add risk assessment")
        print("2. View saved assessments")
        print("3. Edit risk assessment")
        print("4. Delete risk assessment")
        print("5. View risk analytics")
        print("6. Export CSV report")
        print("7. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            add_assessment()

        elif choice == "2":
            view_assessments()

        elif choice == "3":
            edit_assessment()

        elif choice == "4":
            remove_assessment()

        elif choice == "5":
            show_visualizations()

        elif choice == "6":
            export_report()

        elif choice == "7":
            print("Exiting program...")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
    


               
         

