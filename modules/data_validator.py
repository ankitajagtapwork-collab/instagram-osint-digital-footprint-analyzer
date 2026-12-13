
import re


def validate_username(username):
    username = username.strip().lstrip("@")
    return bool(
        username
        and len(username) <= 30
        and re.fullmatch(r"[A-Za-z0-9._]+", username)
    )


def validate_number(value):
    try:
        return int(value) >= 0
    except (ValueError, TypeError):
        return False


def validate_url(url):
    if not url:
        return True

    return bool(
        re.fullmatch(
            r"https?://[^\s]+|www\.[^\s]+",
            url.strip(),
            re.IGNORECASE
        )
    )


def validate_caption(caption):
    return bool(caption and caption.strip())


def validate_hashtags(text):
    return re.findall(r"#([A-Za-z0-9_]+)", text)
