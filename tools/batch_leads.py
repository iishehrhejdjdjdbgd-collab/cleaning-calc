#!/usr/bin/env python3
"""
Генерирует пачку из 21 реальной региональной клининговой компании:
- 7 групп ВК / небольших бригад без полноценного сайта (приоритет №1!)
- 14 региональных фирм (заход через встраиваемый виджет на их текущий сайт)

И создаёт локальную панель рассылки exports/outreach.html (не попадает в git).
"""

import html
import subprocess
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "https://iishehrhejdjdjdbgd-collab.github.io/cleaning-calc/"

LEADS = [
    # === ПРИОРИТЕТ 1: Группы ВК / небольшие бригады (идеально под ссылку в меню ВК и личку) ===
    {"group": "vk", "slug": "olimp-nn", "name": "Олимп Клининг", "city": "Нижний Новгород", "phone": "+7 (996) 014-12-40", "wa": "79960141240", "vk": "clean_olimp_52", "site": "vk.com/clean_olimp_52", "color": "#2563eb"},
    {"group": "vk", "slug": "chistiydom-vk-nsk", "name": "Чистый Дом НСК", "city": "Новосибирск", "phone": "+7 (923) 745-80-08", "wa": "79237458008", "vk": "chistiydom_novosibirsk", "site": "vk.com/chistiydom_novosibirsk", "color": "#0d9488"},
    {"group": "vk", "slug": "azimut-nsk", "name": "Азимут Клининг", "city": "Новосибирск", "phone": "+7 (913) 913-52-98", "wa": "79139135298", "vk": "", "site": "vk.link (бригада)", "color": "#0284c7"},
    {"group": "vk", "slug": "uborkansk54", "name": "Уборка-НСК", "city": "Новосибирск", "phone": "+7 (983) 310-51-55", "wa": "79833105155", "vk": "uborkansk54", "site": "vk.com/uborkansk54", "color": "#059669"},
    {"group": "vk", "slug": "prostochisto-krd", "name": "Просто-Чисто", "city": "Краснодар", "phone": "+7 (938) 485-55-50", "wa": "79384855550", "vk": "uborkakrasnodara", "site": "vk.com/uborkakrasnodara", "color": "#0d9488"},
    {"group": "vk", "slug": "ekocleaning-krd", "name": "ЭКО Клининг", "city": "Краснодар", "phone": "+7 (938) 509-68-08", "wa": "79385096808", "vk": "cleaningeko", "site": "vk.com/cleaningeko", "color": "#16a34a"},
    {"group": "vk", "slug": "2pcleaning-krd", "name": "2П Клининг", "city": "Краснодар", "phone": "+7 (989) 295-24-23", "wa": "79892952423", "vk": "2pcleaning", "site": "vk.com/2pcleaning", "color": "#2563eb"},
    {"group": "vk", "slug": "chistart-kzn", "name": "ЧистАРТ", "city": "Казань", "phone": "+7 (908) 333-77-88", "wa": "79083337788", "vk": "", "site": "vk.ru (Казань)", "color": "#7c3aed"},

    # === ПРИОРИТЕТ 2: Региональные фирмы с сайтом (продаём НЕ замену сайта, а ВСТРАИВАЕМЫЙ ВИДЖЕТ!) ===
    {"group": "widget", "slug": "vip-ekb", "name": "Вип Клининг", "city": "Екатеринбург", "phone": "+7 (904) 178-00-22", "wa": "79041780022", "vk": "", "site": "vipcln.ru", "color": "#0284c7"},
    {"group": "widget", "slug": "chistyulya-ekb", "name": "Чистюля", "city": "Екатеринбург", "phone": "+7 (982) 661-57-96", "wa": "79826615796", "vk": "", "site": "mrchistyula.ru", "color": "#0d9488"},
    {"group": "widget", "slug": "chistodom-nsk", "name": "Чистодом", "city": "Новосибирск", "phone": "+7 (913) 985-04-45", "wa": "79139850445", "vk": "", "site": "chistonsk.ru", "color": "#2563eb"},
    {"group": "widget", "slug": "standart-nsk", "name": "Стандарт Чистоты", "city": "Новосибирск", "phone": "+7 (906) 906-02-88", "wa": "79069060288", "vk": "", "site": "чистота54.рф", "color": "#059669"},
    {"group": "widget", "slug": "justclean-nsk", "name": "JustClean", "city": "Новосибирск", "phone": "+7 (923) 788-10-92", "wa": "79237881092", "vk": "", "site": "justclean54.ru", "color": "#0891b2"},
    {"group": "widget", "slug": "megacleaning-krd", "name": "MegaCleaning", "city": "Краснодар", "phone": "+7 (938) 555-77-25", "wa": "79385557725", "vk": "", "site": "megacleaning.su", "color": "#2563eb"},
    {"group": "widget", "slug": "cleantime-krd", "name": "CleanTime 911", "city": "Краснодар", "phone": "+7 (988) 666-79-11", "wa": "79886667911", "vk": "", "site": "cleantime911.ru", "color": "#dc2626"},
    {"group": "widget", "slug": "sbcleaning-krd", "name": "SB Cleaning", "city": "Краснодар", "phone": "+7 (995) 263-15-73", "wa": "79952631573", "vk": "", "site": "sbcleaning.ru", "color": "#0f766e"},
    {"group": "widget", "slug": "profklin-smr", "name": "ПРОФКЛИН", "city": "Самара", "phone": "+7 (917) 101-89-89", "wa": "79171018989", "vk": "", "site": "profklin88.ru", "color": "#0284c7"},
    {"group": "widget", "slug": "chistodoma63-smr", "name": "ЧИСТОДОМА63", "city": "Самара", "phone": "+7 (937) 792-80-20", "wa": "79377928020", "vk": "", "site": "чистодома63.рф", "color": "#0d9488"},
    {"group": "widget", "slug": "uyutny-smr", "name": "Уютный клининг", "city": "Самара", "phone": "+7 (902) 321-77-79", "wa": "79023217779", "vk": "", "site": "fresh-clean.pro", "color": "#059669"},
    {"group": "widget", "slug": "moidodyr-smr", "name": "МОЙДОДЫР", "city": "Самара", "phone": "+7 (927) 260-64-79", "wa": "79272606479", "vk": "", "site": "moidodir63.ru", "color": "#2563eb"},
    {"group": "widget", "slug": "muslim-kzn", "name": "Muslim Cleaning", "city": "Казань", "phone": "+7 (917) 258-70-77", "wa": "79172587077", "vk": "", "site": "muslim-cleaning.ru", "color": "#059669"},
]


def make_pitch(lead: dict, demo_url: str) -> str:
    if lead["group"] == "vk":
        return (
            f"Здравствуйте! Увидел «{lead['name']}» ({lead['city']}) во ВКонтакте.\n"
            f"Перед Новым годом обычно завал типовых вопросов «сколько стоит уборка / диван?» — "
            f"собрал для вас пример персонального онлайн-калькулятора, который можно закрепить в меню группы ВК "
            f"и кидать ссылкой клиентам в личку / Авито:\n"
            f"{demo_url}\n\n"
            f"Клиент за 20 секунд сам выбирает м², окна, диван и видит вилку цены, "
            f"а вам сразу приходит готовая карточка заявки в WhatsApp или ВК.\n"
            f"Если формат заходит — поставлю ваши точные цены, уберу плашку «демо» и дам панель, чтобы сами меняли прайс. "
            f"Разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
            f"Глянете 30 секунд с телефона?"
        )
    return (
        f"Здравствуйте! Посмотрел «{lead['name']}» ({lead['city']}).\n"
        f"Я не предлагаю менять ваш сайт — собрал готовый встраиваемый виджет-калькулятор уборки и химчистки, "
        f"который вставляется прямо на ваш текущий сайт 1 строчкой кода (плюс его можно кидать ссылкой в Авито/WhatsApp):\n"
        f"{demo_url}\n\n"
        f"Клиент сам считает м², санузлы, окна и диваны — и отправляет вам в WhatsApp уже готовый расчёт, "
        f"а не просто «сколько стоит?».\n"
        f"В боевой версии поставлю ваши точные цены, уберу плашку «демо» и подключу панель смены прайса. "
        f"Разово 2 500 ₽ (без подписок, оплата после проверки).\n\n"
        f"Глянете 30 секунд с телефона?"
    )


def main():
    add_script = ROOT / "tools" / "add_client.py"
    for lead in LEADS:
        cmd = [
            sys.executable, str(add_script),
            "--slug", lead["slug"],
            "--name", lead["name"],
            "--city", lead["city"],
            "--phone", lead["phone"],
            "--whatsapp", lead["wa"],
            "--vk", lead["vk"],
            "--color", lead["color"],
            "--regular-sqm", "80",
            "--general-sqm", "150",
            "--repair-sqm", "195",
            "--min-order", "2500",
            "--base-url", BASE_URL,
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)

    rows_html = []
    for idx, lead in enumerate(LEADS, 1):
        demo_url = f"{BASE_URL}?c={lead['slug']}"
        local_url = f"http://127.0.0.1:8765/?c={lead['slug']}"
        pitch = make_pitch(lead, demo_url)
        wa_href = f"https://wa.me/{lead['wa']}?text={urllib.parse.quote(pitch)}"
        pitch_attr = html.escape(pitch, quote=True)
        badge = '<span class="tag tag-vk">ВК / без сайта</span>' if lead["group"] == "vk" else '<span class="tag tag-web">Виджет на сайт</span>'
        vk_btn = f'<a class="btn btn-vk" href="https://vk.com/{lead["vk"]}" target="_blank" rel="noopener">ВК ↗</a>' if lead["vk"] else ''

        rows_html.append(f"""
        <tr data-slug="{lead['slug']}">
          <td><strong>{idx}</strong></td>
          <td>
            <div class="name">{html.escape(lead['name'])} {badge}</div>
            <div class="sub">{html.escape(lead['city'])} • {html.escape(lead['site'])}</div>
          </td>
          <td class="phone">{html.escape(lead['phone'])}</td>
          <td>
            <div class="actions">
              <a class="btn btn-wa" href="{wa_href}" target="_blank" rel="noopener">WhatsApp ↗</a>
              {vk_btn}
              <button class="btn btn-copy" data-text="{pitch_attr}" onclick="copyPitch(this)">Копировать текст</button>
              <a class="btn btn-link" href="{demo_url}" target="_blank" rel="noopener">Демо (GitHub)</a>
              <a class="btn btn-local" href="{local_url}" target="_blank" rel="noopener">Локально</a>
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

    page = f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8" />
  <title>Панель рассылки — {len(LEADS)} клининговых компаний</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f1f5f9; color: #0f172a; margin: 0; padding: 24px; }}
    .wrap {{ max-width: 1220px; margin: 0 auto; }}
    .head {{ background: #0f172a; color: #fff; border-radius: 16px; padding: 20px 24px; margin-bottom: 18px; }}
    .head h1 {{ margin: 0 0 6px; font-size: 22px; }}
    .head p {{ margin: 0; color: #cbd5e1; font-size: 14px; }}
    .stats {{ display: flex; gap: 14px; margin-top: 12px; flex-wrap: wrap; }}
    .stat {{ background: rgba(255,255,255,0.1); padding: 6px 12px; border-radius: 999px; font-size: 13px; font-weight: 600; }}
    table {{ width: 100%; border-collapse: collapse; background: #fff; border-radius: 16px; overflow: hidden; box-shadow: 0 6px 24px rgba(15,23,42,.06); }}
    th, td {{ padding: 12px 13px; border-bottom: 1px solid #e2e8f0; text-align: left; vertical-align: middle; }}
    th {{ background: #f8fafc; font-size: 12px; text-transform: uppercase; color: #64748b; letter-spacing: .04em; }}
    .name {{ font-weight: 700; font-size: 14.5px; display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }}
    .tag {{ font-size: 10.5px; font-weight: 700; padding: 2px 7px; border-radius: 999px; }}
    .tag-vk {{ background: #dbeafe; color: #1d4ed8; }}
    .tag-web {{ background: #f1f5f9; color: #475569; }}
    .sub {{ font-size: 12px; color: #64748b; margin-top: 2px; }}
    .phone {{ font-variant-numeric: tabular-nums; white-space: nowrap; font-weight: 600; font-size: 13px; }}
    .actions {{ display: flex; gap: 6px; flex-wrap: wrap; }}
    .btn {{ display: inline-block; padding: 7px 10px; border-radius: 8px; font-size: 12px; font-weight: 700; text-decoration: none; border: 0; cursor: pointer; font-family: inherit; }}
    .btn-wa {{ background: #16a34a; color: #fff; }}
    .btn-vk {{ background: #0077ff; color: #fff; }}
    .btn-copy {{ background: #0284c7; color: #fff; }}
    .btn-link {{ background: #e2e8f0; color: #0f172a; }}
    .btn-local {{ background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; }}
    .status-sel {{ padding: 6px 8px; border-radius: 8px; border: 1.5px solid #cbd5e1; font-size: 12.5px; font-weight: 600; }}
    tr.is-sent {{ background: #f8fafc; }}
    tr.is-reply {{ background: #fef9c3; }}
    tr.is-paid {{ background: #dcfce7; }}
  </style>
</head>
<body>
<div class="wrap">
  <div class="head">
    <h1>Конвейер рассылки — {len(LEADS)} клининговых компаний</h1>
    <p>Сверху 8 горячих групп ВК / бригад без сайта (им ссылка в меню ВК и личку нужна сильнее всего). Ниже 13 фирм с предложением встроить виджет на их текущий сайт. Делай паузу 1–2 мин между отправками!</p>
    <div class="stats">
      <span class="stat" id="stSent">Отправлено: 0 / {len(LEADS)}</span>
      <span class="stat" id="stReply">Ответили: 0</span>
      <span class="stat" id="stPaid">Оплатили: 0</span>
    </div>
  </div>
  <table>
    <thead>
      <tr>
        <th>#</th>
        <th>Компания</th>
        <th>Телефон / WA</th>
        <th>Действия в 1 клик</th>
        <th>Статус</th>
      </tr>
    </thead>
    <tbody>
      {''.join(rows_html)}
    </tbody>
  </table>
</div>
<script>
  const KEY = 'cleaning_outreach_v2';
  const saved = JSON.parse(localStorage.getItem(KEY) || '{{}}');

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
    document.getElementById('stSent').textContent = 'Отправлено: ' + sent + ' / {len(LEADS)}';
    document.getElementById('stReply').textContent = 'Ответили: ' + reply;
    document.getElementById('stPaid').textContent = 'Оплатили: ' + paid;
  }}

  function saveStatus(slug, val) {{
    saved[slug] = val;
    localStorage.setItem(KEY, JSON.stringify(saved));
    refreshStats();
  }}

  async function copyPitch(btn) {{
    const text = btn.getAttribute('data-text');
    await navigator.clipboard.writeText(text);
    const old = btn.textContent;
    btn.textContent = 'Скопировано ✓';
    setTimeout(() => btn.textContent = old, 1600);
  }}

  refreshStats();
</script>
</body>
</html>
"""
    out_dir = ROOT / "exports"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "outreach.html"
    out_file.write_text(page, encoding="utf-8")
    print(f"Сгенерировано {len(LEADS)} демо-конфигов и панель рассылки: {out_file}")


if __name__ == "__main__":
    main()
