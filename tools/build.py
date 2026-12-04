# python3 tools/build.py → index.html と 1/〜10/index.html。絵は out/ の ChatGPT 生成画像（透過）をそのまま使う
import html, json, os
U = 'https://yukitchy.github.io/mina-tekipaki-typelogo-01/'
NOTES = json.load(open('tools/notes.json')); E = html.escape
CSS = '''*{box-sizing:border-box;margin:0}body{font:15px/1.7 "Inter","Hiragino Sans",system-ui,sans-serif;color:#111;background:#F1EFEA}
.wrap{max-width:1120px;margin:0 auto;padding:56px 24px 96px}h1{font-size:28px;letter-spacing:-.01em}.lead{color:#55514A;margin:8px 0 40px;max-width:44em}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}@media(max-width:760px){.grid{grid-template-columns:minmax(0,1fr)}.wrap{padding:32px 16px 64px}}
.card{border:1px solid #D9D5CC;border-radius:12px;overflow:hidden;display:flex;flex-direction:column}.card a.hit{color:inherit;text-decoration:none}
.word{aspect-ratio:16/6;display:grid;place-items:center;padding:24px 32px}.word img{max-width:100%;max-height:100%}
.meta{padding:0 24px 16px}.no{font:600 13px/1 "Inter",sans-serif;color:#D7261E}.name{font-size:17px;font-weight:700;margin:6px 0 2px}.note{color:#55514A;font-size:14px;text-wrap:pretty}
.lbl{font-size:12px;color:#8A857C;padding:0 24px}.lock{margin:4px 24px 16px;height:88px;display:flex;align-items:center}.lock img{max-height:100%;max-width:100%}
.hdr{margin:4px 24px 24px;border:1px solid #D9D5CC;border-radius:8px;display:flex;align-items:center;justify-content:space-between;gap:12px;height:60px;padding:0 16px;background:#F1EFEA}
.hdr img{height:36px;min-width:0;max-width:62%;object-fit:contain;object-position:left}.hdr nav{display:flex;gap:16px;font-size:13px;color:#55514A;white-space:nowrap}@media(max-width:420px){.hdr nav span:nth-child(n+2){display:none}}
.back{display:inline-block;margin-bottom:24px;color:#D7261E}.solo .word{aspect-ratio:auto;min-height:300px}.solo .lock{height:160px}'''
def head(t, d, url, og):
    return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(t)}</title><meta name="description" content="{E(d)}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{U}assets/tekipaki-32.png"><style>{CSS}</style></head><body><div class="wrap">'''
def card(n, p, link=True):
    name, note = NOTES[str(n)]
    top = f'<div class="word"><img src="{p}out/{n}-word.png" alt="案{n} {E(name)} tekipaki"></div><div class="meta"><div class="no">案 {n}</div><div class="name">{E(name)}</div><div class="note">{E(note)}</div></div>'
    if link: top = f'<a class="hit" href="{n}/">{top}</a>'
    return f'''<section class="card">{top}<p class="lbl">ハンコのアイコンと並べた時</p><div class="lock"><img src="{p}out/{n}-lockup.png" alt=""></div>
<p class="lbl">ヘッダーに置いた時（高さ36px）</p><div class="hdr"><img src="{p}out/{n}-lockup.png" alt=""><nav><span>台帳</span><span>判断待ち</span><span>完了</span></nav></div></section>'''
T = 'tekipaki タイプロゴ10案 | ChatGPT描き下ろし'
D = 'てきぱきの英語表記「tekipaki」のタイプロゴ10案。決定済みのハンコのアイコンと並べた組み見本とヘッダー表示つき。'
open('index.html', 'w').write(head(T, D, U, U + 'out/board-og.jpg') +
  '<h1>tekipaki タイプロゴ10案</h1><p class="lead">てきぱきの英語表記のロゴです。文字はすべてChatGPTの画像生成で1案ずつ描き、透過で切り出しました。アイコンは決定済みの案3「ハンコで片づける」を形を変えずに並べています。番号で選んでください。</p><div class="grid">' +
  ''.join(card(n, '') for n in range(1, 11)) + '</div></div></body></html>')
for n in range(1, 11):
    os.makedirs(str(n), exist_ok=True); name, note = NOTES[str(n)]
    open(f'{n}/index.html', 'w').write(head(f'案{n} {name} | tekipaki タイプロゴ', note, f'{U}{n}/', f'{U}out/{n}-og.jpg') +
      f'<a class="back" href="../">← 10案に戻る</a><div class="solo">{card(n, "../", False)}</div></div></body></html>')
print('built')
