from src.data_checks import (
    load_project_health,
    project_health_summary,
    validate_project_health,
)


def test_loads_expected_columns():
    df = load_project_health()
    expected = {
        "project_id",
        "domain",
        "owner_type",
        "active_weeks",
        "delivery_risk",
    }
    assert expected.issubset(df.columns)


def test_validate_non_negative_and_binary():
    df = load_project_health()
    validate_project_health(df)


def test_project_health_summary_returns_metrics():
    df = load_project_health()
    summary = project_health_summary(df)
    assert summary["projects_shown"] == float(len(df))
    assert summary["high_risk_share"] >= 0.0
