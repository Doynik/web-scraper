import urllib.parse


def normalise_url(input_url: str) -> str:
    split_url = urllib.parse.urlsplit(input_url)
    path_trimmed = split_url.path.rstrip("/")
    print("TRIMMED PATH", path_trimmed)
    return f"{split_url.hostname}{path_trimmed}"