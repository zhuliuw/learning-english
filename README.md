# 清楚学英语

给已经工作的中文使用者的成人笔记。静态网站，默认中文，右上角可以换成英文。没有账号，没有后端。访问会按页面和时间计数，不记名字。

## 在本地查看

在仓库根目录执行：

```bash
python3 -m http.server 8000
```

浏览器打开 <http://localhost:8000/>。

若要和线上一样带 `/learning-english/` 前缀，可在上一级目录挂符号链接后再开服务器，例如：

```bash
mkdir -p /tmp/le-serve
ln -sfn "$PWD" /tmp/le-serve/learning-english
python3 -m http.server 8000 --directory /tmp/le-serve
```

然后打开 <http://localhost:8000/learning-english/>。

请用本地服务器打开，不要直接双击 HTML。页面、样式、音频和语言切换都写成相对路径，所以同一套文件放在仓库根目录，或放在 `/learning-english/` 下面，都能打开。直接双击文件时，目录链接不一定找得到页面。

## 现在有什么

- 首页：主按钮进 [第一个月](week/month-01/)，也可看 [六个月总表](week/)
- [六个月](week/)：二十四周安排，分第一个月到第六个月。每一周听、读、说、写各一次，再留一天休息或只看一个修改点。月页和周页适合打印；勾选写在纸上，不存在网站里
- [本周补课 / 第 25–28 周](week/catch-up/)：六个月做完后的四周补课，链到第二十五到第二十八课
- [课文](lessons/)：已经有的课，链到各课
- [怎么学](method/)：一课只做一件事，做完只留一个修改点
- [听](listen/)：二十八段不到一分钟的音频。听完用中文说出谁做了什么，或第二遍只补一个词。原文默认折着
- [说](speak/)：二十八课跟读，用的是听过的句子。用自己的手机录音，网站不接收
- [写](write/)：二十八课。从读过的句子换一个自己的细节，对照四条清单。写在课文页的框里，不打分
- [读](read/)：二十八课，每篇大约 220–320 个词。前两课找谁在做什么，后二十六课看代词指回谁。没有词表，也没有音频

英文是同一套页面，放在 `en/` 下面。课文里的英文原文两边相同，说明按各自的语言写。

听力文件在 `assets/audio/`，全站只用 wav。句子是本站写的。声音用 espeak-ng 的美国英语、同一语速合成，可再分发。不是教科书、歌曲或影视录音。页面上没有变速控件。

课文页上可以写下这一课的答案，或给口语的三问自己做标记。字和标记只留在这次浏览的浏览器里，用本站的 `assets/js/practice.js`。不上传，不打分，也没有账号。听力要先写了，才能打开原文和核对。听的二十八课、读的二十八课、说的二十八课和写的二十八课，写完或标完可以再来一轮：把这一课里的四五个词按原句点回去。阅读要先写下三问，口语要先标完三问，写作要先写下改过的那一句。对错只显示在这一页，不记分，也不上传。

页面不加载外部字体。访问次数由本站的 `assets/js/visits.js` 送出，不嵌入第三方脚本。

## 访问次数

GitHub Pages 不能把访问记在仓库里，也跑不了服务器。每一页打开时，`assets/js/visits.js` 向 Abacus 发一次请求。请求里只有页面路径和打开时间。不需要账号，也没有密钥。

次数记在命名空间 `zhuliuw-learning-english` 下面，一页一个数字。地址里的 `/learning-english/` 会先去掉，再按页面计数，这样和仓库根目录打开时是同一页。Abacus 不保留每一次的时间列表，只保留这个数字。网站上不放次数，也不放打开计数器的链接。

主人看次数：https://abacus.jasoncameron.dev/get/zhuliuw-learning-english/home

其他页把路径里的斜线换成连字符，首页的键是 `home`。听第一课是 `listen-lesson-01`。

不收集名字、账号、课文里写下的字、口语录音、再来一轮的对错。练习答案仍只留在这次浏览的浏览器里。Abacus 作为接收请求的服务器，看得到这次网络连接。

<https://zhuliuw.github.io/learning-english/> 仍然是静态页面。在有别的主机之前，它不会自己存一份访问记录。不要为了次数去改 GitHub Pages 的设置。

## 在线地址

发布地址是 <https://zhuliuw.github.io/learning-english/>。

<https://zhuliuw.github.io/> 是另一个用户站点，和这个仓库分开。不要改那个仓库来发布这里的页面。

## 以后

内容按阶段加，不一次铺开整门课：

1. 听力：已经有二十八段短音频
2. 阅读：已经有二十八课，每篇大约 220–320 个词。前两课找谁在做什么，后二十六课看代词指回谁
3. 口语：已经有二十八课跟读。录音留在自己的手机里，不上传
4. 写作：已经有二十八课。从读过的句子换一个自己的细节，对照清单，不打分
5. 六个月二十四周安排、本周补课（第 25–28 周）和课文索引：已经有了。每月四周各有听、读、说、写各一次，外加一天休息或只看修改点。第一个月用 1–4 课，第二个月用 5–8 课，第三个月用 9–12 课，第四个月用 13–16 课，第五个月用 17–20 课，第六个月用 21–24 课；补课用 25–28 课

每一阶段仍然是静态页面，没有账号。

## 怎样加一课

- 新课用目录，例如 `read/lesson-02/index.html`，并同时加上 `en/read/lesson-02/index.html`
- 英文原文两边保持一致；说明文字按该页语言重写
- 更新该技能的目录页。首页如果还写着「没有课」，改掉那一句
- 不加重框架，不放第三方脚本。新课沿用 `assets/js/visits.js`，页面上不要放次数，也不要放计数器链接
- 若是听力课，音频仍用 wav，放在 `assets/audio/`，并沿用同一种读法（`espeak-ng -v en-us -s 140`）
- 新链接按该页所在目录写相对路径，不要写成 `/week/` 或 `/assets/` 这种从网站根目录起的地址
- 也可用脚手架：在仓库根目录执行 `python3 scripts/scaffold-next-pair.py`，会按当前最大课号生成下一对（两课）空目录与清单

## 每周自动脚手架（GitHub Actions）

仓库带有工作流 [`.github/workflows/weekly-lesson-scaffold.yml`](.github/workflows/weekly-lesson-scaffold.yml)：

- **触发**：每周一 00:00 UTC（`cron: 0 0 * * 1`），也可在 Actions 里手动 `workflow_dispatch`
- **做什么**：运行 `scripts/scaffold-next-pair.py`，推送分支并打开**草稿** PR，标题为「周更：下一课脚手架」。**不会自动合并**
- **权限**：Settings → Actions → General → Workflow permissions，勾选 **Read and write permissions**，并允许创建 Pull Request。工作流只用默认 `GITHUB_TOKEN`，**不需要**额外 secrets
- **启用**：GitHub.com 上该仓库的 Actions 需处于启用状态；若 fork 过来，可能要在 Actions 页点允许工作流
- 若同课号脚手架已存在，工作流会跳过，不重复开 PR

## English

A static notebook for adults who use Chinese and are learning English. Chinese is the default; use the language link for the same page in English. No login and no backend. Visits are counted by page and time. No name is stored. The home page’s main button opens month 1; the six-month map lists all twenty-four weeks, plus catch-up weeks 25–28. Each week, listen, read, speak, and write once each, then rest or review one change. A lesson index links to every lesson already on the site. What is here: that six-month path, catch-up, the index, a method page, twenty-eight reading lessons of about 220–320 words, twenty-eight short listening clips, twenty-eight speaking lessons that shadow those same lines, and twenty-eight writing lessons that each change one sentence from a passage already on the site. Recordings stay on the learner’s phone. Week ticks stay on paper. Month 1 uses lessons 1–4 of each skill; month 2 uses lessons 5–8; month 3 uses lessons 9–12; month 4 uses lessons 13–16; month 5 uses lessons 17–20; month 6 uses lessons 21–24; catch-up uses 25–28. On a lesson, the learner types an answer or marks the three speaking checks. That stays in the browser for the visit, in `assets/js/practice.js`. It is not uploaded, it is not scored, and there is no account. A listening check stays folded until the learner has written. On the twenty-eight listening lessons, the twenty-eight reading lessons, the twenty-eight speaking lessons, and the twenty-eight writing lessons, a short extra round asks the learner to tap four or five words from that lesson back into order. A reading round waits until the three answers are written. A speaking round waits until the three checks are marked. A writing round waits until the rewritten sentence is written. The yes or no stays on the page. It is not stored as a score, and it is not uploaded. The reading lessons have no word lists. The clips are original sentences spoken with espeak-ng (US English, one speed) and stored as wav under `assets/audio/`. Serve the repo root with any static file server, then open the site root. The same relative links also work when the repo is published at <https://zhuliuw.github.io/learning-english/>. The user site at <https://zhuliuw.github.io/> is separate.

GitHub Pages cannot store the visit log and cannot run a server. `assets/js/visits.js` sends the page path and the time to Abacus (`abacus.jasoncameron.dev`, namespace `zhuliuw-learning-english`). No account and no key. Abacus keeps one number per page, not each timestamp. A path under `/learning-english/` is counted as the same page without that prefix. The site does not show the numbers and does not link to the counter. Owner reads the counts: https://abacus.jasoncameron.dev/get/zhuliuw-learning-english/home — other pages use the path with slashes turned into hyphens; the home key is `home`, and listening lesson 1 is `listen-lesson-01`. Names, accounts, typed answers, recordings, and the word-order result are not sent. Abacus can see the network connection. <https://zhuliuw.github.io/learning-english/> stays the static copy until there is another host. Do not change GitHub Pages settings for this count.

## License

MIT. See [LICENSE](LICENSE).
