import xml.etree.ElementTree as ET
import requests

RSS_URL = "https://timesofindia.indiatimes.com/rssfeedstopstories.cms"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "application/rss+xml, application/xml, text/xml;q=0.9, */*;q=0.8",
}


def fetch_top_headlines(url: str, limit: int = 5) -> list[str]:
    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()

    root = ET.fromstring(response.content)
    headlines: list[str] = []
    seen: set[str] = set()

    for item in root.findall(".//item/title"):
        if not item.text:
            continue

        text = " ".join(item.text.split())
        if not text:
            continue

        key = text.lower()
        if key in seen:
            continue

        seen.add(key)
        headlines.append(text)

        if len(headlines) == limit:
            break

    return headlines


def main() -> None:
    try:
        top_headlines = fetch_top_headlines(RSS_URL, limit=5)
        for index, headline in enumerate(top_headlines, start=1):
            print(f"{index}. {headline}")
    except requests.RequestException as exc:
        print(f"Error fetching feed: {exc}")
    except ET.ParseError as exc:
        print(f"Error parsing RSS XML: {exc}")


if __name__ == "__main__":
    main()