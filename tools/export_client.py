#!/usr/bin/env python3
"""
Сборка готового коммерческого ZIP-пакета для покупателя (без демо-плашки, с уникальным паролем admin.php).

Пример запуска:
  python tools/export_client.py clean-spb
"""

import argparse
import hashlib
import json
import secrets
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLIENTS_DIR = ROOT / "clients"
EXPORTS_DIR = ROOT / "exports"


def main():
    parser = argparse.ArgumentParser(description="Собрать ZIP-архив готового калькулятора для передачи клиенту")
    parser.add_argument("slug", help="slug клиента из папки clients/<slug>.json")
    parser.add_argument("--password", default="", help="Свой пароль для admin.php (если пусто — сгенерируется)")
    args = parser.parse_args()

    client_file = CLIENTS_DIR / f"{args.slug}.json"
    if not client_file.exists():
        raise SystemExit(f"Файл не найден: {client_file}")

    cfg = json.loads(client_file.read_text(encoding="utf-8"))
    cfg["isDemo"] = False

    password = args.password.strip() or secrets.token_urlsafe(8)
    pw_hash = hashlib.sha256(password.encode("utf-8")).hexdigest()

    admin_php = (ROOT / "admin.php").read_text(encoding="utf-8").replace("__ADMIN_HASH_PLACEHOLDER__", pw_hash)

    embed_code = (
        '<!-- Вставьте этот код в HTML-блок на вашем сайте (Tilda / WordPress / Bitrix) -->\n'
        '<iframe id="cleaning-calc-frame" src="https://ВАШ-ДОМЕН.RU/calc/index.html?embed=1" '
        'style="width:100%;min-height:920px;border:0;border-radius:16px;" loading="lazy"></iframe>\n'
        '<script>\n'
        'window.addEventListener("message", function (e) {\n'
        '  if (e.data && e.data.type === "cleaning-calc-height") {\n'
        '    var f = document.getElementById("cleaning-calc-frame");\n'
        '    if (f) f.style.height = (e.data.height + 24) + "px";\n'
        '  }\n'
        '});\n'
        '</script>\n'
    )

    readme = f"""КАЛЬКУЛЯТОР УБОРКИ И ХИМЧИСТКИ — «{cfg['brandName']}»
============================================================

1. УСТАНОВКА НА ВАШ ХОСТИНГ (Timeweb, Beget, Reg.ru, SpaceWeb и любой PHP-хостинг)
   - Создайте на хостинге папку, например /calc/
   - Загрузите туда все файлы из архива:
     index.html, styles.css, app.js, config.json, admin.php
   - Готово! Калькулятор откроется по адресу: https://ваш-домен.ru/calc/

2. КАК МЕНЯТЬ ЦЕНЫ И КОНТАКТЫ (без программиста)
   Способ А — Через панель управления на вашем хостинге:
   - Откройте: https://ваш-домен.ru/calc/admin.php
   - Пароль администратора: {password}
   - Измените любые цены/контакты и нажмите «Сохранить» — цены сразу обновятся у всех клиентов.

   Способ Б — Через Google Таблицу (если сайт без PHP, например Tilda / GitHub Pages):
   - Импортируйте файл GOOGLE_SHEETS_TEMPLATE.csv в Google Таблицы.
   - Нажмите: Файл -> Поделиться -> Опубликовать в интернете -> формат CSV -> скопируйте ссылку.
   - Вставьте ссылку в поле "googleSheetCsvUrl" файла config.json.

3. ВСТРАИВАНИЕ НА СУЩЕСТВУЮЩИЙ САЙТ (Tilda, WordPress, HTML)
   - Возьмите код из файла embed-code.txt (или прямо внизу панели admin.php).
   - Вставьте в HTML-блок на странице — высота подстраивается автоматически.

4. ИСПОЛЬЗОВАНИЕ БЕЗ САЙТА (Авито, 2ГИС, Яндекс.Карты, ВК, WhatsApp)
   - Просто отправляйте клиентам прямую ссылку https://ваш-домен.ru/calc/
   - Клиент сам соберёт расчёт, а вам придёт готовая карточка заявки в мессенджер.
"""

    EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
    zip_path = EXPORTS_DIR / f"{args.slug}_ready.zip"

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(ROOT / "index.html", "index.html")
        zf.write(ROOT / "styles.css", "styles.css")
        zf.write(ROOT / "app.js", "app.js")
        if (ROOT / "assets" / "hero-interior.jpg").exists():
            zf.write(ROOT / "assets" / "hero-interior.jpg", "assets/hero-interior.jpg")
        if (ROOT / "assets" / "lenis.min.js").exists():
            zf.write(ROOT / "assets" / "lenis.min.js", "assets/lenis.min.js")
        zf.writestr("config.json", json.dumps(cfg, ensure_ascii=False, indent=2))
        zf.writestr("admin.php", admin_php)
        zf.write(ROOT / "GOOGLE_SHEETS_TEMPLATE.csv", "GOOGLE_SHEETS_TEMPLATE.csv")
        zf.writestr("embed-code.txt", embed_code)
        zf.writestr("ИНСТРУКЦИЯ.txt", readme)

    print("=" * 60)
    print(f"ПАКЕТ ДЛЯ ПОКУПАТЕЛЯ СОБРАН: {zip_path}")
    print(f"ПАРОЛЬ ДЛЯ admin.php:        {password}")
    print("=" * 60)


if __name__ == "__main__":
    main()
