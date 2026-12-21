# G-011 结果：营地、广场、荒路

- 新增 120 个事件并入 `docs/2.6/text/events.json`：town_square 56、camp_hearth 32、wild_roadway 32；合并后三区分别 70、44、46 个。
- 每区每个时段的低语 6–8 条；广场居民对话 30 条（含随时段变化）。
- 自检 `python -I -X utf8 tools/text/check_ow26.py` → OK。
- 说明：Gemini 写完文件后常在收尾回复时被额度限制挡住（退出码 3），文件本身完整，已按自检结果采用。
- 文风未逐句复核，请主线抽查。
- 提交：c0f4214
