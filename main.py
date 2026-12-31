from optparse import Values

from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from typing import List
from fastapi import Form

app = FastAPI()

stats = []
main_text = "Помогаю бизнесу находить уникальность и масштабировать прибыль"
second_text = "Эксперт-практик по стратегиям, маркетингу и брендингу. Спикер корпорации МСП."
zayvki = []
main_pic = "/static/images/1.jpg"
result_blocks = [{"ID": 1, "Name" : "Миссия, ценности и принципы", "Values": [{"Name":"Миссия", "Val":"Я верю: сильный и честный бизнес делает страну сильнее. Помогая клиентам развивать бизнес, мы шаг за шагом формируем в России цивилизованный, зрелый рынок: такой, где партнёрство важнее разовой выгоды, а репутация дороже сиюминутной прибыли."}, {"Name":"Видение", "Val":"Сделать Россию экономикой №1 в мире за счет внедрения культуры системного маркетинг-менеджмента на предприятиях страны, чтобы рост бизнеса и ВВП был управляемым и прогнозируемым в основе которого традиционные человеческие ценности: порядочность, ответственность и уважение к людям."},{"Name": "Ценности и принципы", "Val":[{"Name":"Компетентность и результат", "url":"https://avatars.mds.yandex.net/i?id=41ad00ce14aaff0a766ef912f622919906e4c490-4055444-images-thumbs&n=13",  "Val":"Экспертиза, которая приводит к измеримому результату. Я всегда объясняю как работает, то что я предлагаю, сколько времени займёт и что считать успехом."}, {"Name":"Партнерство и вин-вин:", "url":"https://avatars.mds.yandex.net/i?id=58a1da06cd284f75e74add3d6a031523f5276b82-9221149-images-thumbs&n=13","Val":"Работаем вместе, а не «сверху». Я приношу экспертизу, вы -  знание своего бизнеса. Успех клиента -  это и мой успех."}, {"Name":"Забота и индивидуальность","url":"https://i.pinimg.com/originals/69/a1/51/69a15134e82c6c087dfddb3f3fcc3a8b.jpg", "Val":"Нет универсальных «волшебных таблеток», которые работают у всех. Нет одинаковых бизнесов, нет одинаковых решений. Подбираю решения под вашу ситуацию, команду и ресурсы."}]}]},
                 {"ID": 2, "Name" : "Мой подход", "Values": [{"Name":"Никакой воды, абстракций и модных слов", "Val":"Только проверенные инструменты маркетинга, практика и шаги которые можно внедрить."}, {"Name":"Никаких болей, манипуляций и дожимов.", "Val":"Прибыль растет за счет системности, выстроенных процессов и внимания к вашим клиентам."},{"Name": "Фокус на вашу пользу, ресурс и возможности для роста", "Val":"Для меня в бизнесе важны не безликие лиды, а живые люди: ваши клиенты, ваша команда, вы сами. Решения должны быть полезны именно вам."}]},]

# Подключаем статику и шаблоны
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# 1. Главная страница
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html", context={"url_main_picture": main_pic, "result_blocks" : result_blocks, "main_text" : main_text, "second_text" : second_text, "stats" : stats})

@app.get("/stat", response_class=HTMLResponse)
async def add_root(request: Request):
    return templates.TemplateResponse(request=request, name="stat.html")

@app.get("/history_me", response_class=HTMLResponse)
async def add_root(request: Request):
    return templates.TemplateResponse(request=request, name="history.html")

@app.get("/about", response_class=HTMLResponse)
async def add_root(request: Request):
    return templates.TemplateResponse(request=request, name="about.html")

@app.get("/add_stats_url", response_class=HTMLResponse)
async def add_root(request: Request):
    return templates.TemplateResponse(request=request, name="add_stat.html")

@app.get("/add", response_class=HTMLResponse)
async def add_root(request: Request):
    return templates.TemplateResponse(request=request, name="add_vlock.html")

@app.post("/add_stat_def", response_class=HTMLResponse)
async def add_root(request: Request, name: str = Form(...)):
    global stats
    print(name)
    stats.append({"ID": len(stats)+1, "Name": name})
    return RedirectResponse(url=f"/admin", status_code=303)

@app.get("/del_stat_def/{id}", response_class=HTMLResponse)
async def add_root(request: Request, id: int):
    global stats
    print(id)
    for stat in stats:
        if stat["ID"] == id:
            stats.remove(stat)
            return RedirectResponse(url=f"/admin", status_code=303)

@app.post("/add_zay", response_class=HTMLResponse)
async def add_root(request: Request, name: str = Form(...)):
    global zayvki
    print(name)
    zayvki.append(name)
    return RedirectResponse(url=f"/", status_code=303)

@app.post("/edit_second_text", response_class=HTMLResponse)
async def add_root(request: Request, second_text1: str = Form(...)):
    global second_text
    print(second_text1)
    second_text = second_text1
    return RedirectResponse(url=f"/admin", status_code=303)

@app.post("/edit_main_text", response_class=HTMLResponse)
async def add_root(request: Request, main_text1: str = Form(...)):
    global main_text
    print(main_text1)
    main_text = main_text1
    return RedirectResponse(url=f"/admin", status_code=303)

@app.get("/edit/{ID}/", response_class=HTMLResponse)
async def edit_root(request: Request, ID: str):
    global result_blocks
    if ID == "main_picture":
        return templates.TemplateResponse(request=request, name="edit_dop.html", context={"name" : "меняем главную картинку", "text": "введите новую ссылку на изображение"})
    for block in result_blocks:
        if block["ID"] == int(ID):
            result_blocks.remove(block)
    return RedirectResponse(url=f"/admin", status_code=303)

@app.post("/add_block", response_class=HTMLResponse)
async def editdop_root(request: Request, block_name: str = Form(...), item: List[str] = Form(...), val: List[str] = Form(...)):
    global result_blocks
    Values = []
    for i in range(0, len(item)):
        Values.append({"Name":item[i], "Val":val[i]})
    result_blocks.append({"ID": len(result_blocks) + 1, "Name": block_name, "Values": Values})
    print(f"Основное поле: {block_name}")
    print(f"Добавленные аргументы: {item}")
    return RedirectResponse(url="/admin", status_code=303)

@app.post("/edit_dop", response_class=HTMLResponse)
async def add_vlock_root(request: Request, name: str = Form(...)):
    global main_pic
    main_pic = name
    return RedirectResponse(url="/admin", status_code=303)

@app.get("/admin", response_class=HTMLResponse)
async def admin_root(request: Request):
    global result_blocks
    global main_text
    global second_text
    global main_pic
    global zayvki
    return templates.TemplateResponse(request=request, name="admin.html", context={"url_main_picture": main_pic, "result_blocks" : result_blocks, "zayvki" : zayvki, "main_text" : main_text, "second_text" : second_text,  "stats" : stats})