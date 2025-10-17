import streamlit as st
from utils import fetch_profile_data
from detector import FakeProfileDetector
import time

st.set_page_config(
    page_title="Instagram Fake Profile Detector",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Advanced Instagram Fake Profile Detector")
st.markdown("---")

st.markdown("""
⚠️ **ETHICAL NOTE**: These techniques are for educational purposes and legitimate security research. Always respect privacy laws, terms of service, and obtain proper authorization before analyzing accounts.
""")

st.markdown("---")

# Input section
col1, col2 = st.columns([2, 1])

with col1:
    username = st.text_input("Enter Instagram username (without @):", placeholder="e.g., john_doe")

with col2:
    analyze_button = st.button("🔍 Analyze Profile", type="primary", use_container_width=True)

if analyze_button and username.strip():
    username = username.strip()

    # Create placeholders for dynamic content
    status_placeholder = st.empty()
    progress_bar = st.progress(0)
    results_placeholder = st.empty()

    try:
        # Step 1: Fetching data
        status_placeholder.info(f"🔄 Fetching data for @{username}...")
        progress_bar.progress(25)

        data = fetch_profile_data(username)
        if not data:
            status_placeholder.error("❌ Failed to fetch profile data. Please check the username and try again.")
            progress_bar.empty()
            st.stop()

        progress_bar.progress(50)
        status_placeholder.info("🔄 Running advanced forensic analysis...")

        # Step 2: Analysis
        detector = FakeProfileDetector(data)
        detector.run_checks()
        report = detector.get_report()

        progress_bar.progress(100)
        status_placeholder.success("✅ Analysis complete!")

        time.sleep(0.5)  # Brief pause for better UX

        # Clear placeholders
        status_placeholder.empty()
        progress_bar.empty()

        # Display results
        with results_placeholder.container():
            # Profile Overview
            st.header("📊 Profile Overview")
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric("Followers", f"{data['followers']:,}")
            with col2:
                st.metric("Following", f"{data['following']:,}")
            with col3:
                st.metric("Posts", f"{data['posts_count']:,}")
            with col4:
                st.metric("Account Age", f"{data.get('account_age_days', 'Unknown')} days")

            # Profile details
            st.subheader("Profile Details")
            details_col1, details_col2 = st.columns(2)

            with details_col1:
                st.write(f"**Username:** @{data['username']}")
                st.write(f"**Full Name:** {data['full_name']}")
                st.write(f"**Bio:** {data['bio'][:200]}{'...' if len(data['bio']) > 200 else ''}")

            with details_col2:
                st.write(f"**Private Account:** {'Yes' if data['is_private'] else 'No'}")
                st.write(f"**Verified:** {'Yes' if data['is_verified'] else 'No'}")
                st.write(f"**External URL:** {data.get('external_url', 'None')}")

            st.markdown("---")

            # Detection Scores
            st.header("🎯 Detection Scores")

            score_col1, score_col2, score_col3, score_col4 = st.columns(4)

            with score_col1:
                bot_score = report['bot_score']
                st.metric("Bot Probability", f"{bot_score}%",
                         delta="High Risk" if bot_score > 70 else "Low Risk" if bot_score < 30 else "Medium Risk")

            with score_col2:
                reliability = report['reliability_score']
                st.metric("Reliability Score", f"{reliability}%")

            with score_col3:
                suspicion = report['suspicion_level']
                st.metric("Suspicion Level", f"{suspicion}%")

            with score_col4:
                findings = report['total_findings']
                st.metric("Total Findings", findings)

            # Overall verdict
            if report['is_fake']:
                st.error("🚨 **HIGH PROBABILITY: Bot or Fake Account Detected**")
            else:
                st.success("✅ **Account appears legitimate**")

            st.markdown("---")

            # Critical Anomalies
            if report['anomalies']:
                st.header("🚨 Critical Anomalies Detected")
                for anomaly in report['anomalies']:
                    severity_color = "🔴" if anomaly['severity'] == 'high' else "🟡"
                    with st.expander(f"{severity_color} {anomaly['category']}: {anomaly['finding']}", expanded=True):
                        st.write(f"**Technical Details:** {anomaly['technical']}")

            # Technical Flags
            if report['technical_flags']:
                st.header("⚠️ Technical Flags")
                for flag in report['technical_flags']:
                    with st.expander(f"⚠️ {flag['category']}: {flag['finding']}", expanded=False):
                        st.write(f"**Technical Details:** {flag['technical']}")

            # Additional Indicators
            if report['reasons']:
                st.header("📋 Additional Indicators")
                for reason in report['reasons']:
                    st.write(f"• {reason}")

    except Exception as e:
        status_placeholder.error(f"❌ An error occurred: {str(e)}")
        progress_bar.empty()

elif analyze_button and not username.strip():
    st.warning("Please enter a valid username.")

# Footer
st.markdown("---")
st.markdown("*Built with Streamlit • Advanced Forensic Analysis*")
