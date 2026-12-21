# C-007 手札图鉴界面 · 结果

线：C 线，分支 `ai-claude-2.6-c`。

## 交付

- `index.html`：CSS 区块加 `#ow26Book` 一组样式；JS 区块加 `ow26NotesOpen` / `ow26NotesClose` / `ow26NotesDraw` / `ow26NotesRead` / `ow26NotesData`、`OW26SETS`、`OW26KIND`、纸纹 `ow26Paper()`（第一次打开时生成一次，存成 data URL）。
- 截图：电脑 `docs/2.6/art/C-007.png`（大世界组：已收集 / 未收集剪影 / 未解锁的幕后），手机 `docs/2.6/art/C-007-phone.png`（阅读页，纸纹底 + 插画位，用的是 P 线的 `note_letters` 插画）。
- 预览：`tools/ow26/preview.html?shot=c007`（`&s=th2` 看集齐一组，`&m=phone` 手机阅读页）。`extract.py` 会在 `docs/2.6/text/notes.json`（G-014）存在时用它做假数据，否则从 2.4 的 events.json 抽文档类事件凑 40 篇。

## 接口（给 X-018）

- `ow26NotesOpen(onClose)`：暂停菜单「手札」按钮调用；全屏盖在暂停菜单上（z-index 60），Esc / 返回键先退阅读页再关闭；关闭时调用 `onClose`。
- 数据 `OW26NOTES`：
  ```
  {notes:[{id,set,title,kind,body,region?,img?}],
   bts:{<set>:{title,body}}  或 [{set,title,body}],
   got:[已收集的 id] 或 Set}
  ```
  也可以只给 notes 数组；没有 `got` 时读永久存档 `amj_notes`（数组或 `{id:1}` 都认）。
  - `set`：`world`（大世界）、`th1`–`th5`（五座剧场：烛火之厅、鸦羽回廊、泪之水底、荆棘庭园、假面舞台）；其他 id 会排在后面，用 id 当组名。
  - `kind`：diary / score / poster / letter / archive（或直接写 日记 / 乐谱 / 海报 / 信件 / 档案）。
  - `body` 用换行分段；`img` 写 `note_letters` 这类名字会取 `assets/ow26/<名>.png`，写路径就照用；图片读不到时插画位自动拿掉。
- 未收集：只显示编号和模糊的剪影标题，不能点。集齐一组：组名后面出现 ✦，列表末尾的「幕后」变成可读（暗红底金字的另一种阅读页）。
- 翻页、切组时 `S.p('page26')`。

## 检查

- 两段 `node --check` 通过；无头 Chrome 电脑 1280×720 与手机 390×844 各跑一次，无报错。

## 已知

- 外观等主人看两张截图。
- 集组的「面具店外观奖励」只由 X 线发放，这里不显示奖励内容；如果要在幕后页写出奖励名，给 `bts` 加个字段，我再补一行显示。
