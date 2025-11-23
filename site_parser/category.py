from.base import BaseParser

class CategoryParser(BaseParser):
    def get_categories(self) -> list[dict[str, str]]:
        soup = self.get_soup()

        nav_row = soup.find('div', class_='nav_row')
        categories = nav_row.find_all('li')
        result = []

        for category in categories:
            name = category.get_text(strip=True)

            if name.lower() in ['реклама', 'контакты', '']:
                continue
            href = category.find('a').get('href')
            result.append({
                'name': name,
                'href': href,
            })
        return result