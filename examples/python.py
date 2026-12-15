import os

from crawlora_courtyard import CourtyardClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CourtyardClient(api_key=api_key) as client:
    recently_listed = client.recently_listed(limit=3)
    print('recently_listed', recently_listed)
    market_search = client.market_search(body={'q': 'Pikachu', 'page_size': 24})
    print('market_search', market_search)
