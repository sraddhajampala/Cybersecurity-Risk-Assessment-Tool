import re


# Threat categories and mitigation strategies
THREAT_RULES = {
    "Phishing": {
        "keywords": ("phishing", "social engineering", "spoofing"),
        "controls": (
            "Conduct security awareness training.",
            "Use email filtering and multi-factor authentication (MFA).",
        ),
    },

    "Malware": {
        "keywords": ("malware", "ransomware", "virus"),
        "controls": (
            "Maintain endpoint protection and apply security patches.",
            "Maintain isolated backups and test recovery procedures.",
        ),
    },

    "Unauthorized Access": {
        "keywords": (
            "unauthorized access",
            "brute force",
            "credential theft",
            "weak password"
        ),
        "controls": (
            "Enforce multi-factor authentication (MFA).",
            "Apply least-privilege access and review account permissions.",
        ),
    },

    "Data Breach": {
        "keywords": ("data breach", "data leak", "data exposure"),
        "controls": (
            "Encrypt sensitive data in transit and at rest.",
            "Review data access permissions and monitor unusual activity.",
        ),
    },

    "Denial of Service": {
        "keywords": ("denial of service", "ddos", "dos attack"),
        "controls": (
            "Consider rate limiting and denial-of-service protection.",
            "Monitor service availability and prepare a recovery plan.",
        ),
    },

    "Unpatched Software": {
        "keywords": ("unpatched", "outdated software", "missing patch"),
        "controls": (
            "Maintain a software inventory and prioritize security updates.",
            "Verify patch installation and review exposed services.",
        ),
    },
}


# Recommended actions based on risk severity
PRIORITY_ACTIONS = {
    "Critical": "Escalate for immediate assessment and mitigation planning.",
    "High": "Prioritize mitigation and assign a risk owner.",
    "Moderate": "Schedule a mitigation plan and review progress.",
    "Low": "Document the risk and monitor for changes.",
}


# Generate mitigation recommendations
def get_recommendations(threat, severity):

    normalized_threat = threat.casefold()
    recommendations = []

    # Search for matching threat keywords
    for rule in THREAT_RULES.values():
        for keyword in rule["keywords"]:
            if re.search(
                r"\b" + re.escape(keyword) + r"\b",
                normalized_threat
            ):
                recommendations.extend(rule["controls"])
                break

    # Handle unrecognized threats
    if not recommendations:
        recommendations.append(
            "Review the threat with a security analyst and identify suitable controls."
        )

    # Remove duplicate recommendations
    recommendations = list(dict.fromkeys(recommendations))

    # Determine priority based on severity
    priority = PRIORITY_ACTIONS.get(
        severity,
        "Review the risk severity before assigning a priority."
    )

    # Place priority action at the beginning of the list
    recommendations.insert(0, priority)

    return recommendations


# Display mitigation recommendations
def display_recommendations(threat, severity):

    print("\n=== Recommended Mitigation Actions ===")

    for number, recommendation in enumerate(
        get_recommendations(threat, severity), start=1
    ):
        print(f"{number}. {recommendation}")