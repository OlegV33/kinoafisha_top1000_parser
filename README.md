# kinoafisha_top1000_parser
**Парсинг оценок top 1000 фильмов сайта Киноафиша в .xlsx файл.**

Эта программа позволяет парсить список top 1000 https://www.kinoafisha.info/rating/movies/ c рейтингами фильмов с сайта Киноафиша. 

Она использует библиотеки requests и BeautifulSoup для извлечения данных о рейтингах с сайта Киноафиша, а затем записывает эти данные в таблицу xlsx.

**Как запустить.**
1. Склонируйте репозиторий с помощью команды git clone [URL репозитория].
2. Установите необходимые библиотеки: в cmd выполните команды pip install requests и pip install beautifulsoup4 lxml.
3. Запустите программу с помощью команды python main.py.
4. Программа создаст файл .xlsx с названиями, странами, датами выхода и рейтингами фильмов.
   ![Таблица с рейтингами](https://github.com/OlegV33/kinoafisha_top1000_parser/blob/master/user_rates.png)
