from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {
    "project_id",
    "domain",
    "owner_type",
    "active_weeks",
    "notebooks",
    "scripts",
    "test_files",
    "dashboard_views",
    "stale_days",
    "issue_count",
    "has_readme",
    "has_requirements",
    "delivery_risk",
}


def project_data_path() -> Path:
    return (
        Path(__file__).resolve().parents[1]
        / "data"
        / "capstone_project_health.csv"
    )


def load_project_health(path: Path | None = None) -> pd.DataFrame:
    csv_path = path or project_data_path()
    frame = pd.read_csv(csv_path)
    validate_project_health(frame)
    return frame


def project_health_summary(frame: pd.DataFrame) -> dict[str, float]:
    """Return a small summary used by the dashboard and notebooks."""
    validate_project_health(frame)
    return {
        "projects_shown": float(len(frame)),
        "high_risk_share": float(frame["delivery_risk"].mean()) if len(frame) else 0.0,
        "avg_stale_days": float(frame["stale_days"].mean()) if len(frame) else 0.0,
        "avg_issue_count": float(frame["issue_count"].mean()) if len(frame) else 0.0,
    }


def validate_project_health(frame: pd.DataFrame) -> None:
    missing_columns = REQUIRED_COLUMNS - set(frame.columns)
    assert not missing_columns, f"Missing required columns: {missing_columns}"

    non_negative_columns = [
        "active_weeks",
        "notebooks",
        "scripts",
        "test_files",
        "dashboard_views",
        "stale_days",
        "issue_count",
    ]
    for column_name in non_negative_columns:
        assert (frame[column_name] >= 0).all(), (
            f"{column_name} must be non-negative"
        )

    binary_columns = ["has_readme", "has_requirements", "delivery_risk"]
    for column_name in binary_columns:
        observed = set(frame[column_name].dropna().unique())
        assert observed <= {0, 1}, (
            f"{column_name} must only contain 0 or 1"
        )
