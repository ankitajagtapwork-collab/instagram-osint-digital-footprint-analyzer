from collections import Counter


def generate_analytics(investigation):
    analyses = investigation.get("analyses", [])

    types = Counter()
    usernames = set()
    hashtags = Counter()
    public_links = set()
    total_words = 0
    total_characters = 0

    for item in analyses:
        if not isinstance(item, dict):
            continue

        analysis_type = item.get("type", "unknown")
        types[analysis_type] += 1

        if item.get("username"):
            usernames.add(item["username"])

        if analysis_type == "post":
            total_words += item.get("word_count", 0)
            total_characters += item.get("character_count", 0)

            hashtags.update(
                tag.lower().lstrip("#")
                for tag in item.get("hashtags", [])
            )

            public_links.update(item.get("urls", []))

        elif analysis_type == "hashtag":
            for entry in item.get("hashtag_frequency", []):
                tag = entry.get("hashtag", "").lower().lstrip("#")
                count = entry.get("count", 0)

                if tag:
                    hashtags[tag] += count

    return {
        "total_analyses": len(analyses),
        "profile_analyses": types["profile"],
        "post_analyses": types["post"],
        "hashtag_analyses": types["hashtag"],
        "unique_usernames": sorted(usernames),
        "total_words": total_words,
        "total_characters": total_characters,
        "total_hashtags": sum(hashtags.values()),
        "unique_hashtags": len(hashtags),
        "most_common_hashtags": [
            {"hashtag": "#" + tag, "count": count}
            for tag, count in hashtags.most_common(10)
        ],
        "public_links_found": sorted(public_links)
    }
