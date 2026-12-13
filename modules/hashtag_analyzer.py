
from collections import Counter

from modules.input_helpers import get_required_text
from modules.data_validator import validate_hashtags


def analyze_hashtags():

    print("\n" + "=" * 50)
    print("HASHTAG ANALYSIS")
    print("=" * 50)

    caption = get_required_text("Enter public caption: ")

    hashtags = [
        tag.lower()
        for tag in validate_hashtags(caption)
    ]

    frequency = Counter(hashtags)

    total = len(hashtags)
    unique = len(frequency)

    average_length = (
        round(sum(len(tag) for tag in hashtags) / total, 2)
        if total else 0
    )

    return {
        "type": "hashtag",
        "source_text": caption,
        "total_hashtags": total,
        "unique_hashtags": unique,
        "duplicate_count": total - unique,
        "average_hashtag_length": average_length,
        "hashtag_frequency": [
            {
                "hashtag": "#" + tag,
                "count": count
            }
            for tag, count in frequency.most_common()
        ],
        "notes": [
            "Hashtags are extracted from manually supplied text."
        ]
    }
