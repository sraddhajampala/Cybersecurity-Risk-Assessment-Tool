import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.colors import ListedColormap, BoundaryNorm
from database import get_assessments


SEVERITIES = ["Low", "Moderate", "High", "Critical"]
COLORS = ["#8FD19E", "#F6D55C", "#F4A261", "#E76F73"]


def load_risk_data():
    records = get_assessments()

    return pd.DataFrame([dict(record) for record in records])


def build_risk_charts(data):

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Chart 1: Risk severity distribution

    counts = data["severity"].value_counts().reindex(
        SEVERITIES, fill_value=0
    )

    bars = axes[0].bar(SEVERITIES, counts, color=COLORS)

    axes[0].bar_label(bars, padding=3)
    axes[0].set_ylim(0, max(1, counts.max() * 1.2))

    axes[0].set_title("Risk Severity Distribution")
    axes[0].set_xlabel("Severity")
    axes[0].set_ylabel("Number of Assessments")


    # Chart 2: Cybersecurity risk matrix

    impact_levels = [5, 4, 3, 2, 1]
    likelihood_levels = [1, 2, 3, 4, 5]

    matrix = pd.crosstab(
        data["impact"],
        data["likelihood"]
    ).reindex(
        index=impact_levels,
        columns=likelihood_levels,
        fill_value=0
    )

    scores = pd.DataFrame(
        [
            [impact * likelihood for likelihood in likelihood_levels]
            for impact in impact_levels
        ],
        index=impact_levels,
        columns=likelihood_levels
    )

    cmap = ListedColormap(COLORS)
    norm = BoundaryNorm([0, 5, 12, 20, 26], cmap.N)

    sns.heatmap(
        scores,
        annot=matrix.to_numpy(),
        fmt="d",
        cmap=cmap,
        norm=norm,
        cbar=False,
        linewidths=1,
        square=True,
        annot_kws={"color": "#202020"},
        ax=axes[1]
    )

    axes[1].set_title("Risk Matrix (Assessment Counts)")
    axes[1].set_xlabel("Likelihood")
    axes[1].set_ylabel("Impact")
    axes[1].tick_params(axis="y", labelrotation=0)

    fig.tight_layout()

    return fig


def show_visualizations():

    data = load_risk_data()

    if data.empty:
        print("No assessments available. Add a risk first.")
        return

    print("\n=== Risk Analytics Summary ===")

    print(f"Total assessments: {len(data)}")

    print(f"Average risk score: {data['score'].mean():.2f}/25")

    print(f"High or critical risks: {(data['score'] >= 12).sum()}")

    fig = build_risk_charts(data)

    plt.show()
    plt.close(fig)
    
    