import instaloader
from datetime import datetime, timedelta
import requests
from PIL import Image
import io
import time

def fetch_profile_data(username):
    """
    Fetch Instagram profile data using instaloader.
    Returns a dict with profile information and advanced data.
    """
    loader = instaloader.Instaloader()
    try:
        profile = instaloader.Profile.from_username(loader.context, username)

        # Basic profile data
        data = {
            'username': profile.username,
            'full_name': profile.full_name,
            'bio': profile.biography,
            'followers': profile.followers,
            'following': profile.followees,
            'posts_count': profile.mediacount,
            'is_private': profile.is_private,
            'is_verified': profile.is_verified,
            'account_created': None,  # Instaloader doesn't provide account creation date directly
            'external_url': profile.external_url,
        }

        # Advanced data fetching
        print("Fetching advanced data...")

        # Get recent posts (limit to 20 for performance)
        posts_data = []
        try:
            posts = list(profile.get_posts())[:20]
            for post in posts:
                post_info = {
                    'date': post.date,
                    'likes': post.likes,
                    'comments': post.comments,
                    'caption': post.caption,
                    'url': post.url,
                    'typename': post.typename,
                    'location': post.location,
                }
                posts_data.append(post_info)
        except Exception as e:
            print(f"Warning: Could not fetch posts: {e}")
            posts_data = []

        data['posts'] = posts_data

        # Get follower sample (limit to 50 for performance)
        followers_data = []
        try:
            followers = list(profile.get_followers())[:50]
            for follower in followers:
                follower_info = {
                    'username': follower.username,
                    'full_name': follower.full_name,
                    'followers': follower.followers,
                    'following': follower.followees,
                    'posts_count': follower.mediacount,
                    'is_private': follower.is_private,
                    'is_verified': follower.is_verified,
                    'bio': follower.biography,
                }
                followers_data.append(follower_info)
        except Exception as e:
            print(f"Warning: Could not fetch followers: {e}")
            followers_data = []

        data['followers_sample'] = followers_data

        # Get following sample (limit to 50)
        following_data = []
        try:
            following = list(profile.get_followees())[:50]
            for followee in following:
                followee_info = {
                    'username': followee.username,
                    'full_name': followee.full_name,
                    'followers': followee.followers,
                    'following': followee.followees,
                    'posts_count': followee.mediacount,
                    'is_private': followee.is_private,
                    'is_verified': followee.is_verified,
                    'bio': followee.biography,
                }
                following_data.append(followee_info)
        except Exception as e:
            print(f"Warning: Could not fetch following: {e}")
            following_data = []

        data['following_sample'] = following_data

        # Estimate account age from first post
        if posts_data:
            first_post_date = min(p['date'] for p in posts_data)
            data['account_created'] = first_post_date
            data['account_age_days'] = (datetime.now() - first_post_date.replace(tzinfo=None)).days
        else:
            data['account_age_days'] = 0

        # Fetch profile picture for hashing
        try:
            profile_pic_url = profile.profile_pic_url
            response = requests.get(profile_pic_url, timeout=10)
            if response.status_code == 200:
                data['profile_pic_data'] = response.content
            else:
                data['profile_pic_data'] = None
        except Exception as e:
            print(f"Warning: Could not fetch profile picture: {e}")
            data['profile_pic_data'] = None

        return data
    except Exception as e:
        print(f"Error fetching data for {username}: {e}")
        return None
