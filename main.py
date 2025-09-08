import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def collect_user_rates(page_num):

    data = []
    while True:
        url = f'https://www.kinoafisha.info/rating/movies/?page={page_num}/'

        html_content = requests.get(url).text

        soup = BeautifulSoup(html_content, 'lxml')

        entries = soup.find_all('div', class_='movieList_item movieItem movieItem-rating movieItem-position')

        if len(entries) == 0 or page_num >= 10:  # Признак остановки
            break

        for entry in entries:
            film_name = entry.find('a', class_='movieItem_title').text

            date_country = entry.find('span', class_='movieItem_year').text
            country = date_country[6: ]
            release_date = date_country[ :4]

            rating = entry.find('span', class_='movieItem_itemRating miniRating miniRating-good').text

            data.append({'film_name': film_name, 'country': country, 'release_date': release_date, 'rating': rating})

        page_num += 1  # Переходим на следующую страницу

    return data

user_rates = collect_user_rates(page_num=0)

print(len(user_rates))

df = pd.DataFrame(user_rates)

df.to_excel('user_rates.xlsx')