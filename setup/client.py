from tavily import TavilyClient
from setup.keys import keys

client = TavilyClient(api_key=keys.API_KEY, client_name='study', )
