import streamlit as st
from auth import init_session_state, require_login, logout_user
from all_pages.dashboard import show_dashboard
from all_pages.screening import screening_page
from all_pages.job_postings import job_postings_page
from all_pages.history import history_page
from all_pages.settings import settings_page


def main():
    st.set_page_config(page_title="Resume Screening App", layout="wide")
    init_session_state()

    # If not logged in → only show login page, no sidebar navigation
    if not require_login():
        return

    # Top-right logout button
    with st.sidebar:
        st.markdown("### Navigation")
        page = st.radio(
            "Go to",
            ["Dashboard", "Screening", "Job Postings", "History", "Settings"]
        )
        st.markdown("---")
        if st.button("Logout"):
            logout_user()

    # Route pages
    if page == "Dashboard":
        show_dashboard()
    elif page == "Screening":
        screening_page()
    elif page == "Job Postings":
        job_postings_page()
    elif page == "History":
        history_page()
        # we’ll fix this file later if needed
    elif page == "Settings":
        settings_page()


if __name__ == "__main__":
    main()
