# Cybersecurity-Risk-Assessment-Tool
A Python-based decision-support application that helps users record, prioritize, and analyze cybersecurity risks associated with organizational assets. The project combines risk management, secure coding practices, database management, and data visualization.

Features
- Likelihood × impact risk scoring on a 1–25 scale.
- Four severity levels: Low, Moderate, High, and Critical.
- Persistent SQLite risk register with create, read, update, and delete operations.
- Rule-based mitigation recommendations using keyword matching and severity.
- Severity distribution chart and color-coded likelihood–impact risk matrix.
- Summary statistics, severity filtering, and CSV report export.
- Command-line interface and interactive Streamlit dashboard.
- Input validation, parameterized SQL queries, and basic CSV formula-injection mitigation.
Technology Stack
Python, SQLite, Pandas, Matplotlib, Seaborn, Streamlit, and regular expressions.
Getting Started
Use a supported Python 3 version (Python 3.11 or newer recommended). In a terminal, navigate to the project directory, create an isolated environment, and install dependencies:
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
On Windows PowerShell, activate with .venv\Scripts\Activate.ps1.
Run the dashboard
python3 -m streamlit run dashboard.py --server.address 127.0.0.1
Open http://localhost:8501 if the browser does not open automatically.
Run the command-line interface
python3 risk_assessment.py
The SQLite database is created automatically. Both interfaces use the same local database.
Risk Methodology
Risk score = Likelihood × Impact, with each factor rated from 1 to 5.
Score	Severity
1–4	Low
5–11	Moderate
12–19	High
20–25	Critical
Severity thresholds are illustrative project-specific rules and are not an official universal risk standard. Mitigation recommendations are generated from predefined keywords and severity levels.
The database test uses a temporary SQLite file so it does not modify existing assessments. The dashboard should also be tested manually by adding, editing, deleting, filtering, and exporting sample assessments.
Limitations
This is an educational portfolio project, not a production security assessment platform. Scores depend on user-supplied ratings; recommendations are rule-based and require professional review in real organizations. It does not scan networks or detect threats automatically. The local dashboard does not implement user authentication or role-based access control. Use fictional sample data in demonstrations and do not publish sensitive assessments.
Author
Sraddha Jampala
