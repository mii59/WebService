import requests

def google_search(query, num=5):
    """
    Выполняет поиск в Google Custom Search API.
    
    :param query: поисковый запрос
    :param api_key: ключ API Google
    :param cse_id: ID поисковой системы (Custom Search Engine)
    :param num: количество результатов (максимум 10)
    :return: список результатов (заголовок и ссылка)
    """
    num = min(num, 10)  # Максимум 10 результатов
    api_key = 'AIzaSyAUuX-IKQJIPX2GBMkgWWOMKiACfac1-Xo'   # Api Key 1
    cse_id = '871f60bc2508a49cb'   # Идентификатор поисковой системы. Название поисковой системы: cse_II 

    url = 'https://www.googleapis.com/customsearch/v1'
    params = {
        'q': query,
        'key': api_key,
        'cx': cse_id,
        'num': num
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    results = response.json().get('items', [])
    return [{'title': item['title'], 'link': item['link']} for item in results]

# Пример вызова (нужны свои api_key и cse_id):
# results = google_search('Python programming', 'YOUR_API_KEY', 'YOUR_CSE_ID')
# for r in results:
#     print(r['title'], r['link'])

