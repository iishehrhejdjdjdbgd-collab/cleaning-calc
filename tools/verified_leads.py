#!/usr/bin/env python3
"""
Генерирует 27 ПРОВЕРЕННЫХ В БРАУЗЕРЕ персональных демо (13 городов РФ):
- 7 СУПЕР-ГОРЯЧИХ: нет сайта вообще ИЛИ страница калькулятора/прайса сломана (пустая / 404)!
- 20 живых региональных сайтов без калькулятора (с их точными цветами, темой, углами и прайсом).

Собирает локальную панель продаж exports/outreach.html с фильтрами, трекером и шпаргалкой по хостингу/возражениям.
"""

import copy
import html
import json
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_CONFIG = ROOT / "config.json"
CLIENTS_DIR = ROOT / "clients"
BASE_URL = "https://iishehrhejdjdjdbgd-collab.github.io/cleaning-calc/"

VERIFIED_LEADS = [
    # ==================== СУПЕР-ГОРЯЧИЕ: НЕТ САЙТА ИЛИ СЛОМАН /calc / /tseny ====================
    {
        "group": "widget",
        "slug": "bgclean-nn",
        "priority": "Апгрейд формы /calc (без цен, узкая)",
        "name": "BG Clean",
        "city": "Нижний Новгород",
        "site_note": "bgclean.ru/calc — стоит узкая форма-анкета без показа цен рядом с опциями и с обрезанным заголовком",
        "theme": "light",
        "radiusPreset": "pill",
        "color": "#00aeef",
        "defaultMode": "cleaning",
        "phone": "+7 (920) 253-16-11",
        "whatsapp": "",
        "telegram": "BG_Clean",
        "vk": "uborka_kvartir_bgclean",
        "minOrder": 4000,
        "prices": {"regular": 100, "regular_min": 5000, "general": 160, "general_min": 7500, "post_repair": 200, "post_repair_min": 9500, "windows": 600},
        "dry": {"sofa2": 3000, "sofa3": 4000, "sofa_corner": 5000, "armchair": 1200, "chair": 400, "mattress1": 1500, "mattress2": 2500, "carpet": 350},
        "where_to_write": [
            {"label": "Telegram @BG_Clean ↗", "type": "tg", "url": "https://t.me/BG_Clean"},
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/uborka_kvartir_bgclean"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел вашу страницу bgclean.ru/calc — сейчас там стоит узкая анкета без цен рядом с услугами (и сверху немного обрезается заголовок, плюс химчистку и уборку нельзя удобно сложить в один чек).\n"
            "Собрал специально в вашем фирменном голубом цвете (#00aeef) и по вашим ценам из ВК современный интерактивный калькулятор на замену:\n"
            "{url}\n\n"
            "Клиент сразу видит стоимость каждой опции, живой чек, ориентировочное время и отправляет готовую заявку вам в Telegram.\n"
            "Уберу плашку «демо» и подключу панель, чтобы сами меняли цены. Разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "chistkadoma-sochi",
        "priority": "Сочи (пик НГ!) · Нет калькулятора",
        "name": "Чистка Дома",
        "city": "Сочи",
        "site_note": "chistka-doma.com — живой сайт (О нас / Услуги / Фото / Отзывы), но без цен и калькулятора",
        "theme": "light",
        "radiusPreset": "pill",
        "color": "#0fa7d9",
        "defaultMode": "dry",
        "onlyDry": True,
        "tagline": "Выездная химчистка мебели и ковров",
        "phone": "+7 (926) 126-58-56",
        "whatsapp": "79261265856",
        "telegram": "chistkadoma",
        "vk": "",
        "minOrder": 2000,
        "prices": {"regular": 100, "regular_min": 3000, "general": 170, "general_min": 5000, "post_repair": 220, "post_repair_min": 6000, "windows": 450},
        "dry": {"sofa2": 1500, "sofa3": 2100, "sofa_corner": 3000, "armchair": 600, "chair": 400, "mattress1": 1500, "mattress2": 2200, "carpet": 200},
        "where_to_write": [
            {"label": "Telegram @chistkadoma ↗", "type": "tg", "url": "https://t.me/chistkadoma"},
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79261265856"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт chistka-doma.com (Сочи) — отличный аккуратный дизайн, но в меню есть «Услуги», «Фото работ» и «Отзывы», а онлайн-калькулятора цены нет (только расчёт по фото).\n"
            "В декабре в Сочи перед праздниками точно завал вопросов «сколько стоит почистить диван/матрас?» — собрал в вашем стиле и по вашим ценам (диваны от 600 ₽/место, кресла от 400 ₽, матрасы от 1 500 ₽, ковры 200 ₽/м²) встраиваемый виджет:\n"
            "{url}\n\n"
            "Вставляется прямо на chistka-doma.com за 2 минуты — клиент набирает мебель, видит вилку и отправляет готовый заказ вам в Telegram/WhatsApp (а фото пятен докидывает прямо в чат).\n"
            "Без плашки «демо» + панель смены цен — разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "hot",
        "layout": "landing",
        "slug": "himoff-tmn",
        "priority": "ЛЕНДИНГ · Нет сайта, пост вчера",
        "name": "Himoff Клининг",
        "city": "Тюмень",
        "site_note": "vk.com/klining.himoff — сайта нет вообще, пост вчера (рук. Динар Садыков). Готов ПОЛНЫЙ САЙТ с анимациями!",
        "theme": "light",
        "radiusPreset": "medium",
        "color": "#b08657",
        "defaultMode": "cleaning",
        "phone": "+7 (922) 040-63-23",
        "whatsapp": "",
        "telegram": "",
        "vk": "klining.himoff",
        "minOrder": 4000,
        "prices": {"regular": 100, "regular_min": 4000, "general": 170, "general_min": 7000, "post_repair": 190, "post_repair_min": 7000, "windows": 450},
        "dry": {"sofa2": 2500, "sofa3": 3500, "sofa_corner": 4500, "armchair": 1000, "chair": 350, "mattress1": 2000, "mattress2": 3000, "carpet": 350},
        "where_to_write": [
            {"label": "ВК (Динар) ↗", "type": "vk", "url": "https://vk.me/klining.himoff"}
        ],
        "pitch": (
            "Динар, здравствуйте! Увидел вашу группу «Himoff» (Тюмень) — круто ведёте ВК, заметил, что своего сайта пока нет.\n"
            "Сделал для вас пример готового современного сайта-лендинга с анимациями и встроенным онлайн-калькулятором прямо в вашем стиле и по вашим ценам (поддерживающая от 4 000 ₽, генеральная и после ремонта от 7 000 ₽, химчистка от 3 500 ₽):\n"
            "{url}\n\n"
            "На сайте уже есть первый экран под Тюмень, гарантии, интерактивный калькулятор с чеком, блок «как проходит уборка», частые вопросы и кнопка заявки сразу к вам в ВК.\n"
            "Если формат заходит — подгоню все цены и тексты под вас, уберу плашку «демо» и дам панель, чтобы сами меняли прайс. Разово 3 000 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "hot",
        "layout": "landing",
        "slug": "devchonki-chel",
        "priority": "ЛЕНДИНГ · Нет сайта, активный ВК",
        "name": "Клининг «Девчонки»",
        "city": "Челябинск",
        "site_note": "vk.com/devchonki.cleaning — сайта нет, активные посты в декабре. Готов ПОЛНЫЙ САЙТ с анимациями!",
        "theme": "light",
        "radiusPreset": "pill",
        "color": "#ec599c",
        "defaultMode": "cleaning",
        "phone": "+7 (951) 438-58-34",
        "whatsapp": "",
        "telegram": "",
        "vk": "devchonki.cleaning",
        "minOrder": 3000,
        "prices": {"regular": 150, "regular_min": 3500, "general": 200, "general_min": 5000, "post_repair": 350, "post_repair_min": 7000, "windows": 500},
        "dry": {"sofa2": 2200, "sofa3": 2900, "sofa_corner": 3900, "armchair": 950, "chair": 350, "mattress1": 1800, "mattress2": 2800, "carpet": 350},
        "where_to_write": [
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/devchonki.cleaning"}
        ],
        "pitch": (
            "Здравствуйте! Увидел вашу группу «Девчонки» (Челябинск) — очень живая группа, заметил, что своего сайта пока нет.\n"
            "Собрал в вашем фирменном розовом стиле и прямо по вашему прайсу (150 / 200 / 350 ₽/м², окна от 500 ₽) готовый современный сайт-лендинг с анимациями и встроенным калькулятором:\n"
            "{url}\n\n"
            "Его можно привязать в шапке группы ВК и давать клиентам — человек сам считает заказ за 20 секунд и отправляет вам готовую заявку.\n"
            "Уберу плашку «демо», подгоню все тарифы (включая «Лайт»/«PRO») и дам панель смены цен. Разово 3 000 ₽ (без подписок, оплата после проверки).\n\n"
            "Посмотрите 30 секунд с телефона?"
        )
    },
    {
        "group": "hot",
        "layout": "landing",
        "slug": "domina-vrn",
        "priority": "ЛЕНДИНГ · Нет сайта, активный ВК",
        "name": "Клининг Домина",
        "city": "Воронеж",
        "site_note": "vk.com/clininggomina — сайта нет, посты в декабре (Майя Слета). Готов ПОЛНЫЙ САЙТ с анимациями!",
        "theme": "light",
        "radiusPreset": "medium",
        "color": "#1673b6",
        "defaultMode": "cleaning",
        "phone": "+7 (951) 544-99-09",
        "whatsapp": "",
        "telegram": "",
        "vk": "clininggomina",
        "minOrder": 2500,
        "prices": {"regular": 100, "regular_min": 2500, "general": 180, "general_min": 4500, "post_repair": 230, "post_repair_min": 5500, "windows": 500},
        "dry": {"sofa2": 2000, "sofa3": 2800, "sofa_corner": 3600, "armchair": 850, "chair": 300, "mattress1": 1600, "mattress2": 2400, "carpet": 300},
        "where_to_write": [
            {"label": "ВК (Майя) ↗", "type": "vk", "url": "https://vk.me/clininggomina"}
        ],
        "pitch": (
            "Майя, здравствуйте! Увидел вашу группу «Клининг Домина» (Воронеж) — заметил, что своего сайта пока нет.\n"
            "Сделал для вас пример готового современного сайта-лендинга с плавными анимациями и онлайн-калькулятором в вашем синем стиле и по вашим ценам (100 / 180 / 230 ₽/м², окна от 500 ₽):\n"
            "{url}\n\n"
            "Можно закрепить в меню группы ВК и ставить на Яндекс.Карты / Авито — клиент за 20 секунд сам считает цену, а вам в сообщения приходит готовая карточка заказа.\n"
            "Уберу плашку «демо», поставлю точный прайс и дам панель смены цен. Разово 3 000 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "hot",
        "layout": "landing",
        "slug": "olimp-nn",
        "priority": "ЛЕНДИНГ · Нет сайта, считают в личке",
        "name": "Олимп Клининг",
        "city": "Нижний Новгород",
        "site_note": "vk.com/clean_olimp_52 — нет сайта, считают вручную 15 мин. Готов ПОЛНЫЙ САЙТ с анимациями!",
        "theme": "light",
        "radiusPreset": "medium",
        "color": "#0d9488",
        "defaultMode": "cleaning",
        "phone": "+7 (996) 014-12-40",
        "whatsapp": "",
        "telegram": "",
        "vk": "clean_olimp_52",
        "minOrder": 2500,
        "prices": {"regular": 80, "regular_min": 2200, "general": 150, "general_min": 3800, "post_repair": 180, "post_repair_min": 4500, "windows": 400},
        "dry": {"sofa2": 2000, "sofa3": 2600, "sofa_corner": 3500, "armchair": 800, "chair": 350, "mattress1": 1500, "mattress2": 2200, "carpet": 300},
        "where_to_write": [
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/clean_olimp_52"}
        ],
        "pitch": (
            "Здравствуйте! Увидел вашу группу «Олимп Клининг» (Нижний Новгород) — заметил, что своего сайта пока нет, прайс в обсуждении и расчёт делаете вручную за 15 минут.\n"
            "Сделал для вас готовый современный сайт-лендинг с анимациями и встроенным онлайн-калькулятором в вашем бирюзовом стиле и по вашим ценам (80 / 150 ₽/м², окна от 400 ₽):\n"
            "{url}\n\n"
            "На сайте уже есть презентация, гарантии, калькулятор с живым чеком, этапы работы, ответы на частые вопросы и кнопка заявки в ваш ВК.\n"
            "Уберу плашку «демо», подгоню весь прайс и дам панель смены цен. Разово 3 000 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "hot",
        "layout": "landing",
        "slug": "inspector74-chel",
        "priority": "ЛЕНДИНГ · Старый сайт упал!",
        "name": "Инспектор Чистоты74",
        "city": "Челябинск",
        "site_note": "vk.com/clean_inspector74 — сайт clean-inspector74.ru упал! Готов ПОЛНЫЙ САЙТ с анимациями!",
        "theme": "light",
        "radiusPreset": "sharp",
        "color": "#1e2952",
        "defaultMode": "cleaning",
        "phone": "+7 (951) 266-88-48",
        "whatsapp": "",
        "telegram": "",
        "vk": "https://vk.ru/im?sel=-191140904",
        "minOrder": 4000,
        "prices": {"regular": 120, "regular_min": 4000, "general": 200, "general_min": 4000, "post_repair": 180, "post_repair_min": 4000, "windows": 300},
        "dry": {"sofa2": 1800, "sofa3": 2500, "sofa_corner": 3500, "armchair": 800, "chair": 300, "mattress1": 1500, "mattress2": 2500, "carpet": 300},
        "where_to_write": [
            {"label": "ВК (Михаил) ↗", "type": "vk", "url": "https://vk.ru/im?sel=-191140904"}
        ],
        "pitch": (
            "Михаил, здравствуйте! Зашёл в вашу группу «Инспектор Чистоты74» (Челябинск) — обратите внимание, что ссылка на ваш сайт clean-inspector74.ru сейчас не открывается.\n"
            "Собрал на замену в вашем тёмно-синем стиле и по вашему прайсу (120 / 200 / 180 ₽/м², мин. заказ 4 000 ₽, окна 300 ₽) современный сайт-лендинг с анимациями и встроенным онлайн-калькулятором:\n"
            "{url}\n\n"
            "Его можно поставить прямо вместо неработающего сайта — грузится мгновенно, без ежемесячных подписок.\n"
            "Уберу плашку «демо», подгоню все позиции и дам панель смены цен. Разово 3 000 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },

    # ==================== САЙТЫ БЕЗ КАЛЬКУЛЯТОРА (ВИДЖЕТ В ИХ СТИЛЕ) ====================
    {
        "group": "widget",
        "slug": "gorkyclean-nn",
        "priority": "5.7k ВК · Пост вчера, химчистка",
        "name": "Gorky CLEAN",
        "city": "Нижний Новгород",
        "site_note": "gorkyclean.ru + vk.com/himchistka_nizhni_novgorod — пост вчера (Дмитрий Романович), нет калькулятора",
        "theme": "light",
        "radiusPreset": "sharp",
        "color": "#007dd1",
        "defaultMode": "dry",
        "onlyDry": True,
        "customConfig": True,
        "tagline": "Выездная химчистка мебели, штор и мойка окон",
        "phone": "+7 (929) 044-81-22",
        "whatsapp": "",
        "telegram": "+79290448122",
        "vk": "himchistka_nizhni_novgorod",
        "minOrder": 2500,
        "prices": {"regular": 100, "regular_min": 3000, "general": 170, "general_min": 5000, "post_repair": 210, "post_repair_min": 6000, "windows": 500},
        "dry": {"sofa2": 2500, "sofa3": 4000, "sofa_corner": 4500, "armchair": 2000, "chair": 450, "mattress1": 2500, "mattress2": 4000, "carpet": 350},
        "where_to_write": [
            {"label": "ВК (Дмитрий) ↗", "type": "vk", "url": "https://vk.me/himchistka_nizhni_novgorod"},
            {"label": "Telegram ↗", "type": "tg", "url": "https://t.me/+79290448122"}
        ],
        "pitch": (
            "Дмитрий, здравствуйте! Посмотрел ваш сайт gorkyclean.ru и группу ВК — увидел, что на сайте сейчас написано «оставьте заявку, мы перезвоним и всё посчитаем».\n"
            "Собрал точно в вашем синем стиле (со строгими углами, как на сайте) и прямо по вашему прайсу (2-местный диван 2 500 ₽, 3-местный 4 000 ₽, угловой 4 500 ₽, кресло 2 000 ₽) готовый виджет-калькулятор:\n"
            "{url}\n\n"
            "Вставляется на gorkyclean.ru за 2 минуты и крепится в меню ВК — клиент сам набирает мебель и отправляет готовую заявку вам в Telegram или ВК.\n"
            "Без плашки «демо» + панель смены цен — разово 2 500 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "moemdom-kld",
        "priority": "Высокий чек (от 10 000 ₽!) · Калининград",
        "name": "Моем Дом",
        "city": "Калининград",
        "site_note": "moemdom.com — премиум чек от 10 000 ₽ + скидки по подписке, нет калькулятора",
        "theme": "light",
        "radiusPreset": "pill",
        "color": "#4574f7",
        "defaultMode": "cleaning",
        "phone": "+7 (4012) 336-717",
        "whatsapp": "",
        "telegram": "Moemdom",
        "vk": "",
        "minOrder": 10000,
        "prices": {"regular": 100, "regular_min": 5000, "general": 200, "general_min": 10000, "post_repair": 220, "post_repair_min": 11000, "windows": 500},
        "dry": {"sofa2": 2500, "sofa3": 3500, "sofa_corner": 4500, "armchair": 1200, "chair": 400, "mattress1": 1700, "mattress2": 3200, "carpet": 350},
        "where_to_write": [
            {"label": "Telegram @Moemdom ↗", "type": "tg", "url": "https://t.me/Moemdom"}
        ],
        "customConfig": True,
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт moemdom.com (Калининград) — отличный подробный прайс на 2026 год (Генеральная, Генеральная Премиум, Подписка 1/2/4 раза в месяц, После ремонта, мойка окон и все допы), но кнопка «Рассчитать стоимость» сейчас открывает просто форму звонка.\n"
            "Собрал в вашем синем стиле (#4574f7) и 1-в-1 до рубля по вашему прайсу 2026 года (сетки до 45/65/85/100 м², Генеральная Премиум с экономией, подписка 1×/2×/4× в месяц, духовка/холодильник по 700 ₽, заехать за ключами 500 ₽, мин. заказ 10 000 ₽ по городу и 15 000 ₽ по области) готовый встраиваемый калькулятор:\n"
            "{url}\n\n"
            "Вставляется прямо на moemdom.com за 2 минуты — клиент сам считает квартиру и отправляет вам в Telegram @Moemdom готовую заявку.\n"
            "Без плашки «демо» + с панелью самостоятельной смены цен — разово 3 000 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "cleantec-krs",
        "priority": "Высокий чек (250–360 ₽/м²) · Красноярск",
        "name": "Клинтек (Cleantec)",
        "city": "Красноярск",
        "site_note": "cleantec24.ru — статичная таблица прайса, высокий чек, активный TG @cleantec",
        "theme": "light",
        "radiusPreset": "pill",
        "color": "#1cbab9",
        "defaultMode": "cleaning",
        "phone": "+7 (923) 354-12-09",
        "whatsapp": "79233541209",
        "telegram": "cleantec",
        "vk": "",
        "minOrder": 4000,
        "prices": {"regular": 150, "regular_min": 4000, "general": 250, "general_min": 6500, "post_repair": 360, "post_repair_min": 8500, "windows": 690},
        "dry": {"sofa2": 4200, "sofa3": 5080, "sofa_corner": 6530, "armchair": 2180, "chair": 730, "mattress1": 3630, "mattress2": 5080, "carpet": 400},
        "where_to_write": [
            {"label": "Telegram @cleantec ↗", "type": "tg", "url": "https://t.me/cleantec"},
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79233541209"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт cleantec24.ru (Красноярск) — подробный прайс-лист, но онлайн-калькулятора на сайте нет (только расчёт по фото).\n"
            "Собрал точно в вашем бирюзовом стиле (pill-кнопки #1cbab9) и прямо с вашими ценами с /prajs-list/ (поддерживающая 150 ₽/м², генеральная 250 ₽/м², послестроительная 360 ₽/м², диваны 5 080 / 6 530 ₽) готовый виджет:\n"
            "{url}\n\n"
            "Вставляется прямо на cleantec24.ru за 2 минуты — клиент сам считает объект и отправляет готовую карточку заявки вам в Telegram или WhatsApp.\n"
            "Без плашки «демо» + панель смены цен — разово 3 000 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "profklin-smr",
        "priority": "Виджет Tilda · Pill + #2a7195",
        "name": "ПРОФКЛИН",
        "city": "Самара",
        "site_note": "profklin88.ru (Tilda) — форма «Узнайте стоимость» не считает цену",
        "theme": "light",
        "radiusPreset": "pill",
        "color": "#2a7195",
        "defaultMode": "cleaning",
        "phone": "+7 (917) 101-89-89",
        "whatsapp": "",
        "telegram": "Profklin_klining",
        "vk": "profklin_samara",
        "minOrder": 3500,
        "prices": {"regular": 130, "regular_min": 4500, "general": 280, "general_min": 6500, "post_repair": 300, "post_repair_min": 7500, "windows": 600},
        "dry": {"sofa2": 3500, "sofa3": 4500, "sofa_corner": 5500, "armchair": 1200, "chair": 450, "mattress1": 2200, "mattress2": 3200, "carpet": 400},
        "where_to_write": [
            {"label": "Telegram ↗", "type": "tg", "url": "https://t.me/Profklin_klining"},
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/profklin_samara"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт profklin88.ru — классный дизайн на Тильде, но блок «Узнайте стоимость уборки» не считает цену, а просто просит телефон.\n"
            "Не предлагаю менять сайт — собрал точно в вашем синем стиле (с такими же округлыми кнопками) и по вашему прайсу (генеральная 280 ₽/м², после ремонта 300 ₽/м², окна 600 ₽, диваны 3 500–5 500 ₽) встраиваемый виджет-калькулятор:\n"
            "{url}\n\n"
            "Вставляется в блок T123 на Тильде за 1 минуту — клиент сразу видит предварительную вилку, что входит в тариф, и отправляет готовую заявку вам в Telegram.\n"
            "Без плашки «демо» + с панелью смены цен — разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "mrchistyula-ekb",
        "priority": "Виджет химчистки · Золото + тёмный текст",
        "name": "Чистюля",
        "city": "Екатеринбург",
        "site_note": "mrchistyula.ru — только FAQ и оценка по фото, активные TG/WA/VK",
        "theme": "light",
        "radiusPreset": "medium",
        "color": "#f5aa0a",
        "defaultMode": "dry",
        "phone": "+7 (982) 661-57-96",
        "whatsapp": "79826615796",
        "telegram": "mrchistyula96",
        "vk": "mrchistyula",
        "minOrder": 2000,
        "prices": {"regular": 90, "regular_min": 2500, "general": 160, "general_min": 4000, "post_repair": 200, "post_repair_min": 5000, "windows": 450},
        "dry": {"sofa2": 1500, "sofa3": 2200, "sofa_corner": 3000, "armchair": 800, "chair": 250, "mattress1": 1500, "mattress2": 2200, "carpet": 250},
        "where_to_write": [
            {"label": "Telegram ↗", "type": "tg", "url": "https://t.me/mrchistyula96"},
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79826615796"},
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/mrchistyula"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт mrchistyula.ru — увидел, что в блоке «Сколько стоит химчистка?» нет живого калькулятора, только цены «от» и просьба прислать фото.\n"
            "Собрал точно в вашем жёлто-золотом стиле (с контрастным чёрным текстом, как у вас на сайте) и прямо по вашим ценам (диваны от 1 500 ₽, матрасы от 1 500 ₽, стулья 250 ₽, ковры 250 ₽/м²) встраиваемый виджет:\n"
            "{url}\n\n"
            "Вставляется на mrchistyula.ru за 2 минуты — клиент сам набирает мебель, видит вилку и отправляет готовый заказ вам в Telegram/WhatsApp (а фото пятен докидывает в чат).\n"
            "Без плашки «демо» + с панелью смены цен — разово 2 500 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "colibri-kzn",
        "priority": "Кнопка «Рассчитать» не считает!",
        "name": "Колибри Клининг",
        "city": "Казань",
        "site_note": "colibri-cleaning-kzn.ru — кнопка «Рассчитать по акции» открывает пустую форму телефона",
        "theme": "light",
        "radiusPreset": "pill",
        "color": "#ff6b4a",
        "defaultMode": "cleaning",
        "phone": "+7 (843) 212-63-86",
        "whatsapp": "79399005771",
        "telegram": "colibri_cleaning",
        "vk": "",
        "minOrder": 3500,
        "prices": {"regular": 60, "regular_min": 3500, "general": 120, "general_min": 3500, "post_repair": 140, "post_repair_min": 4200, "windows": 350},
        "dry": {"sofa2": 2000, "sofa3": 2800, "sofa_corner": 3600, "armchair": 800, "chair": 350, "mattress1": 1600, "mattress2": 2400, "carpet": 300},
        "where_to_write": [
            {"label": "Telegram ↗", "type": "tg", "url": "https://t.me/colibri_cleaning"},
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79399005771"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт colibri-cleaning-kzn.ru — увидел, что кнопка «Рассчитать по акции» открывает просто форму номера телефона, не показывая сам расчёт.\n"
            "Собрал в вашем кораллово-оранжевом стиле и прямо с вашими ценами с сайта (поддерживающая от 60 ₽/м², генеральная от 120 ₽/м², после ремонта 140 ₽/м², окна 350 ₽, мин. заказ 3 500 ₽) живой виджет-калькулятор:\n"
            "{url}\n\n"
            "Вставляется прямо на ваш сайт за 2 минуты — клиент сам считает квартиру и отправляет вам в Telegram/WhatsApp готовую заявку.\n"
            "Уберу плашку «демо» и дам панель управления ценами. Разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "justclean-nsk",
        "priority": "Тёмная тема! Marquiz с ошибкой JS",
        "name": "JustClean",
        "city": "Новосибирск",
        "site_note": "justclean54.ru — тёмный сайт, Marquiz без цены и с JS-ошибкой при загрузке!",
        "theme": "dark",
        "radiusPreset": "pill",
        "color": "#8b5cf6",
        "defaultMode": "cleaning",
        "phone": "+7 (923) 788-10-92",
        "whatsapp": "79237881092",
        "telegram": "",
        "vk": "",
        "minOrder": 3000,
        "prices": {"regular": 90, "regular_min": 2500, "general": 160, "general_min": 4200, "post_repair": 200, "post_repair_min": 5200, "windows": 450},
        "dry": {"sofa2": 2200, "sofa3": 2900, "sofa_corner": 3900, "armchair": 950, "chair": 350, "mattress1": 1800, "mattress2": 2800, "carpet": 350},
        "where_to_write": [
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79237881092"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт justclean54.ru — очень стильный тёмный дизайн, но квиз Marquiz в блоке «Узнайте стоимость» не показывает цену (плюс сейчас там проскакивает ошибка скрипта и за него нужно платить каждый месяц).\n"
            "Собрал специально в вашей тёмной теме с фиолетовыми акцентами и округлыми кнопками встраиваемый калькулятор, который сразу считает вилку и отправляет заявку вам в WhatsApp:\n"
            "{url}\n\n"
            "Вставляется в блок Тильды за 1 минуту, без ежемесячных подписок. Поставлю ваши точные цены, уберу плашку «демо» и дам панель смены прайса — разово 2 500 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "winclean-omsk",
        "priority": "3.4k в ВК · Химчистка Омск",
        "name": "WinClean",
        "city": "Омск",
        "site_note": "winclean-omsk.ru + vk.com/wincleanomsk (3.4к подп.) — химчистка, нет калькулятора",
        "theme": "light",
        "radiusPreset": "pill",
        "color": "#30a3e2",
        "defaultMode": "dry",
        "onlyDry": True,
        "tagline": "Выездная химчистка мягкой мебели и ковров",
        "phone": "+7 (962) 055-28-01",
        "whatsapp": "",
        "telegram": "",
        "vk": "wincleanomsk",
        "minOrder": 1500,
        "prices": {"regular": 80, "regular_min": 2000, "general": 140, "general_min": 3500, "post_repair": 180, "post_repair_min": 4500, "windows": 400},
        "dry": {"sofa2": 900, "sofa3": 1350, "sofa_corner": 1800, "armchair": 600, "chair": 150, "mattress1": 800, "mattress2": 1400, "carpet": 200},
        "where_to_write": [
            {"label": "ВК (3.4k) ↗", "type": "vk", "url": "https://vk.me/wincleanomsk"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт winclean-omsk.ru и группу ВК (3.4к подписчиков) — цены расписаны вкладками, но быстрого калькулятора нет.\n"
            "Собрал в вашем голубом цвете (#30a3e2) и прямо по вашему прайсу химчистки (2-м диван 900 ₽, 3-м 1 350 ₽, угловой 1 800 ₽, кресло 600 ₽, матрасы 800 / 1 400 ₽) готовый виджет:\n"
            "{url}\n\n"
            "Вставляется на winclean-omsk.ru за 2 минуты и крепится в меню группы ВК — клиент сам набирает мебель и отправляет готовую заявку вам в сообщения.\n"
            "Без плашки «демо» + панель смены цен — разово 2 000 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "cliningvlg-vlg",
        "priority": "Кнопка «Рассчитать» не открывает калькулятор!",
        "name": "КлинингМастер",
        "city": "Волгоград",
        "site_note": "clining-vlg.ru — кнопка «Рассчитать стоимость» не считает, активные TG и WA",
        "theme": "light",
        "radiusPreset": "pill",
        "color": "#43aaff",
        "defaultMode": "cleaning",
        "phone": "+7 (927) 510-19-37",
        "whatsapp": "79275101937",
        "telegram": "+79275101937",
        "vk": "",
        "minOrder": 2000,
        "prices": {"regular": 55, "regular_min": 2000, "general": 80, "general_min": 4100, "post_repair": 165, "post_repair_min": 9200, "windows": 315},
        "dry": {"sofa2": 1600, "sofa3": 2000, "sofa_corner": 2500, "armchair": 800, "chair": 300, "mattress1": 1500, "mattress2": 2200, "carpet": 180},
        "where_to_write": [
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79275101937"},
            {"label": "Telegram ↗", "type": "tg", "url": "https://t.me/+79275101937"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт clining-vlg.ru (Волгоград) — заметил, что на карточках есть кнопки «Рассчитать стоимость», но самого онлайн-калькулятора нет (только форма заявки).\n"
            "Собрал в вашем голубом стиле (pill-кнопки) и по вашим ценам с сайта (поддерживающая от 55 ₽/м², генеральная от 80 ₽/м², диваны 1 600 / 2 000 / 2 500 ₽, окна от 315 ₽) готовый виджет:\n"
            "{url}\n\n"
            "Вставляется прямо на clining-vlg.ru за 2 минуты — клиент сам считает заказ и отправляет готовую заявку вам в WhatsApp или Telegram.\n"
            "Без плашки «демо» + панель смены цен — разово 2 500 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "olga-vlg",
        "priority": "Бордовый стиль · Волгоград",
        "name": "Клининг «Ольга»",
        "city": "Волгоград",
        "site_note": "olga-clining34.ru — статичные карточки «от 60 ₽/м²», бордовый дизайн (Ольга Чухнина)",
        "theme": "light",
        "radiusPreset": "pill",
        "color": "#631d35",
        "defaultMode": "cleaning",
        "phone": "+7 (917) 335-63-60",
        "whatsapp": "79173356360",
        "telegram": "",
        "vk": "olga_klining_vlg",
        "minOrder": 2500,
        "prices": {"regular": 60, "regular_min": 2500, "general": 120, "general_min": 4000, "post_repair": 160, "post_repair_min": 5000, "windows": 300},
        "dry": {"sofa2": 1800, "sofa3": 2400, "sofa_corner": 3200, "armchair": 800, "chair": 300, "mattress1": 1500, "mattress2": 2200, "carpet": 200},
        "where_to_write": [
            {"label": "WhatsApp (Ольга) ↗", "type": "wa", "url": "https://wa.me/79173356360"},
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/olga_klining_vlg"}
        ],
        "pitch": (
            "Ольга, здравствуйте! Посмотрел ваш сайт olga-clining34.ru — красивый бордовый стиль, но на сайте только цены «от 60 ₽/м²» без калькулятора.\n"
            "Собрал точно в вашем фирменном бордовом цвете (#631d35, с округлыми кнопками) и по вашим ценам (уборка от 60 ₽/м², окна от 300 ₽, ковры от 200 ₽/м²) готовый встраиваемый виджет:\n"
            "{url}\n\n"
            "Вставляется на olga-clining34.ru за 2 минуты и крепится в ВК — клиент сам считает стоимость и отправляет готовую заявку вам в WhatsApp.\n"
            "Без плашки «демо» + панель смены цен — разово 2 000 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "avrora-omsk",
        "priority": "Строгий жёлтый стиль · Омск",
        "name": "Аврора-Клининг",
        "city": "Омск",
        "site_note": "клининг-омск.рф — статичная таблица прайса, строгие углы + жёлтый #f9dc3e",
        "theme": "light",
        "radiusPreset": "sharp",
        "color": "#f9dc3e",
        "defaultMode": "cleaning",
        "phone": "+7 (913) 615-50-15",
        "whatsapp": "",
        "telegram": "",
        "vk": "avroracleaning55",
        "minOrder": 4000,
        "prices": {"regular": 80, "regular_min": 4000, "general": 120, "general_min": 5500, "post_repair": 160, "post_repair_min": 6000, "windows": 500},
        "dry": {"sofa2": 1800, "sofa3": 2400, "sofa_corner": 3400, "armchair": 900, "chair": 300, "mattress1": 1500, "mattress2": 2500, "carpet": 200},
        "where_to_write": [
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/avroracleaning55"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт клининг-омск.рф — увидел подробный прайс-лист, но быстрого калькулятора на странице нет.\n"
            "Собрал точно в вашем фирменном жёлтом стиле со строгими углами (и контрастным чёрным текстом, как на вашем сайте) и по вашим ценам (генеральная от 5 500 ₽, послестроительная от 6 000 ₽, окна 500 ₽, матрасы 1 500 / 2 500 ₽) готовый виджет:\n"
            "{url}\n\n"
            "Вставляется на сайт за 2 минуты и крепится в вашу группу ВК — клиент сам считает заказ и отправляет готовую заявку.\n"
            "Без плашки «демо» + панель смены цен — разово 2 500 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "megacleaning-krd",
        "priority": "Виджет · Статичные таблицы",
        "name": "MegaCleaning",
        "city": "Краснодар",
        "site_note": "megacleaning.su — только статичные таблицы 20–100 м², активный TG/VK/WA",
        "theme": "light",
        "radiusPreset": "medium",
        "color": "#673ab7",
        "defaultMode": "cleaning",
        "phone": "+7 (938) 555-77-25",
        "whatsapp": "79385557725",
        "telegram": "megacleaning_krd",
        "vk": "megacleaning_krd",
        "minOrder": 3500,
        "prices": {"regular": 100, "regular_min": 3500, "general": 150, "general_min": 6000, "post_repair": 180, "post_repair_min": 6000, "windows": 450},
        "dry": {"sofa2": 2500, "sofa3": 3500, "sofa_corner": 4200, "armchair": 1000, "chair": 350, "mattress1": 1800, "mattress2": 2800, "carpet": 350},
        "where_to_write": [
            {"label": "Telegram ↗", "type": "tg", "url": "https://t.me/megacleaning_krd"},
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/megacleaning_krd"},
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79385557725"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт megacleaning.su — увидел, что расценки показаны таблицами, а онлайн-калькулятора на сайте нет.\n"
            "Собрал в вашем фирменном фиолетовом стиле и прямо с вашими ценами с сайта (поддерживающая от 100 ₽/м², генеральная от 150 ₽/м², после ремонта от 180 ₽/м², окна 450 ₽, мин. заказ 3 500 ₽) готовый встраиваемый виджет:\n"
            "{url}\n\n"
            "Вставляется прямо на megacleaning.su за 2 минуты — клиент сам набирает площадь и допы, а вам в Telegram/WhatsApp сразу приходит структурированная заявка.\n"
            "Без плашки «демо» + панель смены цен — разово 2 500 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "sbcleaning-krd",
        "priority": "WordPress · Строгие углы + #0066ff",
        "name": "SB Cleaning",
        "city": "Краснодар",
        "site_note": "sbcleaning.ru — длинные статичные таблицы цен, нет калькулятора",
        "theme": "light",
        "radiusPreset": "sharp",
        "color": "#0066ff",
        "defaultMode": "cleaning",
        "phone": "+7 (995) 263-15-73",
        "whatsapp": "79952631573",
        "telegram": "+79952631573",
        "vk": "sbcleaning",
        "minOrder": 3000,
        "prices": {"regular": 100, "regular_min": 2800, "general": 180, "general_min": 4500, "post_repair": 200, "post_repair_min": 5500, "windows": 550},
        "dry": {"sofa2": 2500, "sofa3": 3500, "sofa_corner": 4000, "armchair": 1000, "chair": 350, "mattress1": 1800, "mattress2": 2800, "carpet": 350},
        "where_to_write": [
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79952631573"},
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/sbcleaning"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт sbcleaning.ru — увидел, что под первым экраном идут длинные таблицы с ценами, а живого калькулятора нет.\n"
            "Собрал точно в вашем синем стиле (со строгими углами, как на вашем сайте) и прямо с вашими ценами (100/180/200 ₽/м², окна 550 ₽, диваны 2 500 / 3 500 / 4 000 ₽) готовый виджет для WordPress:\n"
            "{url}\n\n"
            "Вставляется в Elementor за 2 минуты — клиент сам считает квартиру и химчистку, а вам в WhatsApp падает готовая заявка.\n"
            "Уберу плашку «демо» и дам панель смены цен на вашем хостинге. Разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "cleantime-krd",
        "priority": "Нет цен и калькулятора на сайте",
        "name": "CleanTime 911",
        "city": "Краснодар",
        "site_note": "cleantime911.ru — только статичные формы заказа без расчёта, активный TG",
        "theme": "light",
        "radiusPreset": "medium",
        "color": "#ff6c03",
        "defaultMode": "cleaning",
        "phone": "+7 (988) 666-79-11",
        "whatsapp": "79886667911",
        "telegram": "cleantime_911",
        "vk": "",
        "minOrder": 3000,
        "prices": {"regular": 95, "regular_min": 2800, "general": 165, "general_min": 4500, "post_repair": 200, "post_repair_min": 5500, "windows": 450},
        "dry": {"sofa2": 2200, "sofa3": 3000, "sofa_corner": 4000, "armchair": 950, "chair": 350, "mattress1": 1800, "mattress2": 2800, "carpet": 350},
        "where_to_write": [
            {"label": "Telegram ↗", "type": "tg", "url": "https://t.me/cleantime_911"},
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79886667911"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт cleantime911.ru — увидел, что сейчас клиент может только оставить форму звонка и вообще не видит ориентировочную стоимость.\n"
            "Собрал в вашем фирменном оранжевом стиле готовый встраиваемый виджет-калькулятор уборки и химчистки:\n"
            "{url}\n\n"
            "Вставляется прямо на cleantime911.ru за 2 минуты — клиент за 20 секунд сам прикидывает предварительную вилку и отправляет готовый заказ вам в Telegram или WhatsApp.\n"
            "Поставлю ваши точные цены, уберу плашку «демо» и дам панель управления прайсом. Разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "uyutny-smr",
        "priority": "Виджет · Статичная форма без цены",
        "name": "Уютный клининг",
        "city": "Самара",
        "site_note": "fresh-clean.pro — мятный сайт, 3-польная форма без расчёта, цены 70/190/190 ₽/м²",
        "theme": "light",
        "radiusPreset": "medium",
        "color": "#038776",
        "defaultMode": "cleaning",
        "phone": "+7 (902) 321-77-79",
        "whatsapp": "79023217779",
        "telegram": "+79023217779",
        "vk": "",
        "minOrder": 2500,
        "prices": {"regular": 70, "regular_min": 2500, "general": 190, "general_min": 4500, "post_repair": 190, "post_repair_min": 5000, "windows": 500},
        "dry": {"sofa2": 2000, "sofa3": 2800, "sofa_corner": 3600, "armchair": 800, "chair": 350, "mattress1": 1600, "mattress2": 2500, "carpet": 150},
        "where_to_write": [
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79023217779"},
            {"label": "Telegram ↗", "type": "tg", "url": "https://t.me/+79023217779"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт fresh-clean.pro — очень приятный мятный дизайн, но сейчас на странице только обычная форма заявки без калькулятора.\n"
            "Собрал точно в вашем бирюзовом цвете и по вашим ценам с сайта (поддерживающая от 70 ₽/м², генеральная и после ремонта от 190 ₽/м², окна от 500 ₽) встраиваемый виджет:\n"
            "{url}\n\n"
            "Вставляется на fresh-clean.pro за 2 минуты — клиент сам набирает параметры и отправляет вам в WhatsApp готовую карточку заказа.\n"
            "Без плашки «демо» + с панелью смены цен — разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "muslim-kzn",
        "priority": "WordPress · Только обратный звонок",
        "name": "Muslim Cleaning",
        "city": "Казань",
        "site_note": "muslim-cleaning.ru — зелёный сайт, только формы «имя + телефон», цены от 2500/3900/6000 ₽",
        "theme": "light",
        "radiusPreset": "medium",
        "color": "#39b54a",
        "defaultMode": "cleaning",
        "phone": "+7 (917) 258-70-77",
        "whatsapp": "79172587077",
        "telegram": "+79172587077",
        "vk": "",
        "minOrder": 2500,
        "prices": {"regular": 75, "regular_min": 2500, "general": 135, "general_min": 3900, "post_repair": 180, "post_repair_min": 6000, "windows": 300},
        "dry": {"sofa2": 2500, "sofa3": 3200, "sofa_corner": 4000, "armchair": 900, "chair": 300, "mattress1": 1800, "mattress2": 2600, "carpet": 300},
        "where_to_write": [
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79172587077"},
            {"label": "Telegram ↗", "type": "tg", "url": "https://t.me/+79172587077"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт muslim-cleaning.ru — понравился блок «Что входит в уборку», но онлайн-калькулятора цены на странице нет.\n"
            "Собрал точно в вашем фирменном зелёном цвете и с вашими ценами с сайта (поддерживающая от 2 500 ₽, генеральная от 3 900 ₽, послестроительная от 6 000 ₽, окна от 300 ₽) готовый виджет:\n"
            "{url}\n\n"
            "Вставляется прямо на muslim-cleaning.ru за 2 минуты — клиент сам считает квартиру и химчистку, а вам в WhatsApp приходит готовый расчёт.\n"
            "Без плашки «демо» + с панелью смены цен — разово 2 500 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "vip-ekb",
        "priority": "Платят за Marquiz без цены",
        "name": "Вип Клининг",
        "city": "Екатеринбург",
        "site_note": "vipcln.ru — стоит платный Marquiz (не показывает цену), активные TG и WA",
        "theme": "light",
        "radiusPreset": "medium",
        "color": "#06b6d4",
        "defaultMode": "cleaning",
        "phone": "+7 (904) 178-00-22",
        "whatsapp": "79041780022",
        "telegram": "vip_cln",
        "vk": "",
        "minOrder": 3000,
        "prices": {"regular": 90, "regular_min": 2500, "general": 160, "general_min": 4200, "post_repair": 210, "post_repair_min": 5200, "windows": 450},
        "dry": {"sofa2": 2200, "sofa3": 2900, "sofa_corner": 3900, "armchair": 950, "chair": 350, "mattress1": 1800, "mattress2": 2800, "carpet": 350},
        "where_to_write": [
            {"label": "Telegram ↗", "type": "tg", "url": "https://t.me/vip_cln"},
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79041780022"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт vipcln.ru — увидел, что сейчас вместо калькулятора стоит квиз Marquiz (он просит телефон, не показывая вилку, и требует ежемесячной оплаты).\n"
            "Собрал в вашем бирюзовом цвете готовый встраиваемый калькулятор, который сразу считает предварительную вилку и отправляет заявку вам в Telegram или WhatsApp — вообще без подписок:\n"
            "{url}\n\n"
            "Вставляется прямо на vipcln.ru за 2 минуты. Поставлю ваши точные цены, уберу плашку «демо» и дам панель управления прайсом. Разово 2 500 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "chistiydom-vk-nsk",
        "priority": "ВК без калькулятора (Senler)",
        "name": "Чистый Дом НСК",
        "city": "Новосибирск",
        "site_note": "vk.com/chistiydom_novosibirsk — только Senler и карточки услуг",
        "theme": "light",
        "radiusPreset": "medium",
        "color": "#10b981",
        "defaultMode": "cleaning",
        "phone": "+7 (923) 745-80-08",
        "whatsapp": "79237458008",
        "telegram": "",
        "vk": "chistiydom_novosibirsk",
        "minOrder": 3000,
        "prices": {"regular": 90, "regular_min": 3000, "general": 165, "general_min": 7500, "post_repair": 200, "post_repair_min": 8000, "windows": 450},
        "dry": {"sofa2": 2500, "sofa3": 3500, "sofa_corner": 4500, "armchair": 1000, "chair": 400, "mattress1": 2000, "mattress2": 3000, "carpet": 350},
        "where_to_write": [
            {"label": "WhatsApp ↗", "type": "wa", "url": "https://wa.me/79237458008"},
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/chistiydom_novosibirsk"}
        ],
        "pitch": (
            "Здравствуйте! Увидел вашу группу «Чистый Дом Новосибирск» во ВКонтакте.\n"
            "Собрал в вашем фирменном зелёном цвете и по вашим ценам (поддерживающая от 3 000 ₽, генеральная от 7 500 ₽, после ремонта от 8 000 ₽) готовый виджет-калькулятор:\n"
            "{url}\n\n"
            "Можно поставить в меню группы ВК и встроить на ваш сайт — клиент сам выбирает м² и допы, а вам в WhatsApp/ВК приходит уже готовая карточка заказа.\n"
            "Без плашки «демо» + с панелью смены цен — разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "kliningpro-msk",
        "priority": "Москва · Квиз не показывает цену",
        "name": "Клининг-Про",
        "city": "Москва",
        "site_note": "klining-pro.ru — статичные таблицы + квиз без показа цены, бирюзовый #0fa8ae",
        "theme": "light",
        "radiusPreset": "sharp",
        "color": "#0fa8ae",
        "defaultMode": "cleaning",
        "phone": "+7 (499) 322-18-89",
        "whatsapp": "",
        "telegram": "+79164865877",
        "vk": "",
        "minOrder": 2000,
        "prices": {"regular": 55, "regular_min": 2000, "general": 100, "general_min": 4000, "post_repair": 120, "post_repair_min": 5000, "windows": 350},
        "dry": {"sofa2": 1000, "sofa3": 1500, "sofa_corner": 2000, "armchair": 600, "chair": 250, "mattress1": 1200, "mattress2": 1800, "carpet": 250},
        "where_to_write": [
            {"label": "Telegram ↗", "type": "tg", "url": "https://t.me/+79164865877"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт klining-pro.ru — увидел, что расчёт стоимости сейчас отправляет заявку менеджеру без показа предварительной вилки.\n"
            "Собрал точно в вашем бирюзовом цвете (#0fa8ae, строгие углы) и с вашими ценами с /price/ (поддерживающая от 2 000 ₽, генеральная от 4 000 ₽, после ремонта от 5 000 ₽, диваны от 1 000 ₽, окна от 350 ₽) живой виджет-калькулятор:\n"
            "{url}\n\n"
            "Вставляется прямо на klining-pro.ru за 2 минуты — клиент сам считает объект и отправляет готовую заявку вам в Telegram.\n"
            "Без плашки «демо» + панель смены цен — разово 3 000 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "moidodyr-smr",
        "priority": "Старый сайт · Строгие углы + красный",
        "name": "МОЙДОДЫР",
        "city": "Самара",
        "site_note": "moidodir63.ru — статичные карточки «от 80 ₽/м²», окна 250 ₽, ковры 200 ₽/м²",
        "theme": "light",
        "radiusPreset": "sharp",
        "color": "#dc2626",
        "defaultMode": "cleaning",
        "phone": "+7 (927) 260-64-79",
        "whatsapp": "",
        "telegram": "",
        "vk": "moidodir63ru",
        "minOrder": 2500,
        "prices": {"regular": 80, "regular_min": 2200, "general": 140, "general_min": 3600, "post_repair": 180, "post_repair_min": 4500, "windows": 250},
        "dry": {"sofa2": 1800, "sofa3": 2500, "sofa_corner": 3400, "armchair": 800, "chair": 300, "mattress1": 1500, "mattress2": 2200, "carpet": 200},
        "where_to_write": [
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/moidodir63ru"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт moidodir63.ru — увидел, что цены указаны только «от 80 ₽/м²» без калькулятора.\n"
            "Собрал в вашем красном стиле и с вашими ценами (уборка от 80 ₽/м², окна от 250 ₽, ковры от 200 ₽/м²) готовый виджет-калькулятор, который встраивается на ваш сайт и в группу ВК:\n"
            "{url}\n\n"
            "Клиент сам считает заказ за 20 секунд, а вам сразу приходит готовый расчёт. Уберу плашку «демо», подгоню весь прайс и дам панель смены цен. Разово 2 000 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "mirklining-perm",
        "priority": "Пермь · WordPress без калькулятора",
        "name": "Мир клининга",
        "city": "Пермь",
        "site_note": "klining-m.ru — статичные таблицы, тёмно-зелёный #24581b, активный TG @mklining (Сергей Романов)",
        "theme": "light",
        "radiusPreset": "pill",
        "color": "#24581b",
        "defaultMode": "cleaning",
        "phone": "+7 (995) 546-46-39",
        "whatsapp": "",
        "telegram": "mklining",
        "vk": "",
        "minOrder": 3000,
        "prices": {"regular": 80, "regular_min": 3000, "general": 130, "general_min": 4000, "post_repair": 130, "post_repair_min": 4500, "windows": 400},
        "dry": {"sofa2": 2500, "sofa3": 3500, "sofa_corner": 3500, "armchair": 900, "chair": 350, "mattress1": 1800, "mattress2": 2600, "carpet": 300},
        "where_to_write": [
            {"label": "Telegram @mklining ↗", "type": "tg", "url": "https://t.me/mklining"}
        ],
        "pitch": (
            "Сергей, здравствуйте! Посмотрел ваш сайт klining-m.ru (Пермь) — подробные таблицы на WordPress, но онлайн-калькулятора на странице нет.\n"
            "Собрал точно в вашем фирменном тёмно-зелёном цвете (#24581b, pill-кнопки) и с вашими ценами с сайта (генеральная от 130 ₽/м², диваны 2 500–3 500 ₽, окна от 400 ₽, мин. выезд 3 000 ₽) готовый виджет:\n"
            "{url}\n\n"
            "Вставляется прямо на klining-m.ru за 2 минуты — клиент сам считает объект и отправляет готовый заказ вам в Telegram @mklining.\n"
            "Без плашки «демо» + панель смены цен на вашем хостинге — разово 2 500 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "chistayauborka-perm",
        "priority": "Пермь · Статичная матрица цен",
        "name": "Чистая Уборка",
        "city": "Пермь",
        "site_note": "chistaya-uborka.ru — статичная таблица по м², цвет #4a7968 (Игорь Радаев)",
        "theme": "light",
        "radiusPreset": "medium",
        "color": "#4a7968",
        "defaultMode": "cleaning",
        "phone": "+7 (902) 649-40-01",
        "whatsapp": "79026494001",
        "telegram": "",
        "vk": "radaeffperm",
        "minOrder": 2000,
        "prices": {"regular": 45, "regular_min": 1500, "general": 100, "general_min": 3200, "post_repair": 100, "post_repair_min": 2400, "windows": 400},
        "dry": {"sofa2": 4000, "sofa3": 5000, "sofa_corner": 5000, "armchair": 1000, "chair": 350, "mattress1": 1800, "mattress2": 2600, "carpet": 300},
        "where_to_write": [
            {"label": "WhatsApp (Игорь) ↗", "type": "wa", "url": "https://wa.me/79026494001"},
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/radaeffperm"}
        ],
        "pitch": (
            "Игорь, здравствуйте! Посмотрел ваш сайт chistaya-uborka.ru (Пермь) — увидел статичную таблицу по площадям, а живого калькулятора с допами и химчисткой нет.\n"
            "Собрал в вашем фирменном зелёном цвете (#4a7968) и с вашими ценами с сайта (генеральная 100 ₽/м², после ремонта 100 ₽/м², окна 400 ₽, диваны 4 000–5 000 ₽) готовый встраиваемый виджет:\n"
            "{url}\n\n"
            "Вставляется на chistaya-uborka.ru за 2 минуты — клиент сам набирает площадь, окна и диван, и отправляет вам в WhatsApp готовую заявку.\n"
            "Без плашки «демо» + панель смены цен — разово 2 000 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "widget",
        "slug": "chistulya-perm",
        "priority": "Пермь · Tilda форма не считает цену",
        "name": "ЧистЮля Пермь",
        "city": "Пермь",
        "site_note": "чистюляпермь.рф (Tilda) — кнопка «Рассчитать стоимость» просто шлёт заявку без расчёта",
        "theme": "light",
        "radiusPreset": "medium",
        "color": "#f0899f",
        "defaultMode": "cleaning",
        "phone": "+7 (919) 715-25-34",
        "whatsapp": "",
        "telegram": "",
        "vk": "chistulya.perm",
        "minOrder": 2800,
        "prices": {"regular": 80, "regular_min": 2800, "general": 180, "general_min": 10000, "post_repair": 200, "post_repair_min": 10000, "windows": 450},
        "dry": {"sofa2": 3000, "sofa3": 3800, "sofa_corner": 4800, "armchair": 1000, "chair": 350, "mattress1": 1800, "mattress2": 2800, "carpet": 350},
        "where_to_write": [
            {"label": "ВК ↗", "type": "vk", "url": "https://vk.me/chistulya.perm"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт чистюляпермь.рф на Тильде — увидел, что блок «Рассчитать стоимость уборки» со слайдером комнат не показывает цену, а просто отправляет телефон менеджеру.\n"
            "Собрал в вашем кораллово-розовом стиле и с вашими ценами (регулярная от 2 800 ₽, генеральная и после ремонта от 10 000 ₽, химчистка от 3 000 ₽) живой виджет для Тильды:\n"
            "{url}\n\n"
            "Вставляется в блок T123 за 1 минуту и крепится в вашу группу ВК — клиент сразу видит вилку и отправляет готовую заявку.\n"
            "Без плашки «демо» + панель смены цен — разово 2 500 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    }
]


def main():
    base_cfg = json.loads(BASE_CONFIG.read_text(encoding="utf-8"))
    CLIENTS_DIR.mkdir(parents=True, exist_ok=True)

    valid_slugs = {"demo"} | {l["slug"] for l in VERIFIED_LEADS}
    for f in CLIENTS_DIR.glob("*.json"):
        if f.name == "index.json":
            continue
        if f.stem not in valid_slugs:
            f.unlink()

    (CLIENTS_DIR / "demo.json").write_text(
        json.dumps(base_cfg, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    registry = [{"slug": "demo", "brandName": "ЧистоПро Клининг", "city": "Москва"}]
    rows_html = []

    hot_count = sum(1 for l in VERIFIED_LEADS if l["group"] == "hot")
    widget_count = len(VERIFIED_LEADS) - hot_count

    for idx, lead in enumerate(VERIFIED_LEADS, 1):
        cfg = copy.deepcopy(base_cfg)
        cfg["slug"] = lead["slug"]
        cfg["isDemo"] = True
        cfg["layout"] = lead.get("layout", "widget")
        cfg["theme"] = lead["theme"]
        cfg["radiusPreset"] = lead["radiusPreset"]
        cfg["defaultMode"] = lead["defaultMode"]
        cfg["onlyDry"] = bool(lead.get("onlyDry", False))
        if lead.get("tagline"):
            cfg["tagline"] = lead["tagline"]
        cfg["brandName"] = lead["name"]
        cfg["city"] = lead["city"]
        cfg["accentColor"] = lead["color"]
        cfg["phone"] = lead["phone"]
        cfg["whatsapp"] = lead["whatsapp"]
        cfg["telegram"] = lead["telegram"]
        cfg["vk"] = lead["vk"]
        cfg["minOrder"] = lead["minOrder"]

        for t in cfg["cleaning"]["types"]:
            if t["id"] == "regular":
                t["pricePerSqm"] = lead["prices"]["regular"]
                t["minBase"] = lead["prices"]["regular_min"]
            elif t["id"] == "general":
                t["pricePerSqm"] = lead["prices"]["general"]
                t["minBase"] = lead["prices"]["general_min"]
            elif t["id"] == "post_repair":
                t["pricePerSqm"] = lead["prices"]["post_repair"]
                t["minBase"] = lead["prices"]["post_repair_min"]

        for c in cfg["cleaning"]["counters"]:
            if c["id"] == "windows":
                c["price"] = lead["prices"]["windows"]

        for d in cfg["dryCleaning"]["items"]:
            if d["id"] in lead["dry"]:
                d["price"] = lead["dry"][d["id"]]

        if not lead.get("customConfig"):
            (CLIENTS_DIR / f"{lead['slug']}.json").write_text(
                json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8"
            )
        registry.append({"slug": lead["slug"], "brandName": lead["name"], "city": lead["city"]})

        demo_url = f"{BASE_URL}?c={lead['slug']}"
        pitch_text = lead["pitch"].format(url=demo_url)
        pitch_attr = html.escape(pitch_text, quote=True)

        contact_btns = []
        for ch in lead["where_to_write"]:
            url = ch["url"]
            if ch["type"] == "wa":
                url = f"{url}?text={urllib.parse.quote(pitch_text)}"
                cls = "btn-wa"
            elif ch["type"] == "tg":
                url = f"{url}?text={urllib.parse.quote(pitch_text)}"
                cls = "btn-tg"
            else:
                cls = "btn-vk"
            contact_btns.append(
                f'<a class="btn {cls}" href="{url}" target="_blank" rel="noopener" '
                f'onclick="autoCopyIfVk(this, \'{ch["type"]}\')" data-text="{pitch_attr}">{html.escape(ch["label"])}</a>'
            )

        prio_cls = "prio-hot" if lead["group"] == "hot" else "prio-web"
        rows_html.append(f"""
        <tr data-slug="{lead['slug']}" data-group="{lead['group']}">
          <td><strong>{idx}</strong></td>
          <td>
            <div class="name">
              <span class="swatch" style="background:{lead['color']}"></span>
              {html.escape(lead['name'])}
              <span class="prio {prio_cls}">{html.escape(lead['priority'])}</span>
            </div>
            <div class="sub">{html.escape(lead['city'])} • {html.escape(lead['site_note'])}</div>
          </td>
          <td>
            <div class="actions">
              {''.join(contact_btns)}
              <button class="btn btn-copy" data-text="{pitch_attr}" onclick="copyPitch(this)">Копировать текст</button>
              <a class="btn btn-link" href="{demo_url}" target="_blank" rel="noopener">Демо ↗</a>
            </div>
          </td>
          <td>
            <select class="status-sel" onchange="saveStatus('{lead['slug']}', this.value)">
              <option value="new">Не отправлено</option>
              <option value="sent">Отправлено</option>
              <option value="reply">Ответили!</option>
              <option value="paid">Оплатили 💰</option>
              <option value="no">Отказ</option>
            </select>
          </td>
        </tr>
        """)

    (CLIENTS_DIR / "index.json").write_text(json.dumps(registry, ensure_ascii=False, indent=2), encoding="utf-8")

    page = f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8" />
  <title>Снайперская панель — {len(VERIFIED_LEADS)} проверенных компаний</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f1f5f9; color: #0f172a; margin: 0; padding: 24px; }}
    .wrap {{ max-width: 1280px; margin: 0 auto; }}
    .head {{ background: #0f172a; color: #fff; border-radius: 16px; padding: 20px 24px; margin-bottom: 16px; }}
    .head h1 {{ margin: 0 0 6px; font-size: 21px; }}
    .head p {{ margin: 0; color: #cbd5e1; font-size: 13.5px; line-height: 1.5; }}
    .stats {{ display: flex; gap: 10px; margin-top: 12px; flex-wrap: wrap; align-items: center; }}
    .stat {{ background: rgba(255,255,255,0.12); padding: 6px 12px; border-radius: 999px; font-size: 13px; font-weight: 600; }}
    .cheatsheet {{ background: #fff; border: 1px solid #cbd5e1; border-radius: 14px; padding: 14px 18px; margin-bottom: 16px; }}
    .cheatsheet summary {{ cursor: pointer; font-weight: 700; font-size: 14px; color: #0f172a; }}
    .cheat-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; margin-top: 12px; font-size: 13px; color: #334155; }}
    .cheat-box {{ background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 10px; padding: 11px 13px; }}
    .cheat-box strong {{ display: block; color: #0f172a; margin-bottom: 4px; }}
    .filters {{ display: flex; gap: 8px; margin-bottom: 14px; flex-wrap: wrap; }}
    .f-btn {{ padding: 8px 14px; border-radius: 999px; border: 1.5px solid #cbd5e1; background: #fff; font-weight: 700; font-size: 13px; cursor: pointer; font-family: inherit; }}
    .f-btn.active {{ background: #0f172a; color: #fff; border-color: #0f172a; }}
    table {{ width: 100%; border-collapse: collapse; background: #fff; border-radius: 16px; overflow: hidden; box-shadow: 0 6px 24px rgba(15,23,42,.06); }}
    th, td {{ padding: 13px 14px; border-bottom: 1px solid #e2e8f0; text-align: left; vertical-align: middle; }}
    th {{ background: #f8fafc; font-size: 11.5px; text-transform: uppercase; color: #64748b; letter-spacing: .04em; }}
    .name {{ font-weight: 700; font-size: 14.5px; display: flex; align-items: center; gap: 7px; flex-wrap: wrap; }}
    .swatch {{ width: 12px; height: 12px; border-radius: 50%; display: inline-block; flex-shrink: 0; border: 1px solid rgba(0,0,0,0.15); }}
    .prio {{ font-size: 10.5px; font-weight: 700; padding: 2px 8px; border-radius: 999px; }}
    .prio-hot {{ background: #fee2e2; color: #b91c1c; }}
    .prio-web {{ background: #e0f2fe; color: #0369a1; }}
    .sub {{ font-size: 12px; color: #475569; margin-top: 4px; max-width: 470px; }}
    .actions {{ display: flex; gap: 6px; flex-wrap: wrap; }}
    .btn {{ display: inline-block; padding: 7px 10px; border-radius: 8px; font-size: 12px; font-weight: 700; text-decoration: none; border: 0; cursor: pointer; font-family: inherit; }}
    .btn-tg {{ background: #0284c7; color: #fff; }}
    .btn-wa {{ background: #16a34a; color: #fff; }}
    .btn-vk {{ background: #0077ff; color: #fff; }}
    .btn-copy {{ background: #334155; color: #fff; }}
    .btn-link {{ background: #e2e8f0; color: #0f172a; }}
    .status-sel {{ padding: 7px 9px; border-radius: 8px; border: 1.5px solid #cbd5e1; font-size: 12.5px; font-weight: 600; }}
    tr.is-sent {{ background: #f8fafc; }}
    tr.is-reply {{ background: #fef9c3; }}
    tr.is-paid {{ background: #dcfce7; }}
    tr.hidden-row {{ display: none; }}
    .toast {{ position: fixed; bottom: 24px; left: 50%; transform: translateX(-50%); background: #0f172a; color: #fff; padding: 10px 18px; border-radius: 999px; font-size: 13px; font-weight: 600; opacity: 0; pointer-events: none; transition: opacity .2s; }}
    .toast.show {{ opacity: 1; }}
    @media (max-width: 800px) {{ .cheat-grid {{ grid-template-columns: 1fr; }} }}
  </style>
</head>
<body>
<div class="wrap">
  <div class="head">
    <h1>Снайперская панель — {len(VERIFIED_LEADS)} ПРОВЕРЕННЫХ компаний (13 городов РФ)</h1>
    <p>Каждая проверена в браузере: НЕТ калькулятора, в демо стоят их реальные цвета, тема, скругления и цены.<br/>
    <b>№1–7 (красный бейдж)</b> — нет сайта ИЛИ сломан `/calc` / `/tseny` (начинай с них!). При клике на «ВК» текст копируется в буфер сам → просто Ctrl+V.</p>
    <div class="stats">
      <span class="stat" id="stSent">Отправлено: 0 / {len(VERIFIED_LEADS)}</span>
      <span class="stat" id="stReply">Ответили: 0</span>
      <span class="stat" id="stPaid">Оплатили: 0</span>
    </div>
  </div>

  <details class="cheatsheet">
    <summary>📖 Шпаргалка ответов на вопросы клиентов (где сервер, как менять цены, если говорят «дорого»)</summary>
    <div class="cheat-grid">
      <div class="cheat-box">
        <strong>«Где будет хостинг / сервер? Надо платить каждый месяц?»</strong>
        Если у них уже есть свой PHP-хостинг (WordPress/обычный сайт) — кладётся в папку <code>/calc/</code> прямо туда (0 ₽ доплат). Если Tilda или только ВК — размещаем бесплатно на GitHub Pages (0 ₽/мес, открывается в РФ без VPN) + цены меняются через Google Таблицу, либо на Timeweb/Beget за ~200 ₽/мес с <code>admin.php</code>.
      </div>
      <div class="cheat-box">
        <strong>«Как я потом сам цены поменяю?»</strong>
        Два способа без кода: либо через панель <code>/admin.php</code> с паролем прямо на их хостинге, либо правят цифры с телефона в Google Таблице — у всех клиентов цены обновляются автоматически.
      </div>
      <div class="cheat-box">
        <strong>«У нас точную цену можно назвать только по фото!»</strong>
        Поэтому в калькуляторе показана именно предварительная вилка + честная подпись, что итог фиксируется до начала работ, а фото пятен клиент докидывает прямо в чат. Это отсекает 80% пустой переписки.
      </div>
      <div class="cheat-box">
        <strong>«Дорого / подумаю» (дожим на первую оплату!)</strong>
        «Давайте первому клиенту в вашем городе поставлю за 1 500 ₽ вместо 2 500 ₽ за честный отзыв. Оплата только после проверки на вашем телефоне — один заказ с него окупит это в 4 раза».
      </div>
    </div>
  </details>

  <div class="filters">
    <button class="f-btn active" onclick="setFilter('all', this)">Все ({len(VERIFIED_LEADS)})</button>
    <button class="f-btn" onclick="setFilter('hot', this)">🔥 Огонь: нет сайта / сломан ({hot_count})</button>
    <button class="f-btn" onclick="setFilter('widget', this)">🧩 Виджет на сайт ({widget_count})</button>
    <button class="f-btn" onclick="setFilter('new', this)">Только неотправленные</button>
  </div>

  <table>
    <thead>
      <tr>
        <th>#</th>
        <th>Компания (цвет + реальная боль сайта/ВК)</th>
        <th>Куда писать (проверенные каналы)</th>
        <th>Статус</th>
      </tr>
    </thead>
    <tbody>
      {''.join(rows_html)}
    </tbody>
  </table>
</div>
<div class="toast" id="toast"></div>
<script>
  const KEY = 'cleaning_outreach_verified_v5';
  const saved = JSON.parse(localStorage.getItem(KEY) || '{{}}');
  let activeFilter = 'all';

  function showToast(msg) {{
    const t = document.getElementById('toast');
    t.textContent = msg;
    t.classList.add('show');
    setTimeout(() => t.classList.remove('show'), 2500);
  }}

  function setFilter(f, btn) {{
    activeFilter = f;
    document.querySelectorAll('.f-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    refreshStats();
  }}

  function refreshStats() {{
    let sent = 0, reply = 0, paid = 0;
    document.querySelectorAll('tbody tr').forEach(tr => {{
      const slug = tr.dataset.slug;
      const grp = tr.dataset.group;
      const val = saved[slug] || 'new';
      const hide = (activeFilter === 'hot' && grp !== 'hot')
        || (activeFilter === 'widget' && grp !== 'widget')
        || (activeFilter === 'new' && val !== 'new');
      tr.className = 'is-' + val + (hide ? ' hidden-row' : '');
      const sel = tr.querySelector('.status-sel');
      if (sel) sel.value = val;
      if (val === 'sent' || val === 'reply' || val === 'paid' || val === 'no') sent++;
      if (val === 'reply') reply++;
      if (val === 'paid') paid++;
    }});
    document.getElementById('stSent').textContent = 'Отправлено: ' + sent + ' / {len(VERIFIED_LEADS)}';
    document.getElementById('stReply').textContent = 'Ответили: ' + reply;
    document.getElementById('stPaid').textContent = 'Оплатили: ' + paid;
  }}

  function saveStatus(slug, val) {{
    saved[slug] = val;
    localStorage.setItem(KEY, JSON.stringify(saved));
    refreshStats();
  }}

  async function copyPitch(btn) {{
    await navigator.clipboard.writeText(btn.getAttribute('data-text'));
    showToast('Текст скопирован в буфер!');
  }}

  async function autoCopyIfVk(el, type) {{
    if (type === 'vk') {{
      try {{
        await navigator.clipboard.writeText(el.getAttribute('data-text'));
        showToast('Текст скопирован — просто вставь (Ctrl+V) в чат ВК!');
      }} catch (e) {{}}
    }}
  }}

  refreshStats();
</script>
</body>
</html>
"""
    out_dir = ROOT / "exports"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "outreach.html").write_text(page, encoding="utf-8")
    print(f"Готово! Собраны {len(VERIFIED_LEADS)} проверенных демо и панель: {out_dir / 'outreach.html'}")

    # Перезаписываем панель живыми человеческими текстами (чтобы не вернулись роботизированные)
    try:
        import human_outreach
        human_outreach.main()
    except Exception as exc:
        print(f"ВНИМАНИЕ: не удалось применить живые тексты: {exc}")


if __name__ == "__main__":
    main()
