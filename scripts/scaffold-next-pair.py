#!/usr/bin/env python3
"""Scaffold the next listen/speak/write/read lesson pair (N+1 and N+2).

Detects the highest existing lesson-* directory under listen/, then creates
stub pages (zh + en) and a checklist for filling content. Does not overwrite
existing lesson directories. Does not generate audio.

Usage (from repo root):

    python3 scripts/scaffold-next-pair.py
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILLS = ("listen", "speak", "read", "write")


def max_lesson() -> int:
    best = 0
    for skill in SKILLS:
        for path in (ROOT / skill).glob("lesson-*"):
            m = re.fullmatch(r"lesson-(\d+)", path.name)
            if m:
                best = max(best, int(m.group(1)))
    return best


def stub_zh(skill: str, num: int, depth: int = 2) -> str:
    assets = "../" * depth + "assets"
    root = "../" * depth
    nn = f"{num:02d}"
    title = f"第{num}课（脚手架）"
    return f"""<!DOCTYPE html>
<html lang="zh-Hans">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="format-detection" content="telephone=no">
  <title>{title} — 清楚学英语</title>
  <meta name="description" content="周更脚手架：待填写。">
  <link rel="icon" href="{assets}/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{assets}/css/site.css">
  <link rel="alternate" hreflang="zh-Hans" href="{root}{skill}/lesson-{nn}/">
  <link rel="alternate" hreflang="en" href="{root}en/{skill}/lesson-{nn}/">
  <link rel="alternate" hreflang="x-default" href="{root}{skill}/lesson-{nn}/">
</head>
<body>
  <a class="skip" href="#content">跳到正文</a>
  <div class="sheet">
    <header class="top">
      <a class="brand" href="{root}">
        <span class="brand-name">清楚学英语</span>
        <span class="brand-note">成人笔记</span>
      </a>
      <nav class="lang" aria-label="语言">
        <span aria-current="page" lang="zh-Hans">中文</span>
        <span class="sep" aria-hidden="true">/</span>
        <a href="{root}en/{skill}/lesson-{nn}/" hreflang="en" lang="en">English</a>
      </nav>
    </header>
    <nav class="pages" aria-label="页面">
      <a href="{root}">首页</a><a href="{root}week/">六个月</a><a href="{root}lessons/">课文</a><a href="{root}method/">怎么学</a><a href="{root}listen/">听</a><a href="{root}speak/">说</a><a href="{root}read/">读</a><a href="{root}write/">写</a>
    </nav>
    <main id="content">
      <p class="eyebrow">{skill} · 第{num}课 · 脚手架</p>
      <h1>{title}</h1>
      <p>这是周更脚手架页面，还没有正式课文。请按仓库 README「怎样加一课」和同技能上一课的版式填写：练习门闩、再来一轮排词、相对路径、中英双语。</p>
      <h2>待办</h2>
      <ul>
        <li>写中文说明与英文原文（两边英文一致）。</li>
        <li>若是听力：用 espeak-ng（en-us、同一语速）生成 <code>assets/audio/listen-{nn}.wav</code>。</li>
        <li>更新 <code>{skill}/index.html</code>、<code>lessons/index.html</code> 与英文对应页的目录和数量。</li>
        <li>若需要可达路径：在 <code>week/catch-up/</code>（或新月路径）加上可打印清单。</li>
      </ul>
      <p class="actions"><a class="button button-quiet" href="{root}lessons/">课文索引</a></p>
    </main>
    <footer>
      <p>访问会按页面和时间计数，不记名字。 · MIT</p>
    </footer>
  </div>
  <script src="{assets}/js/visits.js" defer></script>
</body>
</html>
"""


def stub_en(skill: str, num: int, depth: int = 3) -> str:
    assets = "../" * depth + "assets"
    root = "../" * depth
    nn = f"{num:02d}"
    title = f"Lesson {num} (scaffold)"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="format-detection" content="telephone=no">
  <title>{title} — Clear English</title>
  <meta name="description" content="Weekly scaffold stub. Content still to write.">
  <link rel="icon" href="{assets}/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{assets}/css/site.css">
  <link rel="alternate" hreflang="zh-Hans" href="{root}{skill}/lesson-{nn}/">
  <link rel="alternate" hreflang="en" href="{root}en/{skill}/lesson-{nn}/">
  <link rel="alternate" hreflang="x-default" href="{root}{skill}/lesson-{nn}/">
</head>
<body>
  <a class="skip" href="#content">Skip to content</a>
  <div class="sheet">
    <header class="top">
      <a class="brand" href="{root}en/">
        <span class="brand-name">Clear English</span>
        <span class="brand-note">For adults</span>
      </a>
      <nav class="lang" aria-label="Language">
        <span aria-current="page" lang="en">English</span>
        <span class="sep" aria-hidden="true">/</span>
        <a href="{root}{skill}/lesson-{nn}/" hreflang="zh-Hans" lang="zh-Hans">中文</a>
      </nav>
    </header>
    <nav class="pages" aria-label="Pages">
      <a href="{root}en/">Home</a><a href="{root}en/week/">Six months</a><a href="{root}en/lessons/">Lessons</a><a href="{root}en/method/">How to learn</a><a href="{root}en/listen/">Listening</a><a href="{root}en/speak/">Speaking</a><a href="{root}en/read/">Reading</a><a href="{root}en/write/">Writing</a>
    </nav>
    <main id="content">
      <p class="eyebrow">{skill} · Lesson {num} · scaffold</p>
      <h1>{title}</h1>
      <p>Weekly scaffold page. Fill it using the previous lesson in this skill and the README “How to add a lesson” notes: practice gates, word-order round, relative URLs, zh + en.</p>
      <h2>Checklist</h2>
      <ul>
        <li>Write the Chinese notes and English lines (English identical on both sides).</li>
        <li>For listening: synthesize <code>assets/audio/listen-{nn}.wav</code> with espeak-ng (en-us, one speed).</li>
        <li>Update catalogs and counts on <code>{skill}/index.html</code>, <code>lessons/index.html</code>, and the English mirrors.</li>
        <li>If learners need a path: add a printable list under <code>week/catch-up/</code> (or a new month).</li>
      </ul>
      <p class="actions"><a class="button button-quiet" href="{root}en/lessons/">Lesson index</a></p>
    </main>
    <footer>
      <p>Visits are counted by page and time. No name is stored. · MIT</p>
    </footer>
  </div>
  <script src="{assets}/js/visits.js" defer></script>
</body>
</html>
"""


def write_if_absent(path: pathlib.Path, content: str) -> bool:
    if path.exists():
        print(f"skip existing {path.relative_to(ROOT)}")
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)}")
    return True


def main() -> int:
    current = max_lesson()
    if current < 1:
        print("No lessons found under listen/speak/read/write.", file=sys.stderr)
        return 1
    a, b = current + 1, current + 2
    print(f"Current max lesson: {current}. Scaffolding pair {a:02d}–{b:02d}.")
    print(f"pair_id={a:02d}-{b:02d}")
    created = 0
    for num in (a, b):
        for skill in SKILLS:
            created += write_if_absent(
                ROOT / skill / f"lesson-{num:02d}" / "index.html",
                stub_zh(skill, num),
            )
            created += write_if_absent(
                ROOT / "en" / skill / f"lesson-{num:02d}" / "index.html",
                stub_en(skill, num),
            )
    checklist = ROOT / "scripts" / f"CHECKLIST-lesson-{a:02d}-{b:02d}.md"
    if not checklist.exists():
        checklist.write_text(
            f"""# 周更脚手架清单 · 第 {a}–{b} 课

自动生成。不要合并进 main，除非课文已按现有版式写完。

## 内容

- [ ] 听 {a} / {b}：五句短文 + 练习门闩 + 排词；{a if a % 2 else '…'} 为「谁做了什么」、偶数课为「只补一个词」
- [ ] 说 {a} / {b}：跟读同一听力原文；三问自查 + 排词
- [ ] 读 {a} / {b}：约 220–320 词；代词三问 + 排词
- [ ] 写 {a} / {b}：改读过的一句；参考折着 + 四条清单 + 排词
- [ ] 听力 wav：`espeak-ng -v en-us -s 140 -w assets/audio/listen-NN.wav "…"`

## 导航与目录

- [ ] 更新 `listen|speak|read|write/index.html` 与 `en/...` 数量与列表
- [ ] 更新 `lessons/index.html` 与 `en/lessons/`
- [ ] 在 `week/catch-up/`（或新路径）加上可打印周清单，使新课可达
- [ ] 首页技能块数量如需要则同步

## 合并前

- [ ] 相对路径可用（不要用 `/week/` 这种根路径）
- [ ] 中英英文原文一致
- [ ] 不引入第三方脚本或密钥
""",
            encoding="utf-8",
        )
        print(f"wrote {checklist.relative_to(ROOT)}")
        created += 1
    else:
        print(f"skip existing {checklist.relative_to(ROOT)}")

    if created == 0:
        print("Nothing new to create (pair already present).")
        return 2
    print(f"Done. Created {created} file(s) for lessons {a:02d}–{b:02d}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
