#!/usr/bin/env python3
"""
Генерирует 8 ПРОВЕРЕННЫХ В БРАУЗЕРЕ персональных демо с:
- их РЕАЛЬНЫМ фирменным цветом с сайта/ВК
- их РЕАЛЬНЫМИ ценами с сайта/ВК
- их РЕАЛЬНЫМИ рабочими каналами связи (Telegram / VK / WhatsApp)
- снайперским персональным текстом (упоминающим конкретно их сайт/ВК и их прайс!)

Создаёт чистую локальную панель рассылки exports/outreach.html.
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
    {
        "slug": "olimp-nn",
        "priority": "ТОП-1 · Нет сайта (только ВК)",
        "name": "Олимп Клининг",
        "city": "Нижний Новгород",
        "site_note": "Только группа ВК, прайс текстом в обсуждении, считают вручную 15 мин",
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
            {"label": "Написать в ВК (vk.me) ↗", "type": "vk", "url": "https://vk.me/clean_olimp_52"}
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
        "slug": "profklin-smr",
        "priority": "ТОП-2 · Tilda без расчёта цены",
        "name": "ПРОФКЛИН",
        "city": "Самара",
        "site_note": "profklin88.ru (Tilda) — форма «Узнайте стоимость» не считает цену, только собирает телефон",
        "color": "#2b7297",
        "defaultMode": "cleaning",
        "phone": "+7 (917) 101-89-89",
        "whatsapp": "",
        "telegram": "Profklin_klining",
        "vk": "profklin_samara",
        "minOrder": 3500,
        "prices": {"regular": 130, "regular_min": 4500, "general": 280, "general_min": 6500, "post_repair": 300, "post_repair_min": 7500, "windows": 600},
        "dry": {"sofa2": 3500, "sofa3": 4500, "sofa_corner": 5500, "armchair": 1200, "chair": 450, "mattress1": 2200, "mattress2": 3200, "carpet": 400},
        "where_to_write": [
            {"label": "Написать в Telegram ↗", "type": "tg", "url": "https://t.me/Profklin_klining"},
            {"label": "Написать в ВК (vk.me) ↗", "type": "vk", "url": "https://vk.me/profklin_samara"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт profklin88.ru — хороший дизайн на Тильде, но блок «Узнайте стоимость уборки» не считает цену, а просто просит телефон (многие закрывают страницу, когда не видят хотя бы вилку).\n"
            "Не предлагаю менять сайт — собрал в вашем синем цвете и прямо по вашему прайсу (генеральная 280 ₽/м², после ремонта 300 ₽/м², окна 600 ₽, диваны от 3 500 ₽) готовый виджет-калькулятор:\n"
            "{url}\n\n"
            "Он вставляется прямо в HTML-блок Тильды (T123) за 1 минуту — клиент сразу видит предварительную вилку и отправляет готовую заявку вам в Telegram.\n"
            "Уберу плашку «демо», донастрою все позиции и отдам панель смены цен. Разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "slug": "mrchistyula-ekb",
        "priority": "ТОП-3 · Химчистка, статичный прайс",
        "name": "Чистюля",
        "city": "Екатеринбург",
        "site_note": "mrchistyula.ru — только статичный FAQ и оценка по фото, активные TG/WA/VK",
        "color": "#d97706",
        "defaultMode": "dry",
        "phone": "+7 (982) 661-57-96",
        "whatsapp": "79826615796",
        "telegram": "mrchistyula96",
        "vk": "mrchistyula",
        "minOrder": 2000,
        "prices": {"regular": 90, "regular_min": 2500, "general": 160, "general_min": 4000, "post_repair": 200, "post_repair_min": 5000, "windows": 450},
        "dry": {"sofa2": 1500, "sofa3": 2200, "sofa_corner": 3000, "armchair": 800, "chair": 250, "mattress1": 1500, "mattress2": 2200, "carpet": 250},
        "where_to_write": [
            {"label": "Написать в Telegram ↗", "type": "tg", "url": "https://t.me/mrchistyula96"},
            {"label": "Написать в WhatsApp ↗", "type": "wa", "url": "https://wa.me/79826615796"},
            {"label": "Написать в ВК (vk.me) ↗", "type": "vk", "url": "https://vk.me/mrchistyula"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт mrchistyula.ru — увидел, что у вас сильный упор на выездную химчистку, но онлайн-калькулятора на странице нет (только общие цены «от»).\n"
            "Собрал в вашем фирменном жёлто-янтарном стиле и прямо по вашим ценам (диваны от 1 500 ₽, матрасы от 1 500 ₽, стулья 250 ₽, ковры 250 ₽/м²) готовый встраиваемый виджет:\n"
            "{url}\n\n"
            "Вставляется прямо на mrchistyula.ru за 2 минуты (плюс можно кидать ссылкой в чаты) — клиент сам набирает мебель, видит вилку и отправляет готовый заказ вам в Telegram/WhatsApp (а фото пятен докидывает прямо в чат).\n"
            "Без плашки «демо» + с панелью смены цен — разово 2 500 ₽ (оплата только после проверки).\n\n"
            "Посмотрите 30 секунд с телефона?"
        )
    },
    {
        "slug": "sbcleaning-krd",
        "priority": "ТОП-4 · WordPress, статичная таблица",
        "name": "SB Cleaning",
        "city": "Краснодар",
        "site_note": "sbcleaning.ru (WordPress) — статичный прайс-таблица без калькулятора, активные WA/TG/VK",
        "color": "#0066ff",
        "defaultMode": "cleaning",
        "phone": "+7 (995) 263-15-73",
        "whatsapp": "79952631573",
        "telegram": "",
        "vk": "sbcleaning",
        "minOrder": 3000,
        "prices": {"regular": 100, "regular_min": 2800, "general": 180, "general_min": 4500, "post_repair": 200, "post_repair_min": 5500, "windows": 550},
        "dry": {"sofa2": 2500, "sofa3": 3500, "sofa_corner": 4000, "armchair": 1000, "chair": 350, "mattress1": 1800, "mattress2": 2800, "carpet": 350},
        "where_to_write": [
            {"label": "Написать в WhatsApp ↗", "type": "wa", "url": "https://wa.me/79952631573"},
            {"label": "Написать в ВК (vk.me) ↗", "type": "vk", "url": "https://vk.me/sbcleaning"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт sbcleaning.ru — увидел, что прайс выложен таблицами, а быстрого калькулятора на сайте нет.\n"
            "Собрал в вашем синем стиле и прямо с вашими ценами с сайта (поддерживающая 100 ₽/м², генеральная 180 ₽/м², после ремонта 200 ₽/м², окна 550 ₽, диваны 2 500 / 3 500 / 4 000 ₽) готовый виджет:\n"
            "{url}\n\n"
            "Вставляется в WordPress/Elementor на ваш текущий сайт за 2 минуты — клиент сам считает квартиру и химчистку, а вам в WhatsApp падает готовая заявка.\n"
            "Уберу плашку «демо» и дам панель, чтобы сами меняли цены прямо на своём хостинге. Разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "slug": "2pcleaning-krd",
        "priority": "ТОП-5 · Активный ВК, считают в личке",
        "name": "2П Клининг",
        "city": "Краснодар",
        "site_note": "vk.com/2pcleaning — прайс в карточках товаров ВК, просят писать в личку для расчёта",
        "color": "#0e7490",
        "defaultMode": "cleaning",
        "phone": "+7 (989) 295-24-23",
        "whatsapp": "79892952423",
        "telegram": "",
        "vk": "2pcleaning",
        "minOrder": 5000,
        "prices": {"regular": 100, "regular_min": 3500, "general": 155, "general_min": 4900, "post_repair": 200, "post_repair_min": 6000, "windows": 450},
        "dry": {"sofa2": 2000, "sofa3": 3000, "sofa_corner": 4000, "armchair": 1000, "chair": 350, "mattress1": 1800, "mattress2": 2600, "carpet": 350},
        "where_to_write": [
            {"label": "Написать в WhatsApp ↗", "type": "wa", "url": "https://wa.me/79892952423"},
            {"label": "Написать в ВК (vk.me) ↗", "type": "vk", "url": "https://vk.me/2pcleaning"}
        ],
        "pitch": (
            "Здравствуйте! Увидел «2П Клининг» (Краснодар) во ВКонтакте — заметил, что для расчёта клиенты пишут вручную в сообщения.\n"
            "Собрал в вашем бирюзовом стиле и по вашим ценам (генеральная от 4 900 ₽, диваны 2 000 / 3 000 / 4 000 ₽, мин. заказ 5 000 ₽) готовый онлайн-калькулятор:\n"
            "{url}\n\n"
            "Можно встроить на 2pcleaning.ru за 2 минуты и закрепить кнопкой в группе ВК — клиент сам считает площадь и мебель, а вам сразу летит готовая карточка заявки в WhatsApp или ВК.\n"
            "Без плашки «демо» + с панелью смены цен — разово 2 500 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "slug": "chistiydom-vk-nsk",
        "priority": "ТОП-6 · Группа ВК без калькулятора",
        "name": "Чистый Дом НСК",
        "city": "Новосибирск",
        "site_note": "vk.com/chistiydom_novosibirsk — только Senler-подписка и карточки услуг",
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
            {"label": "Написать в WhatsApp ↗", "type": "wa", "url": "https://wa.me/79237458008"},
            {"label": "Написать в ВК (vk.me) ↗", "type": "vk", "url": "https://vk.me/chistiydom_novosibirsk"}
        ],
        "pitch": (
            "Здравствуйте! Увидел вашу группу «Чистый Дом Новосибирск» во ВКонтакте.\n"
            "Собрал в вашем фирменном зелёном цвете и по вашим ценам (поддерживающая от 3 000 ₽, генеральная от 7 500 ₽, после ремонта от 8 000 ₽) готовый виджет-калькулятор:\n"
            "{url}\n\n"
            "Можно поставить в меню группы ВК и встроить на ваш сайт — клиент сам выбирает м² и допы, а вам в WhatsApp/ВК приходит уже готовая карточка заказа без лишней переписки.\n"
            "Без плашки «демо» + с панелью смены цен — разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    },
    {
        "slug": "vip-ekb",
        "priority": "ТОП-7 · Платят за Marquiz без цены",
        "name": "Вип Клининг",
        "city": "Екатеринбург",
        "site_note": "vipcln.ru — стоит платный Marquiz (не показывает цену!), активные TG и WA",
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
            {"label": "Написать в Telegram ↗", "type": "tg", "url": "https://t.me/vip_cln"},
            {"label": "Написать в WhatsApp ↗", "type": "wa", "url": "https://wa.me/79041780022"}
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
        "slug": "moidodyr-smr",
        "priority": "ТОП-8 · Старый сайт, статичный прайс",
        "name": "МОЙДОДЫР",
        "city": "Самара",
        "site_note": "moidodir63.ru — статичные карточки «от 80 ₽/м²», окна 250 ₽, ковры 200 ₽/м²",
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
            {"label": "Написать в ВК (vk.me) ↗", "type": "vk", "url": "https://vk.me/moidodir63ru"}
        ],
        "pitch": (
            "Здравствуйте! Посмотрел ваш сайт moidodir63.ru — увидел, что цены указаны только «от 80 ₽/м²» без калькулятора.\n"
            "Собрал в вашем красном стиле и с вашими ценами (уборка от 80 ₽/м², окна от 250 ₽, ковры от 200 ₽/м²) готовый виджет-калькулятор, который встраивается на ваш текущий сайт и в группу ВК:\n"
            "{url}\n\n"
            "Клиент сам считает заказ за 20 секунд, а вам сразу приходит готовый расчёт. Уберу плашку «демо», подгоню весь прайс и дам панель смены цен. Разово 2 000 ₽ (оплата после проверки).\n\n"
            "Глянете 30 секунд с телефона?"
        )
    }
]


def main():
    base_cfg = json.loads(BASE_CONFIG.read_text(encoding="utf-8"))
    CLIENTS_DIR.mkdir(parents=True, exist_ok=True)

    # Удаляем 3 мёртвых файла из предыдущего батча
    for dead in ["uborkansk54.json", "ekocleaning-krd.json", "chistodom-nsk.json"]:
        p = CLIENTS_DIR / dead
        if p.exists():
            p.unlink()

    registry = [{"slug": "demo", "brandName": "ЧистоПро Клининг", "city": "Москва"}]
    rows_html = []

    for idx, lead in enumerate(VERIFIED_LEADS, 1):
        cfg = copy.deepcopy(base_cfg)
        cfg["slug"] = lead["slug"]
        cfg["isDemo"] = True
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

        rows_html.append(f"""
        <tr data-slug="{lead['slug']}">
          <td><strong>{idx}</strong></td>
          <td>
            <div class="name">
              <span class="swatch" style="background:{lead['color']}"></span>
              {html.escape(lead['name'])}
              <span class="prio">{html.escape(lead['priority'])}</span>
            </div>
            <div class="sub">{html.escape(lead['city'])} • {html.escape(lead['site_note'])}</div>
          </td>
          <td>
            <div class="actions">
              {''.join(contact_btns)}
              <button class="btn btn-copy" data-text="{pitch_attr}" onclick="copyPitch(this)">Копировать текст</button>
              <a class="btn btn-link" href="{demo_url}" target="_blank" rel="noopener">Открыть их демо ↗</a>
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
  <title>Проверенная база — 8 горячих клининговых компаний</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f1f5f9; color: #0f172a; margin: 0; padding: 24px; }}
    .wrap {{ max-width: 1240px; margin: 0 auto; }}
    .head {{ background: #0f172a; color: #fff; border-radius: 16px; padding: 20px 24px; margin-bottom: 18px; }}
    .head h1 {{ margin: 0 0 6px; font-size: 21px; }}
    .head p {{ margin: 0; color: #cbd5e1; font-size: 13.5px; line-height: 1.5; }}
    .stats {{ display: flex; gap: 12px; margin-top: 12px; flex-wrap: wrap; }}
    .stat {{ background: rgba(255,255,255,0.12); padding: 6px 12px; border-radius: 999px; font-size: 13px; font-weight: 600; }}
    table {{ width: 100%; border-collapse: collapse; background: #fff; border-radius: 16px; overflow: hidden; box-shadow: 0 6px 24px rgba(15,23,42,.06); }}
    th, td {{ padding: 14px; border-bottom: 1px solid #e2e8f0; text-align: left; vertical-align: middle; }}
    th {{ background: #f8fafc; font-size: 11.5px; text-transform: uppercase; color: #64748b; letter-spacing: .04em; }}
    .name {{ font-weight: 700; font-size: 15px; display: flex; align-items: center; gap: 7px; flex-wrap: wrap; }}
    .swatch {{ width: 12px; height: 12px; border-radius: 50%; display: inline-block; flex-shrink: 0; }}
    .prio {{ font-size: 11px; font-weight: 700; background: #e0f2fe; color: #0369a1; padding: 2px 8px; border-radius: 999px; }}
    .sub {{ font-size: 12.5px; color: #475569; margin-top: 4px; max-width: 440px; }}
    .actions {{ display: flex; gap: 7px; flex-wrap: wrap; }}
    .btn {{ display: inline-block; padding: 8px 11px; border-radius: 8px; font-size: 12.5px; font-weight: 700; text-decoration: none; border: 0; cursor: pointer; font-family: inherit; }}
    .btn-tg {{ background: #0284c7; color: #fff; }}
    .btn-wa {{ background: #16a34a; color: #fff; }}
    .btn-vk {{ background: #0077ff; color: #fff; }}
    .btn-copy {{ background: #334155; color: #fff; }}
    .btn-link {{ background: #e2e8f0; color: #0f172a; }}
    .status-sel {{ padding: 7px 9px; border-radius: 8px; border: 1.5px solid #cbd5e1; font-size: 13px; font-weight: 600; }}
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
    <h1>Снайперская панель рассылки — 8 ПРОВЕРЕННЫХ компаний</h1>
    <p>Каждая компания проверена вручную в браузере: у всех НЕТ онлайн-калькулятора, в каждом демо уже стоят их РЕАЛЬНЫЕ цвета, РЕАЛЬНЫЕ цены с сайта и их настоящие кнопки связи.<br/>
    <b>Подсказка:</b> при клике на «Написать в ВК» текст автоматически копируется в буфер — в открывшемся чате ВК просто нажми Ctrl+V и Отправить!</p>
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
        <th>Компания (реальный цвет + боль сайта)</th>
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
  const KEY = 'cleaning_outreach_verified_v3';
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
    print(f"Готово! Обновлены 8 проверенных демо и панель: {out_dir / 'outreach.html'}")


if __name__ == "__main__":
    main()
