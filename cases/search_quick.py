from tavily.errors import TavilyKeylessLimitError

from setup import client


def searchQuick(text: str):
    try:
        response: str = client.qna_search(query=text, country='Brazil')
        return response
    except TavilyKeylessLimitError as e:
        print(e)
