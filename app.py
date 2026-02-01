# import os
import uvicorn
from os import makedirs
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import logging
from decouple import config

from parser import website_parsing, website_parsing_full_text, smart_text_parser_extended, smart_text_parser_structured
from webSearch import google_search

app = FastAPI()


# =================================================================================================================
# Настройка логирования
logger = logging.getLogger('my_logger')
logger.setLevel(logging.INFO)

# Создаём папку logs, если нет
makedirs('./logs', exist_ok=True)

# Создаём файловый обработчик
file_handler = logging.FileHandler('./logs/app.log', encoding='utf-8')
formatter = logging.Formatter('%(asctime)s %(levelname)s:%(message)s')
file_handler.setFormatter(formatter)

# Добавляем обработчик к логгеру
logger.addHandler(file_handler)

logging.getLogger("telegram").setLevel(logging.WARNING)   # Уменьшить уровень логирования для библиотеки telegram
logging.getLogger("urllib3").setLevel(logging.WARNING)
logging.getLogger("requests").setLevel(logging.WARNING)
logging.getLogger("httpx").setLevel(logging.WARNING)
# =================================================================================================================


# переменные для работы
HOST = config("HOST")
PORT = int(config("PORT"))

templates = Jinja2Templates(directory="templates")
# Подключаем папку со статикой (для CSS, JS если нужно)
app.mount("/static", StaticFiles(directory="static"), name="static")


# =================================================================================================================
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
# =================================================================================================================


# import requests
# from bs4 import BeautifulSoup

# =================================================================================================================
@app.post("/parse")
async def parse_site(request: Request):
    data = await request.json()
    url = data.get("url")
    if not url:
        return JSONResponse({"error": "URL не указан"}, status_code=400)
    # pars_res = website_parsing(url)
    # pars_res = website_parsing_full_text(url)
    # pars_res = smart_text_parser_extended(url)
    pars_res = smart_text_parser_structured(url)
    return pars_res
# =================================================================================================================



# =================================================================================================================
@app.post("/wsearch")
async def parse_site(request: Request):
    data = await request.json()
    search_bar = data.get("search_bar")
    if not search_bar:
        return JSONResponse({"error": "Не указана поисковая строка"}, status_code=400)
    search_results = google_search(search_bar, 10)   # 10 - максимальное количество результатов (ограничение API)
    return search_results
# =================================================================================================================




if __name__ == "__main__":
    # logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    uvicorn.run("app:app", host=HOST, port=PORT, log_level="info")
