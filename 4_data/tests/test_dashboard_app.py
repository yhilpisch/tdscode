from src.dashboard_app import filter_frame, get_data, issue_summary, missing_packaging


def test_get_data_returns_rows():
    df = get_data()
    assert len(df) > 0
    for column in ["domain", "owner_type", "delivery_risk"]:
        assert column in df.columns


def test_filter_frame_and_summaries():
    df = get_data()
    filtered = filter_frame(df, selected_domain="finance", selected_owner="team")
    assert (filtered["domain"] == "finance").all()
    assert (filtered["owner_type"] == "team").all()

    summary = issue_summary(filtered)
    assert list(summary.columns) == ["domain", "issue_count"]

    packaging = missing_packaging(filtered)
    assert set(packaging.columns).issuperset({"has_readme", "has_requirements"})
