# 第一世界「文字探索」参考研究（`research.md`）

> 用途：为《Ave Mujica · 假面回廊》第一世界大世界改版（G-006）提供机制与节奏参考。
>
> 边界说明：
> - 只借鉴《夜回》（日本一ソフトウェア，*Yomawari: Night Alone*）、《深夜回》（*Yomawari: Midnight Shadows*）及少量气氛向探索游戏的**机制、节奏与叙事载体**。
> - 人物、怪物、场景、文字、音效素材与专有符号**全部原创**，不引用原作台词或歌词。
> - 涉及本游戏现有结构的数据均核自 `ave_mujica_roguelike/index.html` 与 `README.md`（新建局 `owBegin()` 设 `OWW=192; OWH=144`，格宽 `OWT=16`，即约 `3072×2304` 像素；剧场为室内宅邸地图）。
> - 未查到或未取得官方准确数值的细节一律标注「**未查证**」，绝不编造。

---

## 一、《夜回》与《深夜回》探索设计要点

### 1. 手电与光照（揭示 × 暴露的双面工具）

- **机制事实**：
  - 手电筒是黑暗街道探索的核心工具，既用于照亮道路与地面遗落物，也用于显形许多平时不可见的怪异。
  - 光照存在风险权衡：向特定怪异照射可能招致注视或逼近，部分攻略建议在潜行避让时关闭光源。
  - 哪些特定怪异会因关灯而被规避的完整触发清单：**未查证**。
- **来源**：
  - 《夜回》官方介绍（nippon1.jp）：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGRSPf-aOdoYa7uLUMZoVf-A0EbbLzHvLJ5Zg8zZzCHaWeHyka8cjnQVqkIwrqro_-w-38wlJ-GGarb9jdKOa8dy1rW1NmFeYmabJ7_OVQPk7R5MGwHUCaJ8MfKv91aOQykVgXNcXBviWU=
  - RPG Site《夜回》评测：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEzW2Y6whjwHsnVDPeKrsKZGFf00h4qjVlEwNCwRk0sJza15lBCo8FotiX-rkCNKdNfYKgdPf9sf4wcmZBIZmoxWijFj8p0xmJgj0l2_GN2ms9OBWm3l1_EGuRg4CN2JhK-HLZBJRjEiew1Ekx-ILnFDHOyepI=
  - Steam 社区机制指南：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHdoHCT_rkVJzwMOmTO-PtmbA_SKXt7J1T2mHSzV6KjiUTfjiVbCbuSvu1C20Y0PkDXbBheMGtXEi9174l-b1Ybv_daaHgeF4yaVznYR6UDmrU927TceCix9-ScJHqcji1ZB0t8BlWfRJC3GtW8hPnHo3utqcg8)
- **在本游戏里可怎么借（原创化方向）**：提灯显影纸页，熄灯则降低徘徊影子的警觉。

### 2. 声音提示与静默留白（以环境音替代常驻配乐）

- **机制事实**：
  - 评测普遍指出《夜回》大多数时段**几乎没有传统背景音乐**，改以大量静默配合脚步声、虫鸣、自动贩卖机嗡鸣、故障路灯电流等孤立环境音塑造不安感。
  - 没有配乐提示危险时，玩家被迫依靠功能性音效判断周围状态。
  - 导演沟上侑关于环境音与静默配比的访谈原话全文：**未查证**。
- **来源**：
  - Nintendo Life 评测：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFYVEtau7XLKPc3Xhrx29kBw6du1ngjxeejOdrIFdRG7tFw_N4YVFSNfiqp60FcD3rSW2Uu08iBv-1pqLRsfTXzYGkP9TKWCieSTVzqrDVpqkj1R0-DS6-TGQifkYY_LwzmWwjkM2iHutTg5UlTrtLFWpZHBk17xt2KPXkR0yBW7MvC2cEIDhjuU-I3g==
  - Push Square 评测：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFDlgOf26bZqOYf-kRfsw1LU9DoBVIH2KfwZ4l-JkwUhDKibafwxftPdH4CTiKH8OoUbDRmCGzYaowyZ7vA6mM3v2UxF6972icOZKuydJCpuzWYaL90N7eUyjxzyviqx_Mqu8ianZCznEKg2VkgDU4FP_pRcA==
  - RPG Site 评测：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHJAIEGepT00cstuCAy0q0Ce2njh3a4LlkdeFIDKTtsWq4DdpzWFIFiC9jmacKdXbmxdiWP5Gr7Fitrl3OHM2m_CzS4Oldixvzr1R2Wu_X9XlhSMxcZ_-0-DHypemM5MYAY20pel8GHrdGQFuX8Jf9UqyKUuQ==
- **在本游戏里可怎么借（原创化方向）**：大世界压低配乐，仅留风声、鞋响与远方调音弦音。

### 3. 心跳与紧张表现（感知雷达 + 行动代价）

- **机制事实**：
  - 怪异接近时，画面脉动并响起随距离加速放大的心跳声，承担「非视觉预警雷达」的作用。
  - 心跳高涨会同时压缩冲刺耐力或减缓移动，使「察觉危险」与「逃脱难度」绑定在一起。
  - 心跳触发的精确距离阈值（米/像素）与移速衰减百分比：**未查证**。
- **来源**：
  - 日文维基百科《夜廻》：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFtmJvJZ4e2ldLbZUdC0iVc7BfPKMhPeLN6tXJ4NRtooz79xyEGD14MNGQvZlXJ6pkcg0xb7GR5zyIxjOmLhA_68jYXot1ZXnnVFD9p7HFCRh2VDYjGnoTsBQsz_5kg-psgBxCzNvk=
  - Yomawari Wiki（Heartbeat）：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGX5bRJHJmy3QBihaNqo-Zuh1o4-DBIK4NXxjyDIy1AHKVCOU5wEiheqSr3Hre-5hygRsSmKnk-CYhSgftGPhX0f_gs5kb6nNSnsNCPPXXypQb4hz6AmSaLHpXChxt6_2tjoA5U3rvn
  - Steam 社区机制指南：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHdoHCT_rkVJzwMOmTO-PtmbA_SKXt7J1T2mHSzV6KjiUTfjiVbCbuSvu1C20Y0PkDXbBheMGtXEi9174l-b1Ybv_daaHgeF4yaVznYR6UDmrU927TceCix9-ScJHqcji1ZB0t8BlWfRJC3GtW8hPnHo3utqcg8)
- **在本游戏里可怎么借（原创化方向）**：接近威胁改响节拍器心跳，奔跑耐力同步收紧。

### 4. 躲藏机制（有限视野的被动屏息）

- **机制事实**：
  - 无法迎战时，玩家需钻入路边草丛、看板等掩体隐藏身形，等待追逐者失去兴趣离开。
  - 躲藏期间画面变暗，附近威胁缩减为模糊脉冲状或红黑轮廓，迫使玩家在「看不全」的状态下凭节奏决定何时起身。
- **来源**：
  - 《深夜回》官方系统页（nippon1.jp）：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFFo_TyMr5T-9Vyn-5KahEph4UnoHIAA7xzgyvWeI76Gs5wAcM50AdXt5Bw4lNDKa8MLVTkGFDouLOmI6cOwzR9YVtFlQhrINk3_WK_F6Csvfg6me3EUwTzgl70iQfJsMpxb6HqHyXMoAG7-WQ==
  - Gaming Hell《夜回》分析：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQExTp65K6v3rB1Ybv_daaHgeF4yaVznYR6UDmrU927TceCix9-ScJHqcji1ZB0t8BlWfRJC3GtW8hPnHo3utqcg8
  - @wiki《夜廻》系统汇总：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGxvAxQySGWEeOg_J_gFVJ-8WUFL6ypWf0Md20l7q_ETFAYdRHvUxCCEDamV8zVO3bMvia6tYYuoLJQsUq7eckR_Ip7D7l4hoLhnHVMNveEZgXTAJkUOzo0UAl6Sjfq5gCy
- **在本游戏里可怎么借（原创化方向）**：躲进帷幕匣或戏服箱，仅见暗影脉冲经过。

### 5. 调查点与环境互动（两段式提示 + 轻解谜）

- **机制事实**：
  - 靠近可疑物体或隐藏拾取点时，角色头顶先浮现「？」提醒注意；进入可操作距离后变为「！」确认交互。
  - 《深夜回》在调查之外加入「推动/移动障碍物」开辟新路径，让探索具备轻微物理参与感。
- **来源**：
  - 《深夜回》官方操作页（nippon1.jp）：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEApk0hi51iAfZ4zLH-rlYBT0lxQDp6lUDFm-gHv1Bebhf_t6eyniNPg0pPyjTiF-qHBn_d83XqF-CNopwhvXTL6of3DJUwoKIGXeMUlwcRZVzkRoec8BfTXCPT0idSMjAF8YVIyTd41fU=
  - 《深夜回》官方系统页（nippon1.jp）：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFFo_TyMr5T-9Vyn-5KahEph4UnoHIAA7xzgyvWeI76Gs5wAcM50AdXt5Bw4lNDKa8MLVTkGFDouLOmI6cOwzR9YVtFlQhrINk3_WK_F6Csvfg6me3EUwTzgl70iQfJsMpxb6HqHyXMoAG7-WQ==
  - GBAtemp《深夜回》评测：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEvRqjh6s7R9xWi2RyrtvDK4iHqCE7tzdWes3BcJCV2UjLHhGs475pbAn3mjfwjyIpdWdZfdQaZgdzTGz2bqCKhGGEETVgQk8xpcxc8gALFP_0Dn9jQpMTrpbbN_2ukLgnmCe9rMjjXCMrJPfrNr30=
- **在本游戏里可怎么借（原创化方向）**：头顶先出微光菱形，靠近转成金色叹号再互动。

### 6. 地图事件密度与探索节奏（稀疏留白 × 空间缩放）

- **机制事实**：
  - 评测多以「刻意留白、事件稀疏、慢节奏」形容系列体验：不靠高频惊吓填满街巷，而是用空旷与偶尔出现的异常形成反差；缺点是部分试错死亡会打断气氛。
  - 《深夜回》将地图扩大为初代的**两倍以上**，并新增多种室内封闭场所，以「开阔室外漫游 ↔ 压抑室内箱庭」切换调节节奏。
  - 两作每张地图精确的调查点/事件数量与单位面积密度：**未查证**。
- **来源**：
  - 4Gamer《深夜回》评测/报道：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHsQqDPgwpvUeMjoJPvgVXkAk4MZysUkZEXYWNYQnKQB9H5tzfi1x_1vkyebSSukzId99ICghuCe-3Ixm3In_IzkcJIaJr1If5_KhjXlDPr2Ld7-TEgKFVJPsJVDhXl1hazfRGn3gh97OoI7w==
  - Cubed3《深夜回》评测：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGxQnLDvzkI822pDUZyaLZn6nqlpxXJ7xLIyvd_4GYjsW7M_RIpqKIvTlrcgJo0Dgd12pY5rrZZtvKw7BJANh5Y5rrZZtvKw=
  - Stack Up 评测：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFc8SaR-YA4HY3-TXnhSuBgiUAU3w4Go6BKRRKB8PWQ7gjQICUV9iL6_4leWldi4RLQWeUX9jO0IHW3vrSYmDU59syh8ZpRavi64UK2OBZ9xTwcsgblFxoDyXQCHQxNqO8a1ehwEsDgGo8F1ELKFLt6znCM=
  - VGamingNews 评测：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHiiXJU1IJwZyienJ_bO_U1ZC5hecJIKnf6t-zasyRQQIJQyPegQUvdnxPrKq5yNmcbtpckn-Eaapc9YTuGDJVXvevITGUOWF6IiihYgYOIVBXfusM-Eygf5-i1EMSCMv3NLYWVaSYJuHSDwB21_Qfmpgw85H6iT3aZSyKS-2w=
- **在本游戏里可怎么借（原创化方向）**：空旷道路配稀疏剧场线索，进剧场再骤然紧绷。

### 7. 收集物与文字片段叙事（低干扰的碎片拼图）

- **机制事实**：
  - 地面遗落物分为推进剧情的关键道具（KEY）与补充世界观的收集品（COLLECT）；后者会在据点陈列，给予探索正反馈。
  - 《深夜回》强化了支线事件与散落便条、日记等短文本，用居民与主角留下的片语侧面补完城镇往事，而非大段直白说教。
  - 初代收集品精确总数及每条文本的字数上限：**未查证**。
- **来源**：
  - 《深夜回》官方系统页（nippon1.jp）：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFFo_TyMr5T-9Vyn-5KahEph4UnoHIAA7xzgyvWeI76Gs5wAcM50AdXt5Bw4lNDKa8MLVTkGFDouLOmI6cOwzR9YVtFlQhrINk3_WK_F6Csvfg6me3EUwTzgl70iQfJsMpxb6HqHyXMoAG7-WQ==
  - @wiki《夜廻》落とし物说明：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQERw8YxvLTclxF9XRbuwqyrKIFAeMG2nptHV31P_R9JUdJZSbaiIFWuz7stdlTGVH1JhT0YjcjgtLEstd0qlwVYcYgZACS3wlssVWv22B45N3X_yZRnAyAxGoyzuMd05KD-VaABhw==
  - Gamerlando《夜廻》资料：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEPNwP7JS9auMGslRo6-gsacVaqdBpB70zkLBmvVG8qne9XuJr_pKXJpTlDNAMw3cKxI9P_-aZChQD-udjE-UmrUOoMByV_dHhlBmVE0NfWI549bQs=
- **在本游戏里可怎么借（原创化方向）**：残页、旧票与便签散落野外，回营火处可逐条翻读。

### 8. 无战斗时的压力来源（不可敌追逐者 + 分散注意力）

- **机制事实**：
  - 主角毫无攻击能力，多数敌对存在会造成极高惩罚（评测常概括为「一击即倒」），强迫玩家以观察、绕行与躲藏替代硬拼。
  - 可拾取小石子等投掷物制造声响诱饵，把追逐者引离狭窄必经之路；盐等道具用于特定怪异或谜题。
- **来源**：
  - Yomawari Wiki（overview）：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEV0gpyY-nnh8CcnwZSNN8GhNeX7SWCcjnJG_X_DlUzs30BaOCflGJihUrk7WdfOODBcI-ATYvpMcJVdWUCa3lbY-YwDsgoJROE-WzbMAZ-PxyJ2mj57jF4tv5jNXq-fepDGzk=
  - Steam 社区机制指南（Pebbles）：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHdoHCT_rkVJzwMOmTO-PtmbA_SKXt7J1T2mHSzV6KjiUTfjiVbCbuSvu1C20Y0PkDXbBheMGtXEi9174l-b1Ybv_daaHgeF4yaVznYR6UDmrU927TceCix9-ScJHqcji1ZB0t8BlWfRJC3GtW8hPnHo3utqcg8)
  - Steam 社区《深夜回》说明：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEsqX1FeMEcyJR9seGYcGGm721uSy61YWYqSIZGq1Q1pYeMjD2_78lVsqhzKxuudnRR8cviw304O7GEro3sKtf6pag02bHTpl91Uvulj_j1FekUAsxINIfdHxARvjMR7fxY9rGyhtjV0RuF_BuvemWD7Z6lCcy_iAd7khywKkNyA==
- **在本游戏里可怎么借（原创化方向）**：设极少数不灭影子，摇响铜铃或丢木屑引开它。

### 9. 安全点、存档点与被动构筑（喘息节点 + 降低重复跑图）

- **机制事实**：
  - 街头地藏像承担三大节点功能：即时存档、失误后重生点、已解锁节点间的快速移动，避免无战斗失败后的长距离挫败。
  - 《深夜回》新增护身符系统，出门前装备一枚获得探索被动（如增加携带量或改变与光/怪异的互动）。
  - 地藏像周边是否存在官方明文定义的「绝对免伤半径」：**未查证**。
  - 《深夜回》护身符精确总数与完整效果列表：**未查证**。
- **来源**：
  - Yomawari Wiki（Jizo Statue）：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF4X0r-ThEbOXQofrB1aLGbnsEzcIeaoPV715Q1jjXLwKnMOnjGk2Q5oZEOW_M1aNPjDNi3MLLsX9mqdXiK9dLaTOafwB0xz75PYNR_Io9iXByYXPWhNeQJ2BYJAK5WGgfISqs=
  - Yomawari Wiki（Charms）：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQExOhvaD2jw3oJDXsoaaSwxKsM3TPYlhCyvrLtUcSW8vKTjuzEAZOj9cJrJoDa8NgHWOsa-BsCDXHlTm6x-FTm1pVheItxGlc1x0LklJrkmvRl_n7p95QgFRSz8c0E=
  - Steam 社区护身符清单讨论：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGg-8s-BAkIYxSPvlduFxXiQjPmVs-B7MKeTiAWsXL9XeGFyg63E05iqeG60Zcw29R-g2cbiCLtnf1MlFTLak4_RdC0STN_DNeCSQqIx3bZFl4SaESlXQz4Ae6OonfE9uppUhX1kq2ZB3KdUC2CM0dCe_cggHiSisf05iYtwWQhZw==
- **在本游戏里可怎么借（原创化方向）**：以烛台灯站作存档与传送点，配假面挂饰微调潜行。

### 10. 多视角叙事与封闭室内切换（《深夜回》深化结构）

- **机制事实**：
  - 《深夜回》采用双主角交替推进，在彼此分离的状态下拼接同一场夜晚的碎片。
  - 进入洋馆、地下通道等室内时，地图常暂时隐藏或环境更逼仄，心理压力陡升。
- **来源**：
  - 日文维基百科《夜廻》系列条目：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEnoPxqGtXrehr9qnPureLXZW8u7eeCwrmpkohyXZMGbvj5JwRtxIxRnNwhZj8ILWOavgzI4914UHlHRe4wJdIqLk38K8_IXe27dhTd7ojaGQ49jmJzI6ehAEqHHqQ7_TSzzV9iNSFr8k4nKLJjmrc=
  - Yomawari Wiki（Midnight Shadows）：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEC5dWRl0pfbbmVYi0VHNhvuHUYhCa-KUbCHGtQJyTI84Mul4THjaFrSG4ztICyLSwyX9dVP5m9Y0aCzgPlxD8VP531ejdQ1hMAEOwFibZVTjWOSK69G_yIngnOVlWAloTZR7NlPGI_iQq3FfQ2yuw==
  - 4Gamer《深夜回》报道：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHsQqDPgwpvUeMjoJPvgVXkAk4MZysUkZEXYWNYQnKQB9H5tzfi1x_1vkyebSSukzId99ICghuCe-3Ixm3In_IzkcJIaJr1If5_KhjXlDPr2Ld7-TEgKFVJPsJVDhXl1hazfRGn3gh97OoI7w==
- **在本游戏里可怎么借（原创化方向）**：大世界保留总图，进剧场宅邸后隐去路线增压。

---

## 二、同类气氛向探索游戏补充参考

### 11. *Darkwood*：受限视锥与模糊环境音

- **机制事实**：俯视角下仍只渲染角色朝向的动态视锥，视野外仅留静态地形，动静威胁完全藏于阴影；配合难以分辨真伪的枝断声、风声与远嚎，用未知放大紧张。
- **来源**：
  - Epic Games Store 开发设计剖析：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFlQZ8ZT-BI-11EamsMYg8PYJb-zt-2ntrtQ-r4psld9DvquDMAEIs14G8lOBtlzbyTuSs9gXPy9y0hpDkvu0nzLx01TU2iWH2VMW0H1IfX_-r6xrw8vzmTsfiYVSvM3sdo_S21RqNGIpUfF9mUA2_fJlAQChYWj8LI-4f9LYn6W1dM97nznoJbo8zBBUanKN04T5WeNDFcVgIyG6B0Q3e3k2cwKJFPZg=
  - Game Developer 设计评论：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHjHTzT97KVKpKbGwodM0p6sA4l29tmwrrggc8LSBO19g7syItSEV6eu5qcENlXWcn6CrvNoevFl2nsviH083HNAqTFeZzcq2MZn2eGV_i0fVlfJfBNz-S7TithfLzho6aYA9Ql_muK_04UZ2UshhAdXvL3ufYtQyCcHuYO44qp1H-lWK9C4Ehi2Qze_qTFLWs07CULufZlnWZSN9Y-dQ==
- **在本游戏里可怎么借（原创化方向）**：夜里可收窄朝向光锥，树影外只留脚步与琴声。

### 12. *Oxenfree*：去战斗化与行走中叙事

- **机制事实**：制作团队原型期曾测试驱灵武器，后因破坏气氛而全部砍掉；改用「边走边聊」取代打断节奏的过场，并以调频沟通替代攻击来互动超自然现象。
- **来源**：
  - 英文维基百科 *Oxenfree*：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGagAMF2OromPdkfxYI9QV5ninrHXMT9ZPmmD4XrXONTS4448VwgxJ2DY0pzSoPDHPigK4u5USHmakHG18M4byFl_InxI_ukeTKVanNmePnMaRhuKQjj7MtI9GIWw==
  - GDC 演讲（Sean Krankel）：https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHUZdXMfUPcICtR56pzUti2VUTFM_wUzCWeePkkV51Wvq-XRCpDOqsbvQjLKlibBpsYH6eYQSAOra0ND9d5eBsvrMruT0HKzbXV6MH5OrlPF5FZXo6EhbNBP3vHI1qzU8N-
- **在本游戏里可怎么借（原创化方向）**：同行同伴边走边插短句，留声机调频解开封锁门。

---

## 三、严禁照搬清单（原创防火墙）

| 类别 | 不得照搬的具体内容 | 本作替代方向（符合 Ave Mujica 哥特舞台气质） |
| --- | --- | --- |
| **人物** | 幼女、失踪的姐姐、爱犬、双胞胎/闺蜜双主角人设与外观 | 沿用 Doloris、Mortis、Timoris、Amoris、Oblivionis（便服：三角初华、若叶睦、丰川祥子） |
| **怪物** | 都市传说妖怪（百目、剪刀鬼、道路灵、人面犬、影子小孩等）外形与名字 | 原创舞台意象：空席守夜影、失拍提线影、无声观众群 |
| **场景** | 昭和小镇、学区、便利店/自动贩卖机街道、山神社、废弃水库/隧道 | 沿用第一世界四地貌（血色森林、沉没海岸、金麦谷、雾都旧城）与五座剧场（烛火之厅、鸦羽回廊、泪之水底、荆棘庭园、假面舞台） |
| **文字** | 《夜回》《深夜回》的任何台词、日记、便条文案、标题口号；Ave Mujica 原作台词与歌词 | 全部原创短句（每句 ≤30 字，道具与地标名 4–6 字） |
| **符号与道具** | 红色地藏像、日本御守、投掷小石子+粗盐组合、校服背包+黄灯手电外观 | 烛台灯站、假面挂饰、铜铃/碎乐谱木屑、哥特提灯 |
| **音效** | 原作心跳采样、虫鸣/踏切/贩卖机音频、原声素材 | WebAudio 实时合成或原创录制氛围音（风、木屐/高跟、琴弦共鸣） |

---

## 四、可靠性与方向评估

### 资料可靠性分层

- **高（官方页面与主流维基/专业评测交叉确认）**：手电揭示与风险权衡、心音雷达与行动限制、草丛/看板躲藏、`?`/`!` 渐进提示、推物开路、静默无常驻 BGM、地藏像存档/重生/传送、护身符存在、地图扩大至两倍以上与室内探索、*Darkwood* 视锥设计、*Oxenfree* 去武器化与边走边聊。
- **中（社区指南/玩家整理，方向可信但缺官方参数）**：关灯避敌细节、投掷诱饵数量上限、便条与收集品分类表现。
- **低 / 未查证（本次共 7 项）**：
  1. 两作每张地图精确事件/调查点数量与密度统计；
  2. 心跳距离阈值与移速衰减精确百分比；
  3. 《夜回》收集品总数与单条文本字数上限；
  4. 《深夜回》护身符精确总数与完整效果清单；
  5. 地藏像周边是否具备绝对免伤半径的官方定义；
  6. 导演沟上侑访谈中有关恐惧曲线与密度的原话全文；
  7. 《夜回》初代关灯避敌的具体怪异触发清单。

### 与本游戏现有架构的契合度评估

- **优势**：`index.html` 第一世界已有昼夜与光晕系统、室内屋宅与五座剧场宅邸（`thEnter` / `thBuild`）、委托簿「空白的节目单」（`OWQM`）、大量可互动摆设（钢琴、穿衣镜、留声机、望远镜、海报墙等），且剧场已是独立战斗关，**天然适合「大世界零攻击纯探索 + 剧场激烈战斗」的双节奏切换**。
- **核心风险**：
  1. **跑图枯燥风险**：`192×144` 格地图面积很大，若拿掉战斗后文字密度不够或地标引导太弱，容易显得空荡；需靠「可伐木开路 + 密集调查碎片 + 烛台传送节点」兜底。
  2. **挫败感风险**：若直接照搬「一击即倒」且缺少近距离烛台重生点，移动端玩家流失会很高；建议大世界改用「被捉后退回最近灯站 + 损失少许花瓣或气氛惊吓」，避免重开一整局。
  3. **氛围撕裂风险**：既有「夜行机车 + 音响」偏轻快竞速，与哥特静默氛围存在张力；后续 `plan.md` 需明确机车在大世界改版中的定位（如静音滑行或仅限主路）。
  4. **手机操作限制**：横屏触屏键位已较紧凑，增加「熄灯/躲藏/投掷引开」时宜并入情境互动键，而非堆砌新常驻按钮。
