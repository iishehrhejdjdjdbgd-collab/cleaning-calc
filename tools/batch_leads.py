#!/usr/bin/env python3
"""
Генерирует пачку из 14 реальных региональных клининговых компаний
и создаёт локальную страницу exports/outreach.html (не попадает в git)
с кнопками «Открыть демо», «Отправить в WhatsApp» и «Скопировать текст».
"""

import html
import json
import subprocess
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "https://iishehrhejdjdjdbgd-collab.github.io/cleaning-calc/"

LEADS = [
    {"slug": "vip-ekb", "name": "Вип Клининг", "city": "Екатеринбург", "phone": "+7 (904) 178-00-22", "wa": "79041780022", "site": "vipcln.ru", "color": "#0284c7"},
    {"slug": "chistyulya-ekb", "name": "Чистюля", "city": "Екатеринбург", "phone": "+7 (982) 661-57-96", "wa": "79826615796", "site": "mrchistyula.ru", "color": "#0d9488"},
    {"slug": "chistodom-nsk", "name": "Чистодом", "city": "Новосибирск", "phone": "+7 (913) 985-04-45", "wa": "79139850445", "site": "chistonsk.ru", "color": "#2563eb"},
    {"slug": "standart-nsk", "name": "Стандарт Чистоты", "city": "Новосибирск", "phone": "+7 (906) 906-02-88", "wa": "79069060288", "site": "чистота54.рф", "color": "#059669"},
    {"slug": "justclean-nsk", "name": "JustClean", "city": "Новосибирск", "phone": "+7 (923) 788-10-92", "wa": "79237881092", "site": "justclean54.ru", "color": "#0891b2"},
    {"slug": "megacleaning-krd", "name": "MegaCleaning", "city": "Краснодар", "phone": "+7 (938) 555-77-25", "wa": "79385557725", "site": "megacleaning.su", "color": "#2563eb"},
    {"slug": "cleantime-krd", "name": "CleanTime 911", "city": "Краснодар", "phone": "+7 (988) 666-79-11", "wa": "79886667911", "site": "cleantime911.ru", "color": "#dc2626"},
    {"slug": "sbcleaning-krd", "name": "SB Cleaning", "city": "Краснодар", "phone": "+7 (995) 263-15-73", "wa": "79952631573", "site": "sbcleaning.ru", "color": "#0f766e"},
    {"slug": "profklin-smr", "name": "ПРОФКЛИН", "city": "Самара", "phone": "+7 (917) 101-89-89", "wa": "79171018989", "site": "profklin88.ru", "color": "#0284c7"},
    {"slug": "chistodoma63-smr", "name": "ЧИСТОДОМА63", "city": "Самара", "phone": "+7 (937) 792-80-20", "wa": "79377928020", "site": "чистодома63.рф", "color": "#0d9488"},
    {"slug": "uyutny-smr", "name": "Уютный клининг", "city": "Самара", "phone": "+7 (902) 321-77-79", "wa": "79023217779", "site": "fresh-clean.pro", "color": "#059669"},
    {"slug": "moidodyr-smr", "name": "МОЙДОДЫР", "city": "Самара", "phone": "+7 (927) 260-64-79", "wa": "79272606479", "site": "moidodir63.ru", "color": "#2563eb"},
    {"slug": "chistart-kzn", "name": "ЧистАРТ", "city": "Казань", "phone": "+7 (908) 333-77-88", "wa": "79083337788", "site": "vk.ru", "color": "#7c3aed"},
    {"slug": "muslim-kzn", "name": "Muslim Cleaning", "city": "Казань", "phone": "+7 (917) 258-70-77", "wa": "79172587077", "site": "muslim-cleaning.ru", "color": "#059669"},
]


def make_pitch(lead: dict, demo_url: str) -> str:
    return (
        f"Здравствуйте! Нашёл «{lead['name']}» ({lead['city']}).\n"
        f"Знаю, что перед Новым годом завал типовых вопросов «сколько стоит уборка / химчистка?» — "
        f"накидал для вас готовый пример онлайн-калькулятора с вашими контактами:\n"
        f"{demo_url}\n\n"
        f"Клиент за 20 секунд сам выбирает м², тип уборки, окна/диван и видит предварительную вилку цены, "
        f"а вам в WhatsApp приходит уже готовая карточка заявки.\n\n"
        f"Можно встроить на ваш сайт за 1 минуту или кидать ссылкой прямо в переписке / автоответе Авито.\n"
        f"Если формат заходит — поставлю ваши точные цены, уберу плашку «демо» и дам панель, чтобы вы сами меняли прайс. "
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

        rows_html.append(f"""
        <tr data-slug="{lead['slug']}">
          <td><strong>{idx}</strong></td>
          <td>
            <div class="name">{html.escape(lead['name'])}</div>
            <div class="sub">{html.escape(lead['city'])} • {html.escape(lead['site'])}</div>
          </td>
          <td class="phone">{html.escape(lead['phone'])}</td>
          <td>
            <div class="actions">
              <a class="btn btn-wa" href="{wa_href}" target="_blank" rel="noopener">Написать в WhatsApp ↗</a>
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
  <title>Панель рассылки — 14 клининговых компаний</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f1f5f9; color: #0f172a; margin: 0; padding: 24px; }}
    .wrap {{ max-width: 1180px; margin: 0 auto; }}
    .head {{ background: #0f172a; color: #fff; border-radius: 16px; padding: 20px 24px; margin-bottom: 18px; }}
    .head h1 {{ margin: 0 0 6px; font-size: 22px; }}
    .head p {{ margin: 0; color: #cbd5e1; font-size: 14px; }}
    .stats {{ display: flex; gap: 14px; margin-top: 12px; flex-wrap: wrap; }}
    .stat {{ background: rgba(255,255,255,0.1); padding: 6px 12px; border-radius: 999px; font-size: 13px; font-weight: 600; }}
    table {{ width: 100%; border-collapse: collapse; background: #fff; border-radius: 16px; overflow: hidden; box-shadow: 0 6px 24px rgba(15,23,42,.06); }}
    th, td {{ padding: 13px 14px; border-bottom: 1px solid #e2e8f0; text-align: left; vertical-align: middle; }}
    th {{ background: #f8fafc; font-size: 12px; text-transform: uppercase; color: #64748b; letter-spacing: .04em; }}
    .name {{ font-weight: 700; font-size: 15px; }}
    .sub {{ font-size: 12px; color: #64748b; }}
    .phone {{ font-variant-numeric: tabular-nums; white-space: nowrap; font-weight: 600; font-size: 13.5px; }}
    .actions {{ display: flex; gap: 6px; flex-wrap: wrap; }}
    .btn {{ display: inline-block; padding: 7px 11px; border-radius: 8px; font-size: 12.5px; font-weight: 700; text-decoration: none; border: 0; cursor: pointer; font-family: inherit; }}
    .btn-wa {{ background: #16a34a; color: #fff; }}
    .btn-copy {{ background: #0284c7; color: #fff; }}
    .btn-link {{ background: #e2e8f0; color: #0f172a; }}
    .btn-local {{ background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; }}
    .status-sel {{ padding: 6px 8px; border-radius: 8px; border: 1.5px solid #cbd5e1; font-size: 13px; font-weight: 600; }}
    tr.is-sent {{ background: #f8fafc; }}
    tr.is-reply {{ background: #fef9c3; }}
    tr.is-paid {{ background: #dcfce7; }}
  </style>
</head>
<body>
<div class="wrap">
  <div class="head">
    <h1>Конвейер рассылки — 14 клининговых компаний</h1>
    <p>Перед отправкой убедись, что ссылка «Демо (GitHub)» открывается. Делай паузу 1–2 минуты между сообщениями в WhatsApp, чтобы не поймать спам-блок!</p>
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
  const KEY = 'cleaning_outreach_v1';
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
