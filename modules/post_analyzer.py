
import re
from collections import Counter

from modules.input_helpers import (
    get_username,
    get_required_text
)


def analyze_post():

    print("\n" + "=" * 50)
    print("PUBLIC POST ANALYSIS")
    print("=" * 50)

    username = get_username()

    caption = get_required_text("Enter public post caption: ")

    words = re.findall(r"\b[\w']+\b", caption.lower())
    word_counts = Counter(words)

    hashtags = re.findall(r"#([\w]+)", caption)
    mentions = re.findall(r"@([A-Za-z0-9._]+)", caption)
    urls = re.findall(r"https?://[^\s]+|www\.[^\s]+", caption)

    return {
        "type": "post",
        "username": username,
        "caption": caption,
        "character_count": len(caption),
        "word_count": len(words),
        "unique_word_count": len(set(words)),
        "top_repeated_words": [
            {"word": word, "count": count}
            for word, count in word_counts.most_common(10)
        ],
        "hashtags": hashtags,
        "mentions": mentions,
        "urls": urls,
        "notes": [
            "Caption was manually entered.",
            "Extracted mentions and URLs are not contacted or opened."
        ]
    }
