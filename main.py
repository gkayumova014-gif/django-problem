import requests
import bs4

site = 'https://upl.uz'
page_html = requests.get(site).text

page_soup = bs4.BeautifulSoup(page_html, 'html.parser')

news_wrapper = page_soup.find('div', id='upl-content')

all_news_wrapper = news_wrapper.find_all('div', class_='sh-news')

result = []

for item in all_news_wrapper:
    title = item.find('h2').get_text()
    print(title)
    description = item.find('div', class_='sh-text').next.get_text(strip=True)
    print(description)
    img_link = item.find('img').get('data-src')
    print(img_link)
    side_date = item.find('div', class_='side-date').find_all('span')
    side_date = [i.get_text() for i in side_date]
    print(side_date)
    if len(side_date) == 2:
        time, comments = side_date
    else:
        time = side_date[0]
        comments = 0

result.append({
        'title': title,
        'description': description,
        'img_link': img_link,
        'side_date': side_date,
        'time': time,
        'comments': comments
    })
print(result)

import json

with open('upl.json', mode='w', encoding='utf-8') as file:
    json.dump(result, file, indent=4, ensure_ascii=False)
