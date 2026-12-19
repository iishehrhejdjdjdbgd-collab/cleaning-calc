#!/usr/bin/env python3
"""
Быстрый пересборщик exports/outreach.html с ЖИВЫМИ, короткими человеческими текстами
(без канцелярита, без hex-кодов и без единого длинного тире!).
"""

import html
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import verified_leads as vl  # noqa: E402

BASE_URL = vl.BASE_URL

CUSTOM_HUMAN_PITCHES = {
    "moemdom-kld": (
        "Здравствуйте, заходил на ваш сайт moemdom.com, заметил, что там нет онлайн-калькулятора, только таблица и форма звонка.\n\n"
        "Я набросал для вас рабочий вариант прямо по вашим ценам на 2026 год (генеральная, премиум, подписка и допы). Посмотрите с телефона, как смотрится\n"
        "{url}\n\n"
        "Если вам интересно, могу отдать и помочь поставить на сайт за 3 000 р (разово, цены потом сможете менять сами). Если что-то не нравится по дизайну или ценам, без проблем подредактирую под вас. Если не надо, просто удалю)"
    ),
    "bgclean-nn": (
        "Здравствуйте, заходил на bgclean.ru/calc, увидел, что там сейчас узкая анкета без цен рядом с услугами.\n\n"
        "Я накидал более живой вариант в вашем стиле, где клиент сразу видит цены и итоговый чек, и кидает готовый расчёт вам в Telegram. Гляньте с телефона\n"
        "{url}\n\n"
        "Если вариант подойдёт, уберу демо и отдам за 2 500 р (оплата после проверки). Если что-то не нравится по дизайну, цветам или ценам, без проблем подредактирую под вас. Если не актуально, ничего страшного)"
    ),
    "chistkadoma-sochi": (
        "Здравствуйте, посмотрел ваш сайт chistka-doma.com, увидел, что расчёта цены на странице нет, только по фото.\n\n"
        "Сделал для вас пример простого калькулятора химчистки в вашем стиле, чтобы клиенты сами прикидывали диваны/матрасы и сразу писали вам в чат с готовым списком\n"
        "{url}\n\n"
        "Если вам интересно, помогу вставить на сайт за 2 500 р (разово, оплата после проверки). Если что-то не нравится по дизайну или ценам, без проблем подредактирую под вас. Если не нужно, просто удалю)"
    ),
    "himoff-tmn": (
        "Динар, здравствуйте, заходил в вашу группу Himoff в ВК, заметил, что своего сайта пока нет.\n\n"
        "Накидал для вас небольшой готовый сайт с калькулятором прямо в вашем стиле и примерно по вашим ценам. Посмотрите с телефона, как получилось\n"
        "{url}\n\n"
        "Его можно прикрепить в меню группы, чтобы клиенты сами прикидывали цену и сразу скидывали готовую заявку. Если понравится, уберу демо и отдам за 3 000 р (оплата после проверки). Если что-то не нравится по дизайну, фото или ценам, без проблем подредактирую под вас. Если не актуально, ничего страшного)"
    ),
    "devchonki-chel": (
        "Здравствуйте, заходил в вашу группу Девчонки в ВК, заметил, что своего сайта пока нет.\n\n"
        "Накидал для вас небольшой готовый сайт с калькулятором в вашем розовом стиле и примерно по вашим ценам. Посмотрите с телефона\n"
        "{url}\n\n"
        "Можно закрепить в меню группы и кидать клиентам, чтобы не считать каждый раз руками. Если вам интересно, уберу демо и отдам за 3 000 р (оплата после проверки). Если что-то не нравится по дизайну, фото или тарифам (Лайт/PRO), без проблем подредактирую под вас. Если не надо, ничего страшного)"
    ),
    "domina-vrn": (
        "Майя, здравствуйте, увидел вашу группу Клининг Домина в ВК, заметил, что своего сайта пока нет.\n\n"
        "Набросал для вас готовый небольшой сайт с калькулятором в вашем стиле и примерно по вашим ценам. Посмотрите с телефона, как смотрится\n"
        "{url}\n\n"
        "Можно прикрепить прямо к кнопке расчёта в группе, чтобы клиенты сами всё считали и сразу кидали готовый заказ. Если понравится, уберу демо и отдам за 3 000 р (оплата после проверки). Если что-то не нравится по дизайну, фото или ценам, без проблем подредактирую под вас. Если не нужно, просто удалю)"
    ),
    "olimp-nn": (
        "Здравствуйте, увидел вашу группу Олимп Клининг в ВК, заметил, что сайта пока нет и цену считаете вручную в сообщениях.\n\n"
        "Накидал для вас небольшой готовый сайт с калькулятором прямо в вашем стиле и примерно по вашим ценам. Гляньте с телефона\n"
        "{url}\n\n"
        "Можно закрепить в меню группы, чтобы клиенты сами прикидывали стоимость и сразу присылали готовую заявку. Если понравится, уберу демо и отдам за 3 000 р (оплата после проверки). Если что-то не нравится по дизайну, фото или ценам, без проблем подредактирую под вас. Если не актуально, ничего страшного)"
    ),
    "inspector74-chel": (
        "Михаил, здравствуйте, заходил в вашу группу Инспектор Чистоты74, кстати, ссылка на ваш сайт clean-inspector74.ru сейчас не открывается.\n\n"
        "Набросал на замену небольшой сайт с калькулятором в вашем стиле и примерно по вашим ценам. Посмотрите с телефона\n"
        "{url}\n\n"
        "Можно поставить вместо старой ссылки в группе. Если вариант подойдёт, уберу демо и отдам за 3 000 р (разово, оплата после проверки). Если что-то не нравится по дизайну, фото или ценам, без проблем подредактирую под вас. Если не нужно, просто удалю)"
    ),
    "gorkyclean-nn": (
        "Дмитрий, здравствуйте, посмотрел ваш сайт gorkyclean.ru и группу ВК, увидел, что калькулятора на странице пока нет, только заявка на перезвон.\n\n"
        "Накидал для вас простой калькулятор в вашем стиле и по вашим услугам из группы (химчистка диванов, матрасов, кресел, штор, экспресс-сушка и мойка окон). Гляньте с телефона\n"
        "{url}\n\n"
        "Вставляется на сайт за пару минут и в меню ВК можно повесить. Если вам интересно, уберу демо и отдам за 2 500 р (оплата после проверки). Если что-то не нравится по дизайну или ценам, без проблем подредактирую под вас. Если не нужно, ничего страшного)"
    ),
    "profklin-smr": (
        "Здравствуйте, заходил на ваш сайт profklin88.ru, увидел, что форма расчёта цену сама не считает, просто просит телефон.\n\n"
        "Набросал в вашем стиле и примерно по вашим ценам готовый виджет калькулятор (вставляется на Тильду за пару минут). Посмотрите с телефона\n"
        "{url}\n\n"
        "Если вам интересно, уберу демо и отдам за 2 500 р (разово, цены потом сможете менять сами, оплата после проверки). Если что-то не нравится по дизайну или позициям, без проблем подредактирую под вас. Если не актуально, просто удалю)"
    ),
    "justclean-nsk": (
        "Здравствуйте, заходил на ваш сайт justclean54.ru, заметил, что квиз Marquiz цену сразу не показывает (и за него ещё платить каждый месяц).\n\n"
        "Сделал в вашей тёмной теме готовый калькулятор, который сразу считает вилку и кидает заявку вам в WhatsApp. Гляньте с телефона\n"
        "{url}\n\n"
        "На Тильду вставляется за минуту, без подписок. Если вариант подойдёт, уберу демо и отдам за 2 500 р (оплата после проверки). Если что-то не нравится по дизайну или ценам, без проблем подредактирую под вас. Если не нужно, ничего страшного)"
    ),
    "mrchistyula-ekb": (
        "Здравствуйте, посмотрел ваш сайт mrchistyula.ru, увидел, что калькулятора химчистки на странице нет, только примерные цены и оценка по фото.\n\n"
        "Накидал в вашем жёлтом стиле и примерно по вашим ценам простой виджет, чтобы клиенты сами набирали диваны/ковры и сразу кидали готовый заказ вам в чат. Гляньте с телефона\n"
        "{url}\n\n"
        "Если вам интересно, уберу демо и помогу поставить на сайт за 2 500 р (оплата после проверки). Если что-то не нравится по дизайну или ценам, без проблем подредактирую под вас. Если не актуально, просто удалю)"
    ),
}


def humanize_fallback(lead: dict) -> str:
    name = lead["name"].replace("«", "").replace("»", "").strip()
    site = lead["site_note"].split("—")[0].strip().split()[0]
    if lead.get("onlyDry"):
        return (
            f"Здравствуйте, посмотрел {site}, увидел, что онлайн-калькулятора химчистки на странице пока нет.\n\n"
            f"Накидал для {name} простой вариант в вашем стиле и примерно по вашим ценам. Посмотрите с телефона, как смотрится\n"
            "{url}\n\n"
            "Вставляется на сайт за пару минут, клиент сам набирает мебель и сразу присылает готовый расчёт. "
            "Если вам интересно, уберу демо и отдам за 2 500 р (разово, оплата после проверки). Если что-то не нравится по дизайну или ценам, без проблем подредактирую под вас. Если не нужно, ничего страшного)"
        )
    return (
        f"Здравствуйте, заходил на {site}, заметил, что живого калькулятора цены там пока нет.\n\n"
        f"Накидал для {name} готовый виджет в вашем стиле и примерно по вашим ценам. Гляньте с телефона\n"
        "{url}\n\n"
        "Его можно встроить прямо на ваш сайт за пару минут или кидать ссылкой клиентам в чаты. "
        "Если вам интересно, уберу демо и отдам за 2 500 р (разово, цены потом сможете менять сами, оплата после проверки). Если что-то не нравится по дизайну или ценам, без проблем подредактирую под вас. Если не актуально, просто удалю)"
    )


def main():
    leads = vl.VERIFIED_LEADS
    hot_count = sum(1 for l in leads if l["group"] == "hot")
    widget_count = len(leads) - hot_count
    rows_html = []

    for idx, lead in enumerate(leads, 1):
        demo_url = f"{BASE_URL}?c={lead['slug']}"
        raw_tpl = CUSTOM_HUMAN_PITCHES.get(lead["slug"]) or humanize_fallback(lead)
        pitch_text = raw_tpl.format(url=demo_url).replace("—", ",").replace("–", "-")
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
                f'onclick="return openAndCopy(event, this, \'{ch["type"]}\')" data-text="{pitch_attr}">{html.escape(ch["label"])}</a>'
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

    page = f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8" />
  <title>Снайперская панель — {len(leads)} проверенных компаний (живые тексты)</title>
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
    <h1>Панель рассылки — {len(leads)} проверенных компаний (живые тексты без тире)</h1>
    <p>Тексты без тире, без канцелярита и без кодов цветов.<br/>
    При клике на любую кнопку текст копируется в буфер. WhatsApp подставит его сам; в ВК (и в Telegram, если поле пустое) — просто Ctrl+V.</p>
    <div class="stats">
      <span class="stat" id="stSent">Отправлено: 0 / {len(leads)}</span>
      <span class="stat" id="stReply">Ответили: 0</span>
      <span class="stat" id="stPaid">Оплатили: 0</span>
    </div>
  </div>

  <details class="cheatsheet">
    <summary>📖 Шпаргалка ответов (если клиент ответит про дизайн, цены, хостинг или «дорого»)</summary>
    <div class="cheat-grid">
      <div class="cheat-box">
        <strong>«Дизайн не очень / не в нашем стиле»</strong>
        «Понял, без проблем, это быстрый черновик показать логику. Скиньте 1-2 примера, как вам нравится, переделаю под вас за полчаса. Оплата только если устроит.»
      </div>
      <div class="cheat-box">
        <strong>«Где хостинг? Надо каждый месяц платить?»</strong>
        «Подписок нет. Если есть свой сайт на хостинге, встаёт туда (0 ₽ доплат) с админкой. Если сайта нет, размещу бесплатно, а цены сможете менять с телефона в Google Таблице.»
      </div>
      <div class="cheat-box">
        <strong>«У нас цены немного другие / нет глажки»</strong>
        «Да, это черновой пример, кидайте ваш прайс, лишние опции уберу, ваши добавлю за 15 минут.»
      </div>
      <div class="cheat-box">
        <strong>«Дорого / подумаю»</strong>
        «Понимаю! Первому клиенту в вашем городе поставлю под ключ за 1 500 ₽ за отзыв, оплата только после проверки на телефоне.»
      </div>
    </div>
  </details>

  <div class="filters">
    <button class="f-btn active" onclick="setFilter('all', this)">Все ({len(leads)})</button>
    <button class="f-btn" onclick="setFilter('hot', this)">🔥 Полный лендинг: нет сайта ({hot_count})</button>
    <button class="f-btn" onclick="setFilter('widget', this)">🧩 Виджет на сайт ({widget_count})</button>
    <button class="f-btn" onclick="setFilter('new', this)">Только неотправленные</button>
  </div>

  <table>
    <thead>
      <tr>
        <th>#</th>
        <th>Компания</th>
        <th>Куда писать (живой текст уже внутри!)</th>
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
    document.getElementById('stSent').textContent = 'Отправлено: ' + sent + ' / {len(leads)}';
    document.getElementById('stReply').textContent = 'Ответили: ' + reply;
    document.getElementById('stPaid').textContent = 'Оплатили: ' + paid;
  }}

  function saveStatus(slug, val) {{
    saved[slug] = val;
    localStorage.setItem(KEY, JSON.stringify(saved));
    refreshStats();
  }}

  function copySync(text) {{
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.focus();
    ta.select();
    let ok = false;
    try {{ ok = document.execCommand('copy'); }} catch (e) {{}}
    ta.remove();
    if (!ok && navigator.clipboard) {{
      navigator.clipboard.writeText(text).catch(() => {{}});
    }}
  }}

  async function copyPitch(btn) {{
    copySync(btn.getAttribute('data-text'));
    showToast('Текст скопирован в буфер!');
  }}

  function openAndCopy(e, el, type) {{
    copySync(el.getAttribute('data-text'));
    if (type === 'vk') showToast('Текст скопирован — нажми Ctrl+V в чате ВК!');
    else if (type === 'tg') showToast('Текст скопирован — если поле пустое, нажми Ctrl+V!');
    return true;
  }}

  refreshStats();
</script>
</body>
</html>
"""
    out_file = ROOT / "exports" / "outreach.html"
    out_file.write_text(page, encoding="utf-8")
    print(f"Обновлена панель (без тире): {out_file}")


if __name__ == "__main__":
    main()
