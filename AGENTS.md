# 协作说明（给参与开发的 AI 与开发者）

本仓库里的《Ave Mujica 假面回廊》游戏在 `ave_mujica_roguelike/`。动手之前请先读完这份说明。
（`claude_film/`、`only_now/` 是别的项目，和游戏无关，不要改。）

## 1. 连接仓库

- 仓库：`https://github.com/eddy030311/eddy`
- **开发分支：`ccr-c076de76-bzdhf1`**（游戏代码在这里；仓库默认分支是影片项目，没有游戏）
- `release` 分支：已安装的安卓 / Windows 版从这里拉在线更新，**只能用发布脚本改，不要手动改**

```
git clone -b ccr-c076de76-bzdhf1 https://github.com/eddy030311/eddy.git
cd eddy
```

只要最新内容、不要历史（仓库约 1 GB）时，加 `--depth 1`。

## 2. 多人同时工作的规矩

1. **每个 AI 在自己的分支上做**，不要直接改开发分支：
   ```
   git fetch origin ccr-c076de76-bzdhf1
   git checkout -b ai-<名字>-<任务> origin/ccr-c076de76-bzdhf1
   ```
2. 做完后先合并最新的开发分支、确认没坏，再合并回去：
   ```
   git fetch origin ccr-c076de76-bzdhf1
   git merge origin/ccr-c076de76-bzdhf1
   ```
3. **不要强推（`--force`）**，推送被拒时先 fetch、合并，再推。
4. **同一时间只有一个人发布**（见第 5 节）。以前两边同时改同一个分支、同时发布，互相覆盖过一整版。
5. 提交前看一眼 `git status`，不要提交 `dist/*.zip`（已在 .gitignore）、密钥或个人文件。

## 3. 项目主人的规矩

- 一律用中文回复。
- **只有主人说「热修复」「直接发布」或指定版本号时才发布**，其余改动只提交到分支。
- **「假面之下」（第二世界）不要动**，除非主人明确要求。
- **大众版**（`tools/public/build_public.sh`，包名 `com.avemujica.corridor`）固定为 v1.0.0，里面不能有任何能找回这个仓库的东西（网址、仓库名、更新日志），只在主人要求时重建。
- 提交信息不要写 AI 模型的型号。

## 4. 代码结构

- 整个游戏是一个文件：`ave_mujica_roguelike/index.html`，里面有两个内联 `<script>`，**全局变量在两个 script 之间共用**（新增全局名前先搜一下有没有重名）。
- 资源：`assets/`（人物图、`assets/mk/` 是 Mujica「假面之王」的逐帧图集、`assets/music/` 录制配乐）、`vendor/`（three.js 等）。
- 第一世界是开放大世界：`owGen()` 生成、`owPaint()` 绘制、`owBegin()` 开局；剧场 `thEnter()`；面具店 `owShop()`；委托 `owq*`；机车与音响 `veh*` / `radio*`。
- 最终 Boss 假面之王：`spawnMK()` / `updMK()` / `MKACT` / `mkDown()` / `drawMK()`；它的舞台 `mkStageOn()` / `mkStageBg()` / `mkStageObs()` / `mkStageUnder()` / `mkStageOver()`。图集用 `tools/mk/slice_mk.py` 从 `tools/mk/src/` 切出来。
- 过场：`playCut()` 播放，第一世界的电影化画面在 `cineCut()`；开场短片 `epicPlay()`。
- 当前没有药水、食物和道具栏（`NOITEMS=1`）。
- 每个版本做了什么写在 `ave_mujica_roguelike/README.md`（最新的在最上面）。

## 5. 检查与发布

**改完必做的检查**
- 语法：把两个内联 script 抽出来各跑一次 `node --check`（注意：这查不出两个 script 之间的全局重名）。
- 实际跑一局：用 Playwright 打开 `file:///…/ave_mujica_roguelike/index.html#skip`，执行 `auInit();OWLAST=1;WORLD=1;startRun(0,{ow:1})` 开局，确认没有报错。
  - 无头 Chromium 加参数 `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader`。
  - 弹窗有约 260 ms 的防误触，脚本点击前先执行 `MODAL_T=-1e9`。

**发布（热修复）——只有主人要求时才做，且同一时间只有一个人做**
1. 看 `release` 分支上的版本：`git fetch origin release && git show FETCH_HEAD:ave_mujica_roguelike/update/manifest.json`
2. 把 `ave_mujica_roguelike/update/version.json` 的 `"v"` 改成**比它大**的数（否则已安装的游戏不会更新）。
3. 在 `ave_mujica_roguelike/` 里执行：
   ```
   python3 android/update_fonts.py
   bash tools/release/release.sh --same
   bash android/build.sh          # 安卓 APK → dist/AveMujica.apk
   bash tools/desktop/build.sh    # Windows → dist/AveMujica-Windows-x64.zip（太大，不进 git）
   ```
4. 在 README 记下这次的改动，提交并推送开发分支。

已安装的开发版会在启动时和每 30 分钟去 `release` 分支检查一次，看到更高的版本号就会更新。

## 6. 当前状态

- 线上版本：v70（2.5.0）。曾做过的 v3.0（7200×7200 向心大世界、60 张假面等）已经撤回，历史里还找得到（提交 `be802e9`）。
