# pip install requests beautifulsoup4

import requests
from bs4 import BeautifulSoup, Comment
from bs4.element import Tag
from fastapi.responses import JSONResponse



# =================================================================================================================
def website_parsing(url: str):
    try:
        resp = requests.get(url)
        resp.raise_for_status()  # Проверка успешности запроса
        soup = BeautifulSoup(resp.text, 'html.parser')
        # Находим все заголовки h1 на странице
        # headers = soup.find_all('h1')
        headers_h1 = [h.get_text(strip=True) for h in soup.find_all("h1")]
        headers_h2 = [h.get_text(strip=True) for h in soup.find_all("h2")]
        paragraphs = [p.get_text(strip=True) for p in soup.find_all("p")]
        links = [a.get("href") for a in soup.find_all("a", href=True)]
        return {
            "h1": headers_h1,
            "h2": headers_h2,
            "paragraphs": paragraphs,
            "links": links
        }
    except requests.RequestException as e:
        return JSONResponse({"error": str(e)}, status_code=500)
# =================================================================================================================



# =================================================================================================================
def website_parsing_full_text_0(url: str):
    try:
        resp = requests.get(url)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, 'html.parser')

        # Собираем заголовки всех уровней с переносами строк между ними
        headers = []
        for level in range(1, 7):
            headers.extend([h.get_text(separator='\n', strip=True) for h in soup.find_all(f'h{level}')])
        # Параграфы
        paragraphs = [p.get_text(separator='\n', strip=True) for p in soup.find_all('p')]
        # Элементы списков
        list_items = [li.get_text(separator='\n', strip=True) for li in soup.find_all('li')]
        # Цитаты
        blockquotes = [bq.get_text(separator='\n', strip=True) for bq in soup.find_all('blockquote')]
        # Тексты внутри <article> (если есть)
        articles = []
        for article in soup.find_all('article'):
            articles.append(article.get_text(separator='\n', strip=True))
        # Ссылки
        links = [a.get('href') for a in soup.find_all('a', href=True)]

        # Объединяем всё, добавляя между блоками двойной перенос строки для читаемости
        full_text = '\n\n'.join(headers + paragraphs + list_items + blockquotes + articles)

        return {
            "full_text": full_text,
            "h1": [h.get_text(strip=True) for h in soup.find_all("h1")],
            "h2": [h.get_text(strip=True) for h in soup.find_all("h2")],
            "h3": [h.get_text(strip=True) for h in soup.find_all("h3")],
            "h4": [h.get_text(strip=True) for h in soup.find_all("h4")],
            "h5": [h.get_text(strip=True) for h in soup.find_all("h5")],
            "h6": [h.get_text(strip=True) for h in soup.find_all("h6")],
            "paragraphs": paragraphs,
            "list_items": list_items,
            "blockquotes": blockquotes,
            "articles": articles,
            "links": links
        }
    except requests.RequestException as e:
        return JSONResponse({"error": str(e)}, status_code=500)
# =================================================================================================================



# =================================================================================================================
def website_parsing_full_text(url: str):
    try:
        resp = requests.get(url)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, 'html.parser')

        # Собираем заголовки по уровням
        headers = []
        for level in range(1, 7):
            headers.extend([h.get_text(separator='\n', strip=True) for h in soup.find_all(f'h{level}')])
        # Параграфы
        paragraphs = [p.get_text(separator='\n', strip=True) for p in soup.find_all('p')]
        # Элементы списков
        list_items = [li.get_text(separator='\n', strip=True) for li in soup.find_all('li')]
        # Цитаты
        blockquotes = [bq.get_text(separator='\n', strip=True) for bq in soup.find_all('blockquote')]
        # Тексты внутри <article> (если есть)
        articles = []
        for article in soup.find_all('article'):
            articles.append(article.get_text(separator='\n', strip=True))
        # Ссылки
        links = [a.get('href') for a in soup.find_all('a', href=True)]

        # Объединяем всё, добавляя между блоками двойной перенос строки для читаемости
        full_text = '\n\n'.join(headers + paragraphs + list_items + blockquotes + articles)

        return {
            "full_text": full_text,
            "h1": [h.get_text(strip=True) for h in soup.find_all("h1")],
            "h2": [h.get_text(strip=True) for h in soup.find_all("h2")],
            "h3": [h.get_text(strip=True) for h in soup.find_all("h3")],
            "h4": [h.get_text(strip=True) for h in soup.find_all("h4")],
            "h5": [h.get_text(strip=True) for h in soup.find_all("h5")],
            "h6": [h.get_text(strip=True) for h in soup.find_all("h6")],
            "paragraphs": paragraphs,
            "list_items": list_items,
            "blockquotes": blockquotes,
            "articles": articles,
            "links": links
        }
    except requests.RequestException as e:
        return JSONResponse({"error": str(e)}, status_code=500)
# =================================================================================================================



# =================================================================================================================
def smart_text_parser(url: str):
    try:
        resp = requests.get(url)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, 'html.parser')

        # Удаляем скрипты, стили, комментарии
        for tag in soup(['script', 'style', 'noscript']):
            tag.decompose()
        for comment in soup.find_all(string=lambda text: isinstance(text, Comment)):
            comment.extract()

        # Удаляем элементы, которые скорее всего меню, футеры, боковые панели
        blacklist_keywords = ['nav', 'menu', 'footer', 'header', 'sidebar', 'ads', 'cookie', 'subscribe', 'popup']
        for tag in soup.find_all(True):
            classes = tag.get('class') or []
            id_ = tag.get('id') or ''
            # Проверяем в классах и id наличие ключевых слов
            if any(kw in ' '.join(classes).lower() for kw in blacklist_keywords) or any(kw in id_.lower() for kw in blacklist_keywords):
                tag.decompose()

        # Теперь собираем текст с выделением заголовков и параграфов
        content_lines = []

        for elem in soup.find_all(['h1','h2','h3','h4','h5','h6','p']):
            text = elem.get_text(strip=True)
            if not text:
                continue
            # Добавим заголовки с пометкой уровня
            if elem.name.startswith('h'):
                level = int(elem.name[1])
                prefix = '\n' + ('#' * level) + ' '  # Markdown-подобное обозначение заголовка
                content_lines.append(prefix + text)
            else:
                # Параграфы просто добавляем с переносом
                content_lines.append(text)

        full_text = '\n\n'.join(content_lines)

        return {
            "full_text": full_text
        }
    except requests.RequestException as e:
        return {"error": str(e)}
# =================================================================================================================



# =================================================================================================================
def smart_text_parser_extended(url: str):
    try:
        resp = requests.get(url)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, 'html.parser')

        # # Удаляем скрипты, стили, комментарии
        # for tag in soup(['script', 'style', 'noscript']):
        #     tag.decompose()
        # for comment in soup.find_all(string=lambda text: isinstance(text, Comment)):
        #     comment.extract()

        # # Удаляем элементы меню, футеров, боковых панелей и рекламы
        # blacklist_keywords = ['nav', 'menu', 'footer', 'header', 'sidebar', 'ads', 'cookie', 'subscribe', 'popup']
        # soups = soup.find_all(True)
        # counter = 0
        # for tag in soups:
        #     counter += 1
        #     try:
        #         # if not isinstance(tag, Tag):
        #         if tag.decomposed:
        #             continue  # пропускаем, если не тег
        #         classes = tag.get('class') or []
        #         id_ = tag.get('id') or ''
        #         if any(kw in ' '.join(classes).lower() for kw in blacklist_keywords) or any(kw in id_.lower() for kw in blacklist_keywords):
        #             tag.decompose()
        #     except Exception as e:
        #         continue

        # Собираем заголовки по уровням
        headers = {f'h{i}': [] for i in range(1,7)}
        for i in range(1,7):
            headers[f'h{i}'] = [h.get_text(separator='\n', strip=True) for h in soup.find_all(f'h{i}')]
        # Параграфы
        paragraphs = [p.get_text(separator='\n', strip=True) for p in soup.find_all('p')]
        # Списки (li)
        list_items = [li.get_text(separator='\n', strip=True) for li in soup.find_all('li')]
        # Цитаты (blockquote)
        blockquotes = [bq.get_text(separator='\n', strip=True) for bq in soup.find_all('blockquote')]
        # Тексты внутри article
        articles = [article.get_text(separator='\n', strip=True) for article in soup.find_all('article')]
        # Ссылки
        links = [a.get('href') for a in soup.find_all('a', href=True)]

        # Формируем full_text с Markdown-подобным форматированием
        content_lines = []
        # Добавляем заголовки с уровнем
        for level in range(1,7):
            for text in headers[f'h{level}']:
                content_lines.append('\n' + ('#' * level) + ' ' + text)
        # Добавляем параграфы
        for p in paragraphs:
            content_lines.append(p)
        # Добавляем списки
        if list_items:
            content_lines.append('\n- ' + '\n- '.join(list_items))
        # Добавляем цитаты
        for bq in blockquotes:
            content_lines.append('\n> ' + bq.replace('\n', '\n> '))
        # Добавляем тексты из article
        for art in articles:
            content_lines.append('\n' + art)
        full_text = '\n\n'.join(content_lines)

        return {
            "full_text": full_text,
            "h1": headers['h1'],
            "h2": headers['h2'],
            "h3": headers['h3'],
            "h4": headers['h4'],
            "h5": headers['h5'],
            "h6": headers['h6'],
            "paragraphs": paragraphs,
            "list_items": list_items,
            "blockquotes": blockquotes,
            "articles": articles,
            "links": links
        }
    except requests.RequestException as e:
        return {"error": str(e)}
# =================================================================================================================



# =================================================================================================================
def smart_text_parser_structured(url: str):
    try:
        resp = requests.get(url)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, 'html.parser')

        content_lines = []
        # Проходим по всем элементам внутри <body> (или всей страницы, если body нет)
        body = soup.body if soup.body else soup

        # Переменная для отслеживания текущего уровня заголовка
        current_header_level = 0

        # Функция для форматирования заголовка markdown-стилем
        def format_header(tag):
            level = int(tag.name[1])
            return '\n' + ('#' * level) + ' ' + tag.get_text(separator='\n', strip=True)

        # Проходим по всем элементам в body в порядке появления
        url = url[:-1]
        for elem in body.descendants:
            if not hasattr(elem, 'name'):
                continue  # пропускаем текстовые узлы

            # Если элемент — заголовок
            if elem.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
                content_lines.append(format_header(elem))

            # Если параграф
            elif elem.name == 'p':
                text = elem.get_text(separator='\n', strip=True)
                if text:
                    content_lines.append(text)

            # Если список (ul или ol) — добавим все li с маркерами
            elif elem.name in ['ul', 'ol']:
                lis = elem.find_all('li', recursive=False)
                if lis:
                    prefix = '-' if elem.name == 'ul' else '1.'
                    list_text = '\n'.join(f"{prefix} {li.get_text(separator=' ', strip=True)}" for li in lis)
                    content_lines.append(list_text)

            # Цитаты
            elif elem.name == 'blockquote':
                bq_text = elem.get_text(separator='\n', strip=True)
                if bq_text:
                    # Добавляем > в начале каждой строки
                    bq_lines = '\n'.join('> ' + line for line in bq_text.splitlines())
                    content_lines.append(bq_lines)

            # Ссылки — вставим их рядом с текстом, если есть
            elif elem.name == 'a' and elem.has_attr('href'):
                href = elem['href']
                link_text = elem.get_text(strip=True)
                sl = ''
                if "https://" not in href.lower():  # Если href - местная сслылка, добавляем к ней поисковый url
                    sl = url + href
                else:
                    sl = href
                if link_text:
                    content_lines.append(f'{link_text} ({sl})')

            # Можно добавить другие теги по желанию

        full_text = '\n\n'.join(content_lines)

        # Для удобства можно вернуть и списки заголовков и прочего, как раньше
        headers = {f'h{i}': [h.get_text(separator='\n', strip=True) for h in soup.find_all(f'h{i}')] for i in range(1,7)}
        paragraphs = [p.get_text(separator='\n', strip=True) for p in soup.find_all('p')]
        list_items = [li.get_text(separator='\n', strip=True) for li in soup.find_all('li')]
        blockquotes = [bq.get_text(separator='\n', strip=True) for bq in soup.find_all('blockquote')]
        articles = [article.get_text(separator='\n', strip=True) for article in soup.find_all('article')]
        links = [a.get('href') for a in soup.find_all('a', href=True)]

        return {
            "full_text": full_text,
            "h1": headers['h1'],
            "h2": headers['h2'],
            "h3": headers['h3'],
            "h4": headers['h4'],
            "h5": headers['h5'],
            "h6": headers['h6'],
            "paragraphs": paragraphs,
            "list_items": list_items,
            "blockquotes": blockquotes,
            "articles": articles,
            "links": links
        }
    except requests.RequestException as e:
        return {"error": str(e)}
# =================================================================================================================

### Что здесь изменилось:

# - Проходим по всем элементам в порядке их появления в документе (body.descendants).  
# - Для каждого элемента смотрим, что это — заголовок, параграф, список, цитата, ссылка.  
# - Добавляем текст в content_lines в том порядке, в каком элементы идут в HTML.  
# - Заголовки форматируем с # по уровню.  
# - Списки превращаем в markdown-маркеры.  
# - Ссылки выводим с текстом и URL в скобках.  
# - В конце склеиваем всё в один большой текст full_text, который повторяет структуру документа.
