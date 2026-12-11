from tavily.errors import TavilyKeylessLimitError

from service.response_service import ResponseService
from setup.client import client


def search(text: str, especify: str = '') -> str| dict | None:

    if not text:
        raise ValueError("Texto vázio.")
    query = f'"{text}" {especify}' if text and especify else f'{text}'

    try:
        response: dict = client.search(query=query, country='Brazil', max_results=2, language='pt')
        return ResponseService(response=response).get_content()
    except TavilyKeylessLimitError as e:
        print(e)
