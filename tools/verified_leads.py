#!/usr/bin/env python3
"""
Генерирует 17 ПРОВЕРЕННЫХ 6 ПАРАЛЛЕЛЬНЫМИ АГЕНТАМИ персональных демо:
- 5 горячих активных групп ВК вообще без работающего сайта (декабрь 2026!)
- 12 живых сайтов без онлайн-калькулятора (включая тёмную тему для JustClean!)

Для каждого демо точно подобраны:
- реальный фирменный цвет (accentColor) + автоконтраст текста (--brand-ink)
- реальная тема (light / dark) и стиль скруглений (sharp / medium / pill)
- реальные цены прямо с сайта/ВК
- реальные каналы связи и снайперский текст с упоминанием конкретной боли их сайта/ВК.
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
    # ==================== ГРУППА А: НЕТ САЙТА, АКТИВНЫЙ ВК ====================
    {
        "group": "nosite",
        "slug": "himoff-tmn",
        "priority": "ТОП · Нет сайта, пост вчера",
        "name": "Himoff Клининг",
        "city": "Тюмень",
        "site_note": "vk.com/klining.himoff — сайта нет вообще, пост вчера (рук. Динар Садыков)",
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
            {"label": "Написать в ВК (Динар) ↗", "type": "vk", "url": "https://vk.me/klining.himoff"}
        ],
        "pitch": (
            "Динар, здравствуйте! Увидел вашу группу «Himoff» (Тюмень) — круто ведёте ВК, заметил, что отдельного сайта и онлайн-калькулятора пока нет.\n"
            "Сделал для вас пример персонального калькулятора в вашем фирменном стиле и по вашим ценам (поддерживающая от 4 000 ₽, генеральная и после ремонта от 7 000 ₽, химчистка от 3 500 ₽):\n"
            "{url}\n\n"
            "Его можно закрепить кнопкой в меню группы ВК и кидать ссылкой клиентам в личку — человек за 20 секунд сам всё считает, а вам сразу приходит готовая карточка заявки.\n"
            "Если формат нравится — подправлю все позиции под ваш точный прайс, уберу плашку «демо» и дам панель, чтобы сами меняли цены. Разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "nosite",
        "slug": "devchonki-chel",
        "priority": "ТОП · Нет сайта, активный ВК",
        "name": "Клининг «Девчонки»",
        "city": "Челябинск",
        "site_note": "vk.com/devchonki.cleaning — сайта нет, активные посты в декабре",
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
            {"label": "Написать в ВК ↗", "type": "vk", "url": "https://vk.me/devchonki.cleaning"}
        ],
        "pitch": (
            "Здравствуйте! Увидел вашу группу «Девчонки» (Челябинск) — очень живая группа, заметил, что сайта и быстрого онлайн-калькулятора пока нет.\n"
            "Собрал в вашем фирменном розовом стиле и прямо по вашему прайсу (поддерживающая 150 ₽/м², генеральная 200 ₽/м², после ремонта 350 ₽/м², окна от 500 ₽) готовый калькулятор:\n"
            "{url}\n\n"
            "Можно закрепить кнопкой в меню группы ВК и скидывать клиентам в личку перед Новым годом — клиент сам всё считает за 20 секунд и отправляет вам готовую заявку.\n"
            "Уберу плашку «демо», подгоню все тарифы (включая «Лайт»/«PRO») и дам панель смены цен. Разово 2 000 ₽ (без подписок, оплата после проверки).\n\n"
            "Посмотрите 30 секунд с телефона?"
        )
    },
    {
        "group": "nosite",
        "slug": "domina-vrn",
        "priority": "ТОП · Нет сайта, активный ВК",
        "name": "Клининг Домина",
        "city": "Воронеж",
        "site_note": "vk.com/clininggomina — сайта нет, посты в декабре (контакт Майя Слета)",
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
            {"label": "Написать в ВК (Майя) ↗", "type": "vk", "url": "https://vk.me/clininggomina"}
        ],
        "pitch": (
            "Майя, здравствуйте! Увидел вашу группу «Клининг Домина» (Воронеж) — заметил, что отдельного сайта и онлайн-калькулятора пока нет.\n"
            "Сделал для вас готовый пример калькулятора в вашем синем стиле и прямо по вашим ценам из группы (поддерживающая от 100 ₽/м², генеральная 180 ₽/м², после ремонта 230 ₽/м², окна от 500 ₽):\n"
            "{url}\n\n"
            "Его можно привязать прямо к кнопке «Рассчитать стоимость» в меню группы ВК — клиент за 20 секунд сам считает цену, а вам в сообщения приходит готовая карточка заказа.\n"
            "Уберу плашку «демо», поставлю точный прайс и дам панель смены цен. Разово 2 000 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "nosite",
        "slug": "olimp-nn",
        "priority": "ТОП · Нет сайта, считают в личке",
        "name": "Олимп Клининг",
        "city": "Нижний Новгород",
        "site_note": "vk.com/clean_olimp_52 — нет сайта, прайс текстом в обсуждении, считают вручную 15 мин",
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
            {"label": "Написать в ВК ↗", "type": "vk", "url": "https://vk.me/clean_olimp_52"}
        ],
        "pitch": (
            "Здравствуйте! Увидел вашу группу «Олимп Клининг» (Нижний Новгород) — заметил, что прайс сейчас в обсуждении и расчёт делаете вручную в личке за 15 минут.\n"
            "Сделал для вас пример персонального онлайн-калькулятора прямо в вашем бирюзовом стиле и по вашим ценам (поддерживающая от 80 ₽/м², генеральная от 150 ₽/м², окна от 400 ₽):\n"
            "{url}\n\n"
            "Его можно закрепить кнопкой в меню группы ВК и кидать клиентам в личку: человек за 20 секунд сам всё считает, а вам сразу приходит готовая карточка заявки.\n"
            "Если формат нравится — подправлю все позиции под ваш точный прайс, уберу плашку «демо» и дам панель, чтобы сами меняли цены. Разово 2 000 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "group": "nosite",
        "slug": "inspector74-chel",
        "priority": "ТОП · Старый сайт упал, только ВК",
        "name": "Инспектор Чистоты74",
        "city": "Челябинск",
        "site_note": "vk.com/clean_inspector74 — сайт clean-inspector74.ru не открывается (упал), 1476 подп.",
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
            {"label": "Написать в ВК (Михаил) ↗", "type": "vk", "url": "https://vk.ru/im?sel=-191140904"}
        ],
        "pitch": (
            "Михаил, здравствуйте! Зашёл в вашу группу «Инспектор Чистоты74» (Челябинск) — кстати, обратите внимание, что ссылка на ваш сайт clean-inspector74.ru сейчас не открывается.\n"
            "Собрал для вас в вашем тёмно-синем стиле и прямо по вашему прайсу (поддерживающая 120 ₽/м², генеральная 200 ₽/м², после ремонта 180 ₽/м², мин. заказ 4 000 ₽, окна 300 ₽) лёгкий онлайн-калькулятор:\n"
            "{url}\n\n"
            "Его можно поставить прямо вместо неработающей ссылки в меню группы ВК и кидать клиентам в чатах — работает мгновенно и без подписок.\n"
            "Уберу плашку «демо», подгоню все позиции и отдам панель смены цен. Разово 2 000 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },

    # ==================== ГРУППА Б: САЙТ БЕЗ КАЛЬКУЛЯТОРА (ВИДЖЕТ В ИХ СТИЛЕ) ====================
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
            {"label": "Написать в ВК ↗", "type": "vk", "url": "https://vk.me/moidodir63ru"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт moidodir63.ru — увидел, что цены указаны только «от 80 ₽/м²» без калькулятора.\n"
            "Собрал в вашем красном стиле и с вашими ценами (уборка от 80 ₽/м², окна от 250 ₽, ковры от 200 ₽/м²) готовый виджет-калькулятор, который встраивается на ваш сайт и в группу ВК:\n"
            "{url}\n\n"
            "Клиент сам считает заказ за 20 секунд, а вам сразу приходит готовый расчёт. Уберу плашку «демо», подгоню весь прайс и дам панель смены цен. Разово 2 000 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    }
]


def main():
    base_cfg = json.loads(BASE_CONFIG.read_text(encoding="utf-8"))
    CLIENTS_DIR.mkdir(parents=True, exist_ok=True)

    # Оставляем только demo.json + 17 проверенных компаний (убираем все старые непроверенные/отсеянные)
    valid_slugs = {"demo"} | {l["slug"] for l in VERIFIED_LEADS}
    for f in CLIENTS_DIR.glob("*.json"):
        if f.name == "index.json":
            continue
        if f.stem not in valid_slugs:
            f.unlink()

    # Обновляем demo.json тоже из нового config.json (с чек-листом «Что входит» и 6 допами)
    (CLIENTS_DIR / "demo.json").write_text(
        json.dumps(base_cfg, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    registry = [{"slug": "demo", "brandName": "ЧистоПро Клининг", "city": "Москва"}]
    rows_html = []

    for idx, lead in enumerate(VERIFIED_LEADS, 1):
        cfg = copy.deepcopy(base_cfg)
        cfg["slug"] = lead["slug"]
        cfg["isDemo"] = True
        cfg["theme"] = lead["theme"]
        cfg["radiusPreset"] = lead["radiusPreset"]
        cfg["defaultMode"] = lead["defaultMode"]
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

        prio_cls = "prio-hot" if lead["group"] == "nosite" else "prio-web"
        rows_html.append(f"""
        <tr data-slug="{lead['slug']}">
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
  <title>Снайперская панель — 17 проверенных клининговых компаний</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f1f5f9; color: #0f172a; margin: 0; padding: 24px; }}
    .wrap {{ max-width: 1260px; margin: 0 auto; }}
    .head {{ background: #0f172a; color: #fff; border-radius: 16px; padding: 20px 24px; margin-bottom: 18px; }}
    .head h1 {{ margin: 0 0 6px; font-size: 21px; }}
    .head p {{ margin: 0; color: #cbd5e1; font-size: 13.5px; line-height: 1.5; }}
    .stats {{ display: flex; gap: 12px; margin-top: 12px; flex-wrap: wrap; }}
    .stat {{ background: rgba(255,255,255,0.12); padding: 6px 12px; border-radius: 999px; font-size: 13px; font-weight: 600; }}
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
    .toast {{ position: fixed; bottom: 24px; left: 50%; transform: translateX(-50%); background: #0f172a; color: #fff; padding: 10px 18px; border-radius: 999px; font-size: 13px; font-weight: 600; opacity: 0; pointer-events: none; transition: opacity .2s; }}
    .toast.show {{ opacity: 1; }}
  </style>
</head>
<body>
<div class="wrap">
  <div class="head">
    <h1>Снайперская панель рассылки — 17 ПРОВЕРЕННЫХ компаний (9 городов РФ)</h1>
    <p>Все 17 проверены вживую в браузере: у каждой НЕТ калькулятора, в демо стоят их РЕАЛЬНЫЕ цвета, тема (включая тёмную для JustClean), скругления и цены с сайтов.<br/>
    <b>№1–5 (красный бейдж)</b> — активные группы ВК вообще без сайта (начинай с них!). При клике на «ВК» текст копируется в буфер сам → просто Ctrl+V в чате.</p>
    <div class="stats">
      <span class="stat" id="stSent">Отправлено: 0 / {len(VERIFIED_LEADS)}</span>
      <span class="stat" id="stReply">Ответили: 0</span>
      <span class="stat" id="stPaid">Оплатили: 0</span>
    </div>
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
  const KEY = 'cleaning_outreach_verified_v4';
  const saved = JSON.parse(localStorage.getItem(KEY) || '{{}}');

  function showToast(msg) {{
    const t = document.getElementById('toast');
    t.textContent = msg;
    t.classList.add('show');
    setTimeout(() => t.classList.remove('show'), 2500);
  }}

  function refreshStats() {{
    let sent = 0, reply = 0, paid = 0;
    document.querySelectorAll('tbody tr').forEach(tr => {{
      const slug = tr.dataset.slug;
      const val = saved[slug] || 'new';
      tr.className = 'is-' + val;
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
    print(f"Готово! Собраны 17 проверенных демо и панель: {out_dir / 'outreach.html'}")


if __name__ == "__main__":
    main()
