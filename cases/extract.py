from tavily.errors import TavilyKeylessLimitError

from constants import start_url
from setup import client


def extract(urls: str | list = start_url):
    try:
        response: dict = client.extract(urls, include_images=True)

        for result in response["results"]:
            print(f"URL: {result['url']}")
            print(f"Raw Content: {result['raw_content']}")
            print(f"Images: {result['images']}\n")


    except TavilyKeylessLimitError as e:
        print(e)
extract()
