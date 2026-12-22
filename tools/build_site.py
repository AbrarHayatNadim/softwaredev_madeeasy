"""Builds the web pages from docs/*.md.

Run:  python3 tools/build_site.py ../abrarhayatnadim.github.io/research/software-made-easy
"""
import html
import re
import sys
from pathlib import Path

from common import chapters

REPO = "https://github.com/AbrarHayatNadim/softwaredev_madeeasy"
LANG_NAME = {"python": "Python", "sql": "SQL", "bash": "Linux shell", "http": "HTTP", "text": "Sketch",
             "yaml": "YAML", "graphql": "GraphQL", "protobuf": "Protocol Buffers", "dockerfile": "Dockerfile"}


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)


def page(title, desc, up, nav, hero, body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | Abrar Hayat Nadim</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{up}css/site.css">
  <link rel="stylesheet" href="{'' if up == '../../' else '../'}easy.css">
  <link rel="stylesheet" href="{'' if up == '../../' else '../'}anim.css">
</head>
<body class="academic">
  <nav class="nav" id="nav">
    <div class="wrap">
      <a class="brand" href="{up}">Abrar Hayat Nadim<span>Research</span></a>
      <button class="nav-toggle" aria-label="Open menu" onclick="document.getElementById('nav').classList.toggle('open')">Menu</button>
      <ul>
{nav}
        <li><a href="{up}research/">All projects</a></li>
        <li class="switch-mobile"><a href="{up}professional/">Professional portfolio &rarr;</a></li>
      </ul>
      <a class="switch" href="{up}professional/">Professional &rarr;</a>
    </div>
  </nav>
  <header class="hero">
    <div class="wrap">
{hero}
    </div>
  </header>
{body}
  <footer>
    <div class="wrap">
      <span>&copy; 2026 Abrar Hayat Nadim</span>
      <span><a href="{up}research/">Research projects</a> &middot; <a href="{REPO}">Docs on GitHub</a></span>
    </div>
  </footer>
  <script src="{'' if up == '../../' else '../'}easy.js"></script>
</body>
</html>
"""


LANG_BAR = """<div class="lang" role="group" aria-label="Language">
        <button type="button" data-lang="both" aria-pressed="true">Both · <span lang="bn">দুটোই</span></button>
        <button type="button" data-lang="bn" aria-pressed="false" lang="bn">বাংলা</button>
        <button type="button" data-lang="en" aria-pressed="false">English</button>
      </div>"""


PLAYER = """      <div class="anim" data-scene="%d" hidden>
        <div class="stage"><button type="button" class="p-big"><span><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg>Play · চালান</span></button></div>
        <div class="ctrl">
          <button type="button" class="p-prev" aria-label="Previous step"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M17 4L6 12l11 8zM4 4h2v16H4z"/></svg></button>
          <button type="button" class="p-play" aria-label="Play"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg></button>
          <button type="button" class="p-next" aria-label="Next step"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M7 4l11 8-11 8zM18 4h2v16h-2z"/></svg></button>
          <span class="p-count"></span>
        </div>
        <div class="cap" aria-live="polite"><p class="cap-bn for-bn" lang="bn">চালান চাপলে গল্পটা শুরু হবে।</p><p class="cap-en for-en">Press play to start the story.</p></div>
      </div>
"""


def topic_html(t, animated):
    lang, code = t["blocks"][0]
    out = ""
    if len(t["blocks"]) > 1:
        out = f'<div class="out-label">It prints · <span lang="bn">ফলাফল</span></div><pre class="out">{html.escape(t["blocks"][1][1])}</pre>'
    return f"""    <article class="topic" id="t{t['no']}">
      <h2><span class="num">{t['no']}</span><span><span class="t-en">{html.escape(t['en'])}</span><span class="t-bn" lang="bn">{t['bn']}</span></span></h2>
{PLAYER % t['no'] if animated else ''}      <div class="pair">
        <div class="side bn" lang="bn">
          <h3>সহজ কথায়</h3><p>{inline(t['bn_what'])}</p>
          <h3>উদাহরণ</h3><p class="story">{inline(t['bn_easy'])}</p>
        </div>
        <div class="side en">
          <h3>In simple words</h3><p>{inline(t['en_what'])}</p>
          <h3>Easy example</h3><p class="story">{inline(t['en_easy'])}</p>
          <h3>Real example</h3><p>{inline(t['en_real'])}</p>
        </div>
      </div>
      <details><summary>See it in {LANG_NAME[lang]} · <span lang="bn">কোড দেখুন</span></summary><pre>{html.escape(code)}</pre>{out}</details>
    </article>
"""


def main(out):
    chs = chapters()
    out.mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(chs):
        folder = out / c["slug"]
        folder.mkdir(exist_ok=True)
        scenes = Path(__file__).parent / 'scenes' / c['file'].replace('.md', '.js')
        nav = "\n".join(f'        <li><a href="../{o["slug"]}/">{html.escape(SHORT[o["slug"]])}</a></li>' for o in chs)
        hero = f"""      <div class="crumbs"><a href="../../">Research projects</a> / <a href="../">Software, made easy</a> / Chapter {c['no']}</div>
      <h1>{html.escape(c['en'])}</h1>
      <div class="role" lang="bn">{c['bn']}</div>
      <p class="for-en">{inline(c['intro_en'])}</p>
      <p class="for-bn" lang="bn">{inline(c['intro_bn'])}</p>
      {LANG_BAR}"""
        toc = "".join(f'<li><a href="#t{t["no"]}"><span class="t-en">{html.escape(t["en"])}</span><span class="t-bn" lang="bn">{t["bn"]}</span></a></li>' for t in c["topics"])
        prev = f'<a class="btn ghost" href="../{chs[i-1]["slug"]}/">&larr; {html.escape(chs[i-1]["en"])}</a>' if i else '<a class="btn ghost" href="../">&larr; All chapters</a>'
        nxt = f'<a class="btn" href="../{chs[i+1]["slug"]}/">Next: {html.escape(chs[i+1]["en"])} &rarr;</a>' if i + 1 < len(chs) else '<a class="btn" href="../">All chapters</a>'
        body = f"""  <main class="wrap easy">
    <details class="toc" open><summary>20 topics · <span lang="bn">২০টি বিষয়</span></summary><ol>{toc}</ol></details>
{''.join(topic_html(t, scenes.exists()) for t in c['topics'])}    <div class="btns pager">{prev}{nxt}</div>
  </main>
"""
        if scenes.exists():
            (folder / "scenes.js").write_text(scenes.read_text(encoding="utf-8"), encoding="utf-8")
            body += '  <script src="scenes.js" defer></script>\n  <script src="../anim.js" defer></script>\n'
        (folder / "index.html").write_text(page(f"{html.escape(c['en'])}, made easy", f"{c['en']} in very simple English and Bangla: 20 topics, each with an everyday example.", "../../../", nav, hero, body), encoding="utf-8")

    count = sum(len(c["topics"]) for c in chs)
    count_bn = str(count).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯"))
    nav = '        <li><a href="#chapters">Chapters</a></li>'
    hero = f"""      <div class="crumbs"><a href="../">Research projects</a> / Software, made easy</div>
      <h1>Software Development, Made Easy</h1>
      <div class="role" lang="bn">সফটওয়্যার শেখা, নানি-দাদিও বুঝবেন এমন সহজ করে</div>
      <p class="for-en">{count} topics every software engineer and machine learning beginner meets, explained with egg trays, tea shops, lunch boxes and postmen. Each one has a simple explanation, an everyday example, a real software example and a short piece of code.</p>
      <p class="for-bn" lang="bn">সফটওয়্যার ইঞ্জিনিয়ারদের জানা দরকার এমন {count_bn}টি বিষয়, বোঝানো হয়েছে ডিমের ট্রে, চায়ের দোকান, টিফিন বাক্স আর ডাকপিয়ন দিয়ে।</p>
      {LANG_BAR}"""
    secs = ""
    for c in chs:
        items = "".join(
            f'<li data-q="{html.escape((t["en"] + " " + t["bn"]).lower())}"><a href="{c["slug"]}/#t{t["no"]}"><span class="t-en">{html.escape(t["en"])}</span><span class="t-bn" lang="bn">{t["bn"]}</span></a></li>'
            for t in c["topics"])
        moving = (Path(__file__).parent / "scenes" / c["file"].replace(".md", ".js")).exists()
        badge = f' <span class="badge">{len(c["topics"])} animated stories · <span lang="bn">চলমান গল্প</span></span>' if moving else ""
        secs += f"""    <section class="chapter">
      <h2><a href="{c['slug']}/">{c['no']}. {html.escape(c['en'])}</a> <span class="t-bn" lang="bn">{c['bn']}</span>{badge}</h2>
      <ol>{items}</ol>
    </section>
"""
    body = f"""  <main class="wrap easy" id="chapters">
    <div class="qa-tools"><input type="search" id="q" placeholder="Search a topic / বিষয় খুঁজুন" aria-label="Search the {count} topics"></div>
    <p class="note" id="none" hidden>No topic matches. · <span lang="bn">মিল পাওয়া যায়নি।</span></p>
{secs}    <p class="note">The topic lists of chapters 1 to 7 follow a roadmap video by CodeCraft Pro, and chapter 8 follows the video “20 Math Concepts You Need for ML”. The explanations and examples were written for this project. <a href="{REPO}">Read the same docs on GitHub</a>.</p>
  </main>
"""
    (out / "index.html").write_text(page("Software Development, Made Easy", f"{count} software and maths topics explained in very simple English and Bangla with everyday examples.", "../../", nav, hero, body), encoding="utf-8")
    for name in ("easy.css", "easy.js", "anim.css", "anim.js"):
        (out / name).write_text((Path(__file__).parent / name).read_text(encoding="utf-8"), encoding="utf-8")
    print("built", len(chs) + 1, "pages in", out)


SHORT = {"dsa": "DSA", "system-design": "System Design", "sql": "SQL", "apis": "APIs",
         "microservices": "Microservices", "computer-networks": "Networks", "linux": "Linux", "math-for-ml": "Math for ML"}

if __name__ == "__main__":
    main(Path(sys.argv[1]))
