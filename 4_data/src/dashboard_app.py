from pathlib import Path
import sys

import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from src.data_checks import load_project_health, project_health_summary  # noqa: E402


@st.cache_data
def get_data() -> pd.DataFrame:
    """Load the project-health dataset once and cache it for the session."""
    return load_project_health()


def filter_frame(
    frame: pd.DataFrame,
    selected_domain: str = "All",
    selected_owner: str = "All",
    stale_limit: int = 0,
) -> pd.DataFrame:
    """Apply the sidebar filters used by the Streamlit page."""
    filtered = frame.copy()
    if selected_domain != "All":
        filtered = filtered[filtered["domain"] == selected_domain]
    if selected_owner != "All":
        filtered = filtered[filtered["owner_type"] == selected_owner]
    return filtered[filtered["stale_days"] >= stale_limit]


def issue_summary(frame: pd.DataFrame) -> pd.DataFrame:
    """Return average issue counts by domain."""
    if frame.empty:
        return pd.DataFrame(columns=["domain", "issue_count"])
    return (
        frame.groupby("domain", as_index=False)["issue_count"]
        .mean()
        .sort_values("issue_count", ascending=False)
    )


def missing_packaging(frame: pd.DataFrame) -> pd.DataFrame:
    """Return rows missing a README or requirements file."""
    return frame[
        (frame["has_readme"] == 0) | (frame["has_requirements"] == 0)
    ]


def main() -> None:
    """Render the Streamlit app."""
    st.set_page_config(page_title="Project Health Dashboard", layout="wide")
    st.title("Project Health Dashboard")
    st.write(
        "A small Module 4 starter app for exploring delivery risk in "
        "synthetic data-science projects."
    )

    frame = get_data()

    domain_options = ["All"] + sorted(frame["domain"].unique().tolist())
    owner_options = ["All"] + sorted(frame["owner_type"].unique().tolist())

    selected_domain = st.sidebar.selectbox("Domain", domain_options)
    selected_owner = st.sidebar.selectbox("Owner type", owner_options)
    stale_limit = st.sidebar.slider("Minimum stale days", min_value=0, max_value=40, value=0)

    filtered = filter_frame(frame, selected_domain, selected_owner, stale_limit)
    summary = project_health_summary(filtered) if len(filtered) else {
        "projects_shown": 0.0,
        "high_risk_share": 0.0,
        "avg_stale_days": 0.0,
        "avg_issue_count": 0.0,
    }

    metric_1, metric_2, metric_3 = st.columns(3)
    metric_1.metric("Projects shown", int(summary["projects_shown"]))
    metric_2.metric("High-risk share", f"{summary['high_risk_share']:.1%}")
    metric_3.metric("Avg. stale days", f"{summary['avg_stale_days']:.1f}")

    st.subheader("Filtered project table")
    st.dataframe(filtered, use_container_width=True)

    st.subheader("Average issue count by domain")
    st.bar_chart(issue_summary(filtered).set_index("domain"))

    st.subheader("Projects missing packaging basics")
    st.dataframe(missing_packaging(filtered), use_container_width=True)

    st.caption("Run with: streamlit run src/dashboard_app.py")


if __name__ == "__main__":
    main()
