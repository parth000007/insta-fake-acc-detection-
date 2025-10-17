from utils import fetch_profile_data
from detector import FakeProfileDetector

def main():
    username = input("Enter Instagram username: ").strip()
    if not username:
        print("Username cannot be empty.")
        return

    print(f"Fetching data for @{username}...")
    data = fetch_profile_data(username)
    if not data:
        print("Failed to fetch profile data.")
        return

    print("Running advanced forensic analysis...")
    detector = FakeProfileDetector(data)
    detector.run_checks()
    report = detector.get_report()

    print("\n" + "="*60)
    print("        ADVANCED INSTAGRAM FORENSICS LAB")
    print("="*60)
    print(f"Username: @{data['username']}")
    print(f"Full Name: {data['full_name']}")
    print(f"Followers: {data['followers']:,}")
    print(f"Following: {data['following']:,}")
    print(f"Posts: {data['posts_count']}")
    print(f"Bio: {data['bio'][:100]}{'...' if len(data['bio']) > 100 else ''}")
    print(f"Private: {data['is_private']}")
    print(f"Verified: {data['is_verified']}")
    print(f"Account Age: {data.get('account_age_days', 'Unknown')} days")

    print("\n" + "-"*40)
    print("DETECTION SCORES")
    print("-"*40)
    print(f"Bot Probability:     {report['bot_score']}%")
    print(f"Reliability Score:   {report['reliability_score']}%")
    print(f"Suspicion Level:     {report['suspicion_level']}%")
    print(f"Total Findings:      {report['total_findings']}")

    if report['is_fake']:
        print("\n🚨 HIGH PROBABILITY: Bot or Fake Account Detected")
    else:
        print("\n✅ Account appears legitimate")

    if report['anomalies']:
        print("\n" + "-"*40)
        print("CRITICAL ANOMALIES DETECTED")
        print("-"*40)
        for anomaly in report['anomalies']:
            severity_icon = "🔴" if anomaly['severity'] == 'high' else "🟡"
            print(f"{severity_icon} {anomaly['category']}: {anomaly['finding']}")
            print(f"   Technical: {anomaly['technical']}")
            print()

    if report['technical_flags']:
        print("\n" + "-"*40)
        print("TECHNICAL FLAGS")
        print("-"*40)
        for flag in report['technical_flags']:
            print(f"⚠️  {flag['category']}: {flag['finding']}")
            print(f"   Technical: {flag['technical']}")
            print()

    if report['reasons']:
        print("\n" + "-"*40)
        print("ADDITIONAL INDICATORS")
        print("-"*40)
        for reason in report['reasons']:
            print(f"  • {reason}")

    print("\n" + "="*60)
    print("⚠️  ETHICAL NOTE: These techniques are for educational")
    print("    purposes and legitimate security research. Always")
    print("    respect privacy laws, terms of service, and obtain")
    print("    proper authorization before analyzing accounts.")
    print("="*60)

if __name__ == "__main__":
    main()
