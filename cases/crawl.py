from tavily.errors import TavilyKeylessLimitError

from constants import start_url
from setup import client


def crawl():
    try:
       response = client.crawl(url=start_url, max_depth=3, limit=50, instructions='Find all pages on citrus fruits')
       for result in response['results']:
           print(result['url'])
           print(result['raw_content'])
    except TavilyKeylessLimitError as e:
        print(e)

crawl()
