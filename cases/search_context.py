from tavily.errors import TavilyKeylessLimitError

from setup.client import client


def searchContext(query: str):
    try:
        response: str = client.get_search_context(query=query)
        return response
    except TavilyKeylessLimitError as e:
       print(e)
       print('retry after: ', e.retry_after_seconds, 'seconds')

