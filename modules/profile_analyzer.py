
import re

from modules.input_helpers import (
    get_username,
    get_optional_number
)


def analyze_profile():

    print("\n" + "=" * 50)
    print("INSTAGRAM PROFILE ANALYSIS")
    print("=" * 50)

    username = get_username()

    display_name = input("Display name: ").strip()
    bio = input("Public bio: ").strip()
    website = input("Website: ").strip()

    followers = get_optional_number("Followers: ")
    following = get_optional_number("Following: ")

    keywords = {
        "Technology": ["technology", "developer", "programmer", "cyber"],
        "Education": ["student", "college", "university", "education"],
        "Business": ["business", "entrepreneur", "founder", "brand"],
        "Lifestyle": ["travel", "fitness", "fashion", "photography"]
    }

    bio_lower = bio.lower()

    interests = [
        category
        for category, words in keywords.items()
        if any(word in bio_lower for word in words)
    ]

    links = re.findall(
        r"https?://[^\s]+|www\.[^\s]+",
        bio
    )

    if website:
        links.append(website)

    ratio = None

    if followers is not None and following is not None:
        ratio = round(followers / max(following, 1), 2)

    completeness = round(
        sum(bool(value) for value in [display_name, bio, website])
        / 3 * 100
    )

    return {
        "type": "profile",
        "username": username,
        "display_name": display_name,
        "bio": bio,
        "website": website,
        "followers": followers,
        "following": following,
        "follower_following_ratio": ratio,
        "possible_interest_keywords": interests,
        "bio_links": sorted(set(links)),
        "profile_completeness_percent": completeness,
        "notes": [
            "Based on manually supplied public information.",
            "Keyword matches do not verify identity or interests."
        ]
    }
