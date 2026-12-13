from collections import Counter


def calculate_statistics(investigation):
    analyses = investigation.get("analyses", [])

    types = Counter()
    usernames = set()

    total_words = 0
    total_characters = 0
    total_hashtags = 0

    for item in analyses:
        if not isinstance(item, dict):
            continue

        analysis_type = item.get("type", "unknown")
        types[analysis_type] += 1

        username = item.get("username")
        if username:
            usernames.add(username)

        if analysis_type == "post":
            total_words += item.get("word_count", 0)
            total_characters += item.get("character_count", 0)
            total_hashtags += len(item.get("hashtags", []))

        elif analysis_type == "hashtag":
            total_hashtags += item.get("total_hashtags", 0)

    return {
        "total_analyses": len(analyses),
        "profile_count": types["profile"],
        "post_count": types["post"],
        "hashtag_count": types["hashtag"],
        "unique_usernames": len(usernames),
        "total_words": total_words,
        "total_characters": total_characters,
        "total_hashtags": total_hashtags
    }
