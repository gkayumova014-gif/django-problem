from .base import BaseParser

class DetailParser(BaseParser):
    def get_news(self, categories):
        result = {}
        for category in categories:
            category_name = category['name']

            result[category_name] = []
            url = f'{self.site_url}{category["href"]}'
            category_soup = self.get_soup(url)

            news_wrapper = category_soup.find('div', id='content-block')

            all_news_wrapper = news_wrapper.find_all('div', class_='sh-news')

            print(f'[INFO] {category_name=}')

            for item in all_news_wrapper:
                title = item.find('h2').get_text
                description = item.find('div', class_='sh-text').next.get_text(strip=True)
                img_link = item.find('img').get('data-src')
                side_date = item.find('div', class_='side-date').find_all('span')
                side_date = [i.get_text() for i in side_date]
                if len(side_date) == 2:
                    time, comments = side_date
                else:
                    time = side_date[0]
                    comments = 0
            print(f'----[INFO] {title=}')
            result[category['name']].append({
                'title': title,
                'description': description,
                'img_link': img_link,
                'side_date': side_date,
                'time': time,
                'comments': comments
            })
        return result