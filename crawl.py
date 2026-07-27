import urllib.parse
from bs4 import BeautifulSoup, Tag


def normalise_url(input_url: str) -> str:
    split_url = urllib.parse.urlsplit(input_url)
    path_trimmed = split_url.path.rstrip("/")
    return f"{split_url.hostname}{path_trimmed}"

def get_heading_from_html(html: str) -> str:
    soup = BeautifulSoup(html, 'html.parser')
    h_text = soup.find("h1")
    pass


def get_first_paragraph_from_html(html: str) -> str:
    pass