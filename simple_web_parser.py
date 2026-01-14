import requests
from bs4 import BeautifulSoup

def parse_titles(url):
    """
    Простой парсер: извлекает заголовки h2 с сайта.
    Пример использования: python simple_web_parser.py
    """
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Проверка на ошибки

        soup = BeautifulSoup(response.text, 'html.parser')
        titles = [h.text.strip() for h in soup.find_all('h2')][:5]  # Топ-5 заголовков

        print(f"Найдено заголовков: {len(titles)}")
        for i, title in enumerate(titles, 1):
            print(f"{i}. {title}")

        return titles
    except Exception as e:
        print(f"Ошибка: {e}")
        return []

# Тест
if __name__ == "__main__":
    parse_titles("https://example.com")  # Замени на реальный URL при тесте
