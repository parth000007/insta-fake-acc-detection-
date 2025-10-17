import re
from datetime import datetime, timedelta
from difflib import SequenceMatcher
import imagehash
from PIL import Image
import io
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import networkx as nx
from collections import Counter
import statistics
import math

# Download NLTK data if not present
try:
    nltk.data.find('vader_lexicon')
except LookupError:
    try:
        nltk.download('vader_lexicon', quiet=True)
    except Exception:
        # Fallback if download fails
        pass

def bio_username_similarity(bio, username):
    """
    Check similarity between bio and username.
    Returns a score from 0 to 1 (higher means more similar, potentially fake).
    """
    if not bio:
        return 0
    bio_lower = bio.lower()
    username_lower = username.lower()
    return SequenceMatcher(None, bio_lower, username_lower).ratio()

def follower_following_ratio(followers, following):
    """
    Check follower/following ratio.
    Low ratio (many following, few followers) might indicate fake.
    Returns ratio (followers / following if following > 0 else 0).
    """
    if following == 0:
        return 0
    return followers / following

def account_age_check(account_age_days):
    """
    Check account age in days.
    New accounts might be suspicious.
    Returns age in days.
    """
    return account_age_days or 0

def post_count_check(posts_count):
    """
    Check post count.
    Very low post count on old accounts might be suspicious.
    Returns post count.
    """
    return posts_count

def bio_length_check(bio):
    """
    Check bio length.
    Very short or very long bios might be indicators.
    Returns length.
    """
    return len(bio) if bio else 0

def has_external_url(external_url):
    """
    Check if profile has external URL.
    Fake profiles might not have one.
    Returns 1 if has, 0 if not.
    """
    return 1 if external_url else 0

def is_verified_check(is_verified):
    """
    Check if verified.
    Verified accounts are less likely fake.
    Returns 1 if verified, 0 if not.
    """
    return 1 if is_verified else 0

def is_private_check(is_private):
    """
    Check if private.
    Private accounts might be less suspicious.
    Returns 1 if private, 0 if not.
    """
    return 1 if is_private else 0

# Advanced Check Functions

def growth_velocity_analysis(posts_data, account_age_days):
    """
    Analyze follower growth velocity from post data.
    Returns anomaly score (0-1), higher means more suspicious.
    """
    if not posts_data or len(posts_data) < 5:
        return 0.5  # Neutral if insufficient data

    # Sort posts by date
    sorted_posts = sorted(posts_data, key=lambda x: x['date'])

    # Calculate posting intervals
    intervals = []
    for i in range(1, len(sorted_posts)):
        delta = (sorted_posts[i]['date'] - sorted_posts[i-1]['date']).total_seconds() / 3600  # hours
        if delta > 0:
            intervals.append(delta)

    if not intervals:
        return 0.5

    # Check for exact intervals (suspicious)
    exact_intervals = sum(1 for interval in intervals if interval % 1 == 0) / len(intervals)
    if exact_intervals > 0.8:
        return 0.9  # Highly suspicious

    # Check for very regular posting (linear pattern)
    variance = statistics.variance(intervals) if len(intervals) > 1 else 0
    if variance < 1:  # Very low variance indicates scheduled posting
        return 0.7

    return 0.1  # Normal variation

def image_hash_check(profile_pic_data):
    """
    Check if profile picture is duplicate or stock.
    Returns anomaly score (0-1), higher means more suspicious.
    """
    if not profile_pic_data:
        return 0.8  # No profile pic is suspicious

    try:
        img = Image.open(io.BytesIO(profile_pic_data))
        hash_value = imagehash.phash(img)

        # In a real implementation, you'd check against a database of known fake images
        # For now, we'll use a simple heuristic: very small images or exact matches
        if img.size[0] < 100 or img.size[1] < 100:
            return 0.9  # Suspiciously small image

        # Placeholder: assume unique for now
        return 0.1
    except Exception:
        return 0.8  # Error processing image

def nlp_comment_analysis(posts_data):
    """
    Analyze comments for bot-like patterns using NLP.
    Returns anomaly score (0-1), higher means more suspicious.
    """
    if not posts_data:
        return 0.5

    sia = SentimentIntensityAnalyzer()
    all_comments = []

    # Collect comments from posts (simplified, as we don't have actual comments)
    # In real implementation, you'd fetch comments
    for post in posts_data:
        caption = post.get('caption', '')
        if caption:
            # Simple tokenization
            tokens = re.findall(r'\b\w+\b', caption.lower())
            all_comments.extend(tokens)

    if not all_comments:
        return 0.5

    # Calculate diversity
    unique_tokens = len(set(all_comments))
    total_tokens = len(all_comments)
    diversity = unique_tokens / total_tokens if total_tokens > 0 else 0

    # Check for emoji-only patterns (simplified)
    emoji_pattern = re.compile(r'[^\w\s]')
    emoji_count = sum(1 for token in all_comments if emoji_pattern.match(token))

    emoji_ratio = emoji_count / total_tokens if total_tokens > 0 else 0

    # Low diversity or high emoji ratio is suspicious
    if diversity < 0.3 or emoji_ratio > 0.6:
        return 0.8

    return 0.1

def temporal_pattern_analysis(posts_data):
    """
    Analyze posting times for automation patterns.
    Returns anomaly score (0-1), higher means more suspicious.
    """
    if not posts_data or len(posts_data) < 5:
        return 0.5

    # Extract posting hours
    hours = [post['date'].hour for post in posts_data]

    # Check for unusual hours (2-5 AM)
    unusual_hours = sum(1 for h in hours if 2 <= h <= 5) / len(hours)
    if unusual_hours > 0.5:
        return 0.8

    # Check for exact intervals (scheduled posting)
    sorted_posts = sorted(posts_data, key=lambda x: x['date'])
    intervals = []
    for i in range(1, len(sorted_posts)):
        delta = (sorted_posts[i]['date'] - sorted_posts[i-1]['date']).total_seconds() / 3600
        intervals.append(delta)

    if intervals:
        # Low variance indicates scheduled posting
        variance = statistics.variance(intervals) if len(intervals) > 1 else 0
        if variance < 1:
            return 0.7

    return 0.1

def follower_quality_scoring(followers_sample):
    """
    Analyze quality of followers.
    Returns anomaly score (0-1), higher means more suspicious.
    """
    if not followers_sample:
        return 0.5

    bot_scores = []
    for follower in followers_sample:
        score = 0
        if follower.get('posts_count', 0) < 5:
            score += 30
        if follower.get('followers', 0) < 100:
            score += 25
        if follower.get('account_age_days', 0) < 90:
            score += 25
        if not follower.get('bio', '').strip():
            score += 20
        bot_scores.append(min(100, score))

    if bot_scores:
        avg_bot_score = sum(bot_scores) / len(bot_scores)
        if avg_bot_score > 70:
            return 0.9  # High percentage of bot followers

    return 0.1

def engagement_velocity_detection(posts_data):
    """
    Detect instantaneous engagement patterns.
    Returns anomaly score (0-1), higher means more suspicious.
    """
    if not posts_data:
        return 0.5

    # In real implementation, you'd need actual engagement timestamps
    # For now, use likes/comments ratio as proxy
    total_likes = sum(post.get('likes', 0) for post in posts_data)
    total_comments = sum(post.get('comments', 0) for post in posts_data)
    total_posts = len(posts_data)

    if total_posts == 0:
        return 0.5

    avg_likes = total_likes / total_posts
    avg_comments = total_comments / total_posts

    # Very high engagement immediately might be suspicious
    if avg_likes > 1000 and avg_comments < 10:
        return 0.7

    return 0.1

def network_graph_analysis(followers_sample, following_sample):
    """
    Analyze follower/following network for bot clusters.
    Returns anomaly score (0-1), higher means more suspicious.
    """
    if not followers_sample or not following_sample:
        return 0.5

    # Create simple network
    G = nx.Graph()

    # Add edges between account and followers/following
    account = "target_account"
    for f in followers_sample:
        G.add_edge(account, f['username'])
    for f in following_sample:
        G.add_edge(account, f['username'])

    # Calculate clustering coefficient
    if len(G.nodes) > 1:
        clustering = nx.average_clustering(G)
        if clustering > 0.8:  # High clustering might indicate bot network
            return 0.8

    return 0.1

def metadata_forensics(posts_data):
    """
    Extract and analyze EXIF data from posts.
    Returns anomaly score (0-1), higher means more suspicious.
    """
    if not posts_data:
        return 0.5

    # In real implementation, you'd download images and extract EXIF
    # For now, use location data as proxy
    locations = [post.get('location') for post in posts_data if post.get('location')]
    unique_locations = len(set(str(loc) for loc in locations))

    if unique_locations > 5:
        return 0.7  # Many different locations might be suspicious

    return 0.1

def hashtag_density_analysis(posts_data):
    """
    Analyze hashtag usage patterns.
    Returns anomaly score (0-1), higher means more suspicious.
    """
    if not posts_data:
        return 0.5

    hashtag_counts = []
    for post in posts_data:
        caption = post.get('caption', '')
        hashtags = re.findall(r'#\w+', caption)
        hashtag_counts.append(len(hashtags))

    if hashtag_counts:
        avg_hashtags = sum(hashtag_counts) / len(hashtag_counts)
        if avg_hashtags > 20:
            return 0.8  # Excessive hashtags

    return 0.1

def bio_change_frequency_estimation(account_age_days, bio):
    """
    Estimate bio change frequency (simplified).
    Returns anomaly score (0-1), higher means more suspicious.
    """
    # In real implementation, you'd need bio history
    # For now, use bio length as proxy for suspicious patterns
    bio_len = len(bio) if bio else 0
    if bio_len > 200:  # Very long bio might be spam
        return 0.6

    return 0.1

def story_activity_analysis(posts_data):
    """
    Analyze story activity vs posting frequency.
    Returns anomaly score (0-1), higher means more suspicious.
    """
    # Stories data not available in instaloader
    # Use posting frequency as proxy
    if not posts_data:
        return 0.8  # No posts, likely no stories

    # Assume regular posters have stories
    return 0.1
