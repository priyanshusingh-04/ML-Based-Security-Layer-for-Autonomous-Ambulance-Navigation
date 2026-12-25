import pandas as pd
from pathlib import Path

# ============================================================
# MASTER DATASET CREATOR
# For the 5 synthetic CI/CD cybersecurity datasets
# ============================================================

# Folder containing the 5 CSV files
DATA_DIR = Path("ci_cd_datasets")

# Input files
CI_CD_FILE = DATA_DIR / "01_ci_cd_pipeline_dataset.csv"
DEPENDENCY_FILE = DATA_DIR / "02_dependency_supply_chain_dataset.csv"
GIT_FILE = DATA_DIR / "03_git_repository_activity_dataset.csv"
ARTIFACT_FILE = DATA_DIR / "04_build_artifact_integrity_dataset.csv"
RUNTIME_FILE = DATA_DIR / "05_runtime_navigation_dataset.csv"

# Output file
OUTPUT_FILE = DATA_DIR / "master_dataset.csv"


def load_data():
    """Load all five datasets."""
    print("Loading datasets...")

    ci = pd.read_csv(CI_CD_FILE)
    dep = pd.read_csv(DEPENDENCY_FILE)
    git = pd.read_csv(GIT_FILE)
    artifact = pd.read_csv(ARTIFACT_FILE)
    runtime = pd.read_csv(RUNTIME_FILE)

    print(f"CI/CD:       {ci.shape}")
    print(f"Dependency:  {dep.shape}")
    print(f"Git:         {git.shape}")
    print(f"Artifact:    {artifact.shape}")
    print(f"Runtime:     {runtime.shape}")

    return ci, dep, git, artifact, runtime


def add_event_id(df):
    """Add a common event ID based on row position.

    IMPORTANT:
    This is appropriate for the synthetic datasets created for
    this hackathon prototype because every file has 200 rows.

    In a real CI/CD system, records should be joined using actual
    commit/build/deployment IDs and timestamps.
    """
    df = df.copy()
    df.insert(0, "event_id",
              [f"EVT{i:04d}" for i in range(1, len(df) + 1)])
    return df


def create_master_dataset():
    ci, dep, git, artifact, runtime = load_data()

    # --------------------------------------------------------
    # Add common event ID
    # --------------------------------------------------------
    ci = add_event_id(ci)
    dep = add_event_id(dep)
    git = add_event_id(git)
    artifact = add_event_id(artifact)
    runtime = add_event_id(runtime)

    # --------------------------------------------------------
    # Select useful ML features
    # --------------------------------------------------------

    ci_cols = [
        "event_id",
        "files_changed",
        "lines_added",
        "lines_deleted",
        "new_dependencies",
        "vulnerable_dependencies",
        "dependency_version_changed",
        "pipeline_config_changed",
        "new_runner",
        "privileged_runner",
        "secret_access_count",
        "test_coverage",
        "artifact_size_change_pct",
        "artifact_hash_changed",
        "unknown_endpoint",
        "commit_signed",
        "new_author",
        "force_push",
        "deployment_target_changed"
    ]

    dep_cols = [
        "event_id",
        "known_vulnerabilities",
        "dependency_count",
        "maintainer_changes_90d",
        "is_new_to_project",
        "is_trusted_source"
    ]

    git_cols = [
        "event_id",
        "commits_last_24h",
        "review_count",
        "branch_protection_enabled",
        "pipeline_file_modified"
    ]

    artifact_cols = [
        "event_id",
        "digital_signature_valid",
        "unexpected_file_count",
        "artifact_entropy"
    ]

    runtime_cols = [
        "event_id",
        "route_deviation_m",
        "sensor_fault_count",
        "cpu_usage_pct",
        "memory_usage_pct",
        "unknown_connection",
        "new_process",
        "artifact_hash_valid",
        "privilege_escalation"
    ]

    ci = ci[ci_cols]
    dep = dep[dep_cols]
    git = git[git_cols]
    artifact = artifact[artifact_cols]
    runtime = runtime[runtime_cols]

    # --------------------------------------------------------
    # Merge all datasets using event_id
    # --------------------------------------------------------
    print("\nMerging datasets...")

    master = ci.merge(dep, on="event_id", how="inner")
    master = master.merge(git, on="event_id", how="inner")
    master = master.merge(artifact, on="event_id", how="inner")
    master = master.merge(runtime, on="event_id", how="inner")

    # --------------------------------------------------------
    # Create a unified security label
    #
    # The original 5 datasets have different label columns.
    # For this prototype, we calculate a unified label from
    # multiple security indicators.
    # --------------------------------------------------------

    # Security risk score used ONLY to generate the synthetic
    # training label. It is NOT an ML feature.
    risk = (
        master["files_changed"] / 15
        + master["lines_added"] / 800
        + master["new_dependencies"] * 1.5
        + master["vulnerable_dependencies"] * 4
        + master["known_vulnerabilities"] * 3
        + master["pipeline_config_changed"] * 5
        + master["pipeline_file_modified"] * 4
        + master["new_runner"] * 3
        + master["privileged_runner"] * 4
        + master["secret_access_count"] * 0.5
        + master["new_author"] * 2
        + master["force_push"] * 4
        + master["artifact_hash_changed"] * 3
        + (1 - master["digital_signature_valid"]) * 5
        + master["unexpected_file_count"] * 2
        + master["unknown_endpoint"] * 5
        + master["unknown_connection"] * 5
        + master["new_process"] * 2
        + master["privilege_escalation"] * 5
        + (1 - master["artifact_hash_valid"]) * 5
        + (1 - master["commit_signed"]) * 2
        + (1 - master["branch_protection_enabled"]) * 2
    )

    master["risk_generation_score"] = risk.round(2)

    master["label"] = pd.cut(
        risk,
        bins=[-float("inf"), 12, 20, float("inf")],
        labels=["NORMAL", "SUSPICIOUS", "COMPROMISED"]
    )

    # --------------------------------------------------------
    # DO NOT use risk_generation_score for ML training.
    # It exists only to generate the synthetic labels.
    # --------------------------------------------------------
    master.drop(columns=["risk_generation_score"], inplace=True)

    # --------------------------------------------------------
    # Data cleaning
    # --------------------------------------------------------

    # Remove duplicate events
    master.drop_duplicates(subset=["event_id"], inplace=True)

    # Check missing values
    missing = master.isnull().sum()

    if missing.sum() > 0:
        print("\nMissing values found:")
        print(missing[missing > 0])

        # Numeric columns → median
        numeric_cols = master.select_dtypes(
            include=["int64", "float64"]
        ).columns

        master[numeric_cols] = master[numeric_cols].fillna(
            master[numeric_cols].median()
        )

        # Label → most common label
        master["label"] = master["label"].fillna(
            master["label"].mode()[0]
        )

    # --------------------------------------------------------
    # Save master dataset
    # --------------------------------------------------------
    master.to_csv(OUTPUT_FILE, index=False)

    # --------------------------------------------------------
    # Print final information
    # --------------------------------------------------------
    print("\n========================================")
    print("MASTER DATASET CREATED")
    print("========================================")
    print(f"Rows:    {master.shape[0]}")
    print(f"Columns: {master.shape[1]}")
    print(f"File:    {OUTPUT_FILE}")

    print("\nClass distribution:")
    print(master["label"].value_counts())

    print("\nFirst 5 rows:")
    print(master.head())

    print("\nDataset information:")
    master.info()

    return master


if __name__ == "__main__":

    # Check that the input folder exists
    if not DATA_DIR.exists():
        print(f"ERROR: Folder '{DATA_DIR}' was not found.")
        print()
        print("Create this structure:")
        print("your_project/")
        print("│")
        print("├── create_master_dataset.py")
        print("└── ci_cd_datasets/")
        print("    ├── 01_ci_cd_pipeline_dataset.csv")
        print("    ├── 02_dependency_supply_chain_dataset.csv")
        print("    ├── 03_git_repository_activity_dataset.csv")
        print("    ├── 04_build_artifact_integrity_dataset.csv")
        print("    └── 05_runtime_navigation_dataset.csv")
        raise SystemExit(1)

    create_master_dataset()
