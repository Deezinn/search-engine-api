from tavily.errors import TavilyKeylessLimitError

from constants import start_url
from setup import client


def map():
    try:
        response = client.map(
        url=start_url, max_depth=2, limit=30, instructions="find pages on citrus fruit"
        )
        for link in response['results']:
            print(link)
    except TavilyKeylessLimitError as e:
        print(e)

map()
