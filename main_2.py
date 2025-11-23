from pprint import pprint

from site_parser.category import CategoryParser
from site_parser.detail import DetailParser


def main() -> None:
    category_parser = CategoryParser()
    categories = category_parser.get_categories()

    detail_parser = DetailParser()
    result = detail_parser.get_news(categories)

    pprint(result)

main()

import json

with open('upl.json', mode='a') as file:
    