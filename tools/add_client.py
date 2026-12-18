#!/usr/bin/env python3
"""
Быстрый генератор персональных демо-калькуляторов для клининговых компаний.

Пример запуска:
  python tools/add_client.py --slug clean-spb --name "Чистый Питер" --city "Санкт-Петербург" \
    --phone "+7 (921) 555-12-34" --whatsapp "79215551234" --telegram "clean_spb" --color "#2563eb"
"""

import argparse
import copy
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_CONFIG = ROOT / "config.json"
CLIENTS_DIR = ROOT / "clients"
INDEX_FILE = CLIENTS_DIR / "index.json"

DEFAULT_BASE_URL = "https://iishehrhejdjdjdbgd-collab.github.io/cleaning-calc/"


def slugify_safe(text: str) -> str:
    translit = {
        "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e",
        "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
        "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
        "ф": "f", "х": "h", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "sch",
        "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya"
    }
    res = "".join(translit.get(ch, ch) for ch in text.lower())
    res = re.sub(r"[^a-z0-9]+", "-", res).strip("-")
    return res or "client"


def main():
    parser = argparse.ArgumentParser(description="Создать персональное демо для клининговой компании")
    parser.add_argument("--name", required=True, help="Название компании")
    parser.add_argument("--city", required=True, help="Город")
    parser.add_argument("--slug", default="", help="URL-идентификатор (если пусто — сгенерируется)")
    parser.add_argument("--phone", default="", help="Телефон, например +7 (999) 000-00-00")
    parser.add_argument("--whatsapp", default="", help="Номер WhatsApp (цифры, например 79990000000)")
    parser.add_argument("--telegram", default="", help="Telegram username без @")
    parser.add_argument("--vk", default="", help="Ссылка или логин ВК")
    parser.add_argument("--color", default="#0d9488", help="Фирменный цвет hex, например #2563eb")
    parser.add_argument("--promo", default="Свободные окна до Нового года — расчёт за 20 секунд", help="Текст промо-плашки")
    parser.add_argument("--regular-sqm", type=int, default=None, help="Цена за м² поддерживающей")
    parser.add_argument("--general-sqm", type=int, default=None, help="Цена за м² генеральной")
    parser.add_argument("--repair-sqm", type=int, default=None, help="Цена за м² после ремонта")
    parser.add_argument("--min-order", type=int, default=None, help="Минимальный заказ (₽)")
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL, help="Базовый URL GitHub Pages")
    args = parser.parse_args()

    slug = args.slug.strip() or slugify_safe(f"{args.name}-{args.city}")
    slug = re.sub(r"[^a-zA-Z0-9_-]", "", slug)

    cfg = copy.deepcopy(json.loads(BASE_CONFIG.read_text(encoding="utf-8")))
    cfg["slug"] = slug
    cfg["isDemo"] = True
    cfg["brandName"] = args.name.strip()
    cfg["city"] = args.city.strip()
    cfg["accentColor"] = args.color.strip()
    cfg["promoText"] = args.promo.strip()
    cfg["phone"] = args.phone.strip()

    wa_digits = re.sub(r"\D+", "", args.whatsapp or args.phone)
    if wa_digits.startswith("8") and len(wa_digits) == 11:
        wa_digits = "7" + wa_digits[1:]
    cfg["whatsapp"] = wa_digits
    cfg["telegram"] = args.telegram.strip().lstrip("@")
    cfg["vk"] = args.vk.strip()

    if args.min_order is not None:
        cfg["minOrder"] = args.min_order
    for t in cfg["cleaning"]["types"]:
        if t["id"] == "regular" and args.regular_sqm is not None:
            t["pricePerSqm"] = args.regular_sqm
        elif t["id"] == "general" and args.general_sqm is not None:
            t["pricePerSqm"] = args.general_sqm
        elif t["id"] == "post_repair" and args.repair_sqm is not None:
            t["pricePerSqm"] = args.repair_sqm

    CLIENTS_DIR.mkdir(parents=True, exist_ok=True)
    out_file = CLIENTS_DIR / f"{slug}.json"
    out_file.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")

    # Update index
    registry = []
    if INDEX_FILE.exists():
        try:
            registry = json.loads(INDEX_FILE.read_text(encoding="utf-8"))
        except Exception:
            registry = []
    registry = [r for r in registry if r.get("slug") != slug]
    registry.append({"slug": slug, "brandName": cfg["brandName"], "city": cfg["city"]})
    INDEX_FILE.write_text(json.dumps(registry, ensure_ascii=False, indent=2), encoding="utf-8")

    base = args.base_url.rstrip("/") + "/"
    demo_url = f"{base}?c={slug}"

    print("=" * 64)
    print(f"ГОТОВО: {out_file}")
    print(f"ДЕМО-ССЫЛКА: {demo_url}")
    print("=" * 64)
    print("\n--- ГОТОВОЕ СООБЩЕНИЕ В WHATSAPP / TELEGRAM / ВК / АВИТО ---\n")
    print(
        f"Здравствуйте! Нашёл «{cfg['brandName']}» ({cfg['city']}).\n"
        f"Видел, что у клиентов много типовых вопросов «сколько стоит уборка / химчистка?» — "
        f"собрал для вас готовый пример онлайн-калькулятора с вашими контактами:\n"
        f"{demo_url}\n\n"
        f"Клиент сам выбирает м², тип уборки, окна/диван — и получает предварительную вилку цены, "
        f"а вам в чат приходит уже готовая карточка заявки.\n\n"
        f"Его можно:\n"
        f"1) Встроить на ваш сайт за 1 минуту (поднимает конверсию с рекламы)\n"
        f"2) Кидать ссылкой в автоответе Авито / ВК / WhatsApp вместо ручного расчёта\n\n"
        f"Если формат заходит — поставлю ваши точные цены, уберу плашку «демо» и подключу панель "
        f"редактирования цен за 1 час. Разовая оплата 3 000 ₽ (без подписок, оплата после проверки).\n"
        f"Глянете 30 секунд с телефона?"
    )
    print("\n" + "=" * 64)


if __name__ == "__main__":
    main()
