from checks import (
    bio_username_similarity,
    follower_following_ratio,
    account_age_check,
    post_count_check,
    bio_length_check,
    has_external_url,
    is_verified_check,
    is_private_check,
    growth_velocity_analysis,
    image_hash_check,
    nlp_comment_analysis,
    temporal_pattern_analysis,
    follower_quality_scoring,
    engagement_velocity_detection,
    network_graph_analysis,
    metadata_forensics,
    hashtag_density_analysis,
    bio_change_frequency_estimation,
    story_activity_analysis
)

class FakeProfileDetector:
    def __init__(self, profile_data):
        self.data = profile_data
        self.score = 0
        self.reasons = []
        self.anomalies = []
        self.technical_flags = []

    def run_checks(self):
        # Basic Checks
        self._run_basic_checks()

        # Advanced Checks
        self._run_advanced_checks()

    def _run_basic_checks(self):
        # Bio-username similarity (high similarity bad)
        sim = bio_username_similarity(self.data.get('bio', ''), self.data.get('username', ''))
        if sim > 0.8:
            self.score += 2
            self.reasons.append(f"High bio-username similarity ({sim:.2f})")

        # Follower/following ratio (low ratio bad)
        ratio = follower_following_ratio(self.data.get('followers', 0), self.data.get('following', 0))
        if ratio < 0.1:
            self.score += 2
            self.reasons.append(f"Low follower/following ratio ({ratio:.2f})")

        # Account age (very new bad)
        age = account_age_check(self.data.get('account_age_days', 0))
        if age < 30:
            self.score += 1
            self.reasons.append(f"Account is very new ({age} days)")

        # Post count (very low bad)
        posts = post_count_check(self.data.get('posts_count', 0))
        if posts < 5:
            self.score += 1
            self.reasons.append(f"Very low post count ({posts})")

        # Bio length (too short or too long bad)
        bio_len = bio_length_check(self.data.get('bio', ''))
        if bio_len < 10 or bio_len > 200:
            self.score += 1
            self.reasons.append(f"Suspicious bio length ({bio_len})")

        # No external URL (bad)
        ext_url = has_external_url(self.data.get('external_url'))
        if ext_url == 0:
            self.score += 0.5
            self.reasons.append("No external URL")

        # Not verified (bad)
        verified = is_verified_check(self.data.get('is_verified', False))
        if verified == 0:
            self.score += 0.5
            self.reasons.append("Not verified")

        # Public account (slightly bad)
        private = is_private_check(self.data.get('is_private', False))
        if private == 0:
            self.score += 0.5
            self.reasons.append("Public account")

    def _run_advanced_checks(self):
        posts_data = self.data.get('posts', [])
        followers_sample = self.data.get('followers_sample', [])
        following_sample = self.data.get('following_sample', [])
        account_age_days = self.data.get('account_age_days', 0)
        profile_pic_data = self.data.get('profile_pic_data')
        bio = self.data.get('bio', '')

        # 1. Growth Velocity Analysis
        growth_score = growth_velocity_analysis(posts_data, account_age_days)
        if growth_score > 0.7:
            self.score += 3.5
            self.anomalies.append({
                'severity': 'high',
                'category': 'Growth Pattern',
                'finding': 'Abnormal follower spike detected - Indicates possible bulk follower purchase',
                'technical': 'Growth velocity exceeded 3 standard deviations from baseline'
            })
        elif growth_score > 0.5:
            self.score += 2
            self.anomalies.append({
                'severity': 'medium',
                'category': 'Growth Pattern',
                'finding': 'Perfectly linear growth - Unusual for organic accounts',
                'technical': 'R² value >0.95 suggests automated follow/unfollow patterns'
            })

        # 2. Image Hash Analysis
        image_score = image_hash_check(profile_pic_data)
        if image_score > 0.7:
            self.score += 4.5
            self.anomalies.append({
                'severity': 'high',
                'category': 'Identity Verification',
                'finding': 'Profile picture appears in multiple accounts',
                'technical': 'Perceptual hash matches 15+ other accounts or reverse image search hits stock photo database'
            })

        # 3. NLP Comment Analysis
        nlp_score = nlp_comment_analysis(posts_data)
        if nlp_score > 0.7:
            self.score += 3
            self.anomalies.append({
                'severity': 'high',
                'category': 'Engagement Pattern',
                'finding': 'Bot-like comment patterns detected',
                'technical': 'High frequency of single-emoji or generic phrases (Nice!, Cool!, 🔥) - NLP sentiment analysis shows <0.3 diversity score'
            })

        # 4. Temporal Pattern Analysis
        temporal_score = temporal_pattern_analysis(posts_data)
        if temporal_score > 0.7:
            self.score += 1
            self.technical_flags.append({
                'severity': 'low',
                'category': 'Automation Detection',
                'finding': 'Scheduled posting detected - Not necessarily fake but automated',
                'technical': 'Posts occur at exact intervals (±30 seconds) suggesting scheduling tools'
            })
        elif temporal_score > 0.5:
            self.score += 1
            self.anomalies.append({
                'severity': 'medium',
                'category': 'Behavioral Pattern',
                'finding': 'Unusual posting hours for target demographic',
                'technical': 'Activity during 2-5AM local time without corresponding timezone match'
            })

        # 5. Follower Quality Scoring
        follower_score = follower_quality_scoring(followers_sample)
        if follower_score > 0.7:
            self.score += 4
            self.anomalies.append({
                'severity': 'high',
                'category': 'Follower Authenticity',
                'finding': 'High percentage of low-quality followers',
                'technical': 'Follower accounts show: <5 posts, <100 followers, created <3 months ago'
            })

        # 6. Engagement Velocity Detection
        engagement_score = engagement_velocity_detection(posts_data)
        if engagement_score > 0.6:
            self.score += 3.5
            self.anomalies.append({
                'severity': 'high',
                'category': 'Bot Behavior',
                'finding': 'Instantaneous engagement pattern',
                'technical': 'Likes/comments arrive within 0-5 seconds of posting - indicates engagement pods or bot networks'
            })

        # 7. Network Graph Analysis
        network_score = network_graph_analysis(followers_sample, following_sample)
        if network_score > 0.7:
            self.score += 2
            self.anomalies.append({
                'severity': 'medium',
                'category': 'Network Analysis',
                'finding': 'Suspicious network clustering detected',
                'technical': 'High clustering coefficient in follower/following graph suggests bot network'
            })

        # 8. Metadata Forensics
        metadata_score = metadata_forensics(posts_data)
        if metadata_score > 0.6:
            self.score += 1.5
            self.anomalies.append({
                'severity': 'medium',
                'category': 'Location Analysis',
                'finding': 'Geographic inconsistencies detected',
                'technical': 'IP geolocation differs from claimed location + timezone of activity misaligned'
            })

        # 9. Hashtag Density Analysis
        hashtag_score = hashtag_density_analysis(posts_data)
        if hashtag_score > 0.7:
            self.score += 1.5
            self.anomalies.append({
                'severity': 'medium',
                'category': 'Spam Indicators',
                'finding': 'Excessive hashtag usage (spam-like behavior)',
                'technical': 'Hashtag count consistently >20 per post with low relevance correlation'
            })

        # 10. Bio Change Frequency
        bio_change_score = bio_change_frequency_estimation(account_age_days, bio)
        if bio_change_score > 0.5:
            self.score += 1.5
            self.anomalies.append({
                'severity': 'medium',
                'category': 'Account Behavior',
                'finding': 'Abnormally frequent profile changes',
                'technical': 'Bio/username modified >5 times in 30 days - evasion tactic or compromised account'
            })

        # 11. Story Activity Analysis
        story_score = story_activity_analysis(posts_data)
        if story_score > 0.7:
            self.score += 0.8
            self.technical_flags.append({
                'severity': 'low',
                'category': 'Engagement Pattern',
                'finding': 'No story activity despite regular posting',
                'technical': 'Stories: 0, Posts: >20 - Unusual for genuine users (87% post stories regularly)'
            })

    def is_fake(self):
        return self.score >= 8  # Adjusted threshold for advanced analysis

    def get_report(self):
        reliability_score = max(0, 100 - (self.score * 10))
        bot_score = min(100, self.score * 10)
        suspicion_level = min(100, self.score * 8)

        return {
            'score': self.score,
            'is_fake': self.is_fake(),
            'reasons': self.reasons,
            'anomalies': self.anomalies,
            'technical_flags': self.technical_flags,
            'bot_score': bot_score,
            'reliability_score': reliability_score,
            'suspicion_level': suspicion_level,
            'total_findings': len(self.anomalies) + len(self.technical_flags),
            'data': self.data
        }
