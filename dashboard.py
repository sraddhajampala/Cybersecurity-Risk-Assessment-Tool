import streamlit as st
import matplotlib.pyplot as plt

from database import (
    initialize_database,
    get_assessments,
    save_assessment,
    update_assessment,
    delete_assessment
)

from risk_assessment import calculate_risk, classify_risk
from recommendations import get_recommendations
from visualization import load_risk_data, build_risk_charts
from reporting import build_csv


# Configure the webpage
st.set_page_config(
    page_title="Cybersecurity Risk Assessment",
    page_icon="🛡️",
    layout="wide"
)

initialize_database()


# Overview page
def show_overview():

    st.header("Risk Overview")

    data = load_risk_data()

    if data.empty:
        st.info("Add an assessment to view risk analytics.")
        return

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Assessments", len(data))

    col2.metric(
        "Average Risk Score",
        f"{data['score'].mean():.1f}/25"
    )

    col3.metric(
        "High or Critical Risks",
        int((data["score"] >= 12).sum())
    )

    # Display charts
    fig = build_risk_charts(data)

    st.pyplot(fig)
    plt.close(fig)

    # Filter assessments
    severity = st.selectbox(
        "Filter by severity",
        ["All", "Low", "Moderate", "High", "Critical"]
    )

    if severity == "All":
        filtered = data
    else:
        filtered = data[data["severity"] == severity]

    st.dataframe(
        filtered[[
            "id", "asset", "threat", "likelihood",
            "impact", "score", "severity"
        ]],
        hide_index=True
    )

    # Download filtered CSV report
    st.download_button(
        "Download filtered CSV report",
        data=build_csv(
            filtered.to_dict("records")
        ).encode("utf-8-sig"),
        file_name="risk_report.csv",
        mime="text/csv",
        disabled=filtered.empty
    )


# Add assessment page
def show_add_assessment():

    st.header("Add Risk Assessment")

    with st.form("add_risk"):

        asset = st.text_input("Asset name")
        threat = st.text_area("Threat description")

        likelihood = st.slider("Likelihood", 1, 5, 3)
        impact = st.slider("Impact", 1, 5, 3)

        submitted = st.form_submit_button("Save assessment")

    if submitted:

        if not asset.strip() or not threat.strip():
            st.error("Please enter an asset name and threat description.")
            return

        score = calculate_risk(likelihood, impact)
        severity = classify_risk(score)

        save_assessment(
            asset.strip(),
            threat.strip(),
            likelihood,
            impact,
            score,
            severity
        )

        st.success(
            f"Assessment saved! Risk score: {score}/25 ({severity})"
        )

        st.subheader("Recommended Mitigation Actions")

        for recommendation in get_recommendations(threat, severity):
            st.markdown(f"- {recommendation}")


# Manage assessments page
def show_manage_assessments():

    st.header("Manage Assessments")

    records = get_assessments()

    if not records:
        st.info("No saved assessments.")
        return

    choices = {
        risk["id"]: risk for risk in records
    }

    selected_id = st.selectbox(
        "Select an assessment",
        options=list(choices),
        format_func=lambda risk_id: (
            f"{risk_id}: {choices[risk_id]['asset']} "
            f"({choices[risk_id]['severity']})"
        )
    )

    risk = choices[selected_id]

    st.metric(
        "Current Risk Score",
        f"{risk['score']}/25"
    )

    # Edit assessment
    with st.form(f"edit_{selected_id}"):

        asset = st.text_input(
            "Asset name",
            value=risk["asset"]
        )

        threat = st.text_area(
            "Threat description",
            value=risk["threat"]
        )

        likelihood = st.slider(
            "Likelihood", 1, 5,
            int(risk["likelihood"])
        )

        impact = st.slider(
            "Impact", 1, 5,
            int(risk["impact"])
        )

        save_changes = st.form_submit_button("Update assessment")

    if save_changes:

        if not asset.strip() or not threat.strip():
            st.error("Both descriptions are required.")

        else:

            score = calculate_risk(likelihood, impact)
            severity = classify_risk(score)

            if update_assessment(
                selected_id,
                asset.strip(),
                threat.strip(),
                likelihood,
                impact,
                score,
                severity
            ):
                st.session_state["notice"] = "Assessment updated successfully."
                st.rerun()

            else:
                st.error("Assessment could not be updated.")

    # Display recommendations
    st.subheader("Mitigation Recommendations")

    for recommendation in get_recommendations(
        risk["threat"], risk["severity"]
    ):
        st.markdown(f"- {recommendation}")

    st.divider()

    # Delete assessment
    with st.form(
        f"delete_{selected_id}",
        clear_on_submit=True
    ):

        confirmed = st.checkbox(
            "I confirm that I want to delete this assessment."
        )

        remove = st.form_submit_button("Delete assessment")

    if remove:

        if not confirmed:
            st.warning("Please confirm the deletion first.")

        elif delete_assessment(selected_id):
            st.session_state["notice"] = "Assessment deleted successfully."
            st.rerun()

        else:
            st.error("Assessment could not be deleted.")


# Dashboard title and navigation
st.title("Cybersecurity Risk Assessment")

if "notice" in st.session_state:
    st.success(st.session_state.pop("notice"))

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Add Assessment",
        "Manage Assessments"
    ]
)

if page == "Overview":
    show_overview()

elif page == "Add Assessment":
    show_add_assessment()

else:
    show_manage_assessments()