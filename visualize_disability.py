
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# 1. PROJECT SETTINGS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent

DATA_FILE = (
    PROJECT_DIR
    / "clean_data"
    / "oregon_county_disability_analysis.csv"
)

OUTPUT_DIR = PROJECT_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# --------------------------------------------------
# 2. LOAD AND VALIDATE DATA
# --------------------------------------------------

df = pd.read_csv(DATA_FILE)

age_groups = {
    "under_18": {
        "share": "under_18_disability_share_pct",
        "flag": "any_disability_under_18_rse_flag",
        "title": "Under 18",
    },
    "18_64": {
        "share": "18_64_disability_share_pct",
        "flag": "any_disability_18_64_rse_flag",
        "title": "Ages 18–64",
    },
    "65_plus": {
        "share": "65_plus_disability_share_pct",
        "flag": "any_disability_65_plus_rse_flag",
        "title": "Ages 65+",
    },
}

required_columns = ["county"]

for item in age_groups.values():
    required_columns.extend([item["share"], item["flag"]])

missing = [
    column for column in required_columns
    if column not in df.columns
]

if missing:
    raise ValueError(f"Missing columns: {missing}")

if df["county"].isna().any():
    raise ValueError("Missing county names.")

if df["county"].duplicated().any():
    raise ValueError("Duplicate county records.")

if len(df) != 36:
    raise ValueError("Expected 36 Oregon counties.")

# --------------------------------------------------
# 3. CREATE THREE COUNTY DISABILITY CHARTS
# --------------------------------------------------

for age_group, settings in age_groups.items():

    share_column = settings["share"]
    flag_column = settings["flag"]

    chart_data = df[
        ["county", share_column, flag_column]
    ].copy()

    chart_data[share_column] = pd.to_numeric(
        chart_data[share_column],
        errors="raise"
    )

    if chart_data[share_column].isna().any():
        raise ValueError(
            f"Missing disability shares for {age_group}."
        )

    chart_data = chart_data.sort_values(
        share_column,
        ascending=False
    )

    # Mark estimates with RSE warnings.
    chart_data["flagged"] = (
        chart_data[flag_column].notna()
    )

    fig, ax = plt.subplots(figsize=(22, 10))

    bars = ax.bar(
        chart_data["county"],
        chart_data[share_column],
        width=0.7
    )

    # Add percentage labels.
    ax.bar_label(
        bars,
        fmt="%.1f%%",
        padding=3,
        fontsize=8
    )

    # Add RSE warning markers above flagged bars.
    for bar, flagged, flag in zip(
        bars,
        chart_data["flagged"],
        chart_data[flag_column]
    ):
        if flagged:
            ax.annotate(
                f"RSE {flag}",
                xy=(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_height()
                ),
                xytext=(0, 13),
                textcoords="offset points",
                ha="center",
                fontsize=7,
                color="red",
                fontweight="bold"
            )

    ax.set_title(
        f"Oregon County Disability Share: {settings['title']}",
        fontsize=19,
        fontweight="bold",
        pad=20
    )

    ax.set_xlabel("Oregon County", fontsize=13)
    ax.set_ylabel("Population with a Disability (%)", fontsize=13)

    ax.tick_params(
        axis="x",
        labelrotation=70,
        labelsize=9
    )

    ax.tick_params(axis="y", labelsize=10)

    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)

    ax.set_ylim(
        0,
        chart_data[share_column].max() * 1.30
    )

    flagged_count = chart_data["flagged"].sum()

    fig.text(
        0.5,
        0.015,
        "Source: PSU PRC, 2024 ACS five-year estimates. "
        "36 Oregon counties. "
        "RSE warning labels identify flagged estimates. "
        "Population universe: civilian noninstitutionalized population.",
        ha="center",
        fontsize=8
    )

    fig.text(
        0.5,
        0.045,
        f"Estimates with RSE flags: {flagged_count}",
        ha="center",
        fontsize=9,
        fontweight="bold"
    )

    fig.subplots_adjust(
        bottom=0.25,
        top=0.88
    )

    output_file = (
        OUTPUT_DIR
        / f"county_disability_share_{age_group}.png"
    )

    fig.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(f"CREATED: {output_file.name}")
    print(f"Counties: {len(chart_data)}")
    print(f"RSE-flagged estimates: {flagged_count}")
    print()

print("ALL DISABILITY CHARTS CREATED SUCCESSFULLY")
