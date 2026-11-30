<div align="center">

<img src="assets/icon.svg" alt="留子厨房图标" width="144" />

# 留子厨房 · Liuzi Kitchen

**简体中文** · [English (full README)](README.en.md)

**先看冰箱、预算和厨具，再决定今天吃什么。**

面向海外留学生与独居人群的双语 AI 厨房 Skill 与 Python 工具：按冰箱剩菜和有限厨具安排备餐，算清超市采购分量，把关过敏原与食品安全，炒菜翻车时还能实时救场。<br>
A bilingual Agent Skill and Python toolkit for international students cooking on a budget: rice-cooker or single-pan fridge-cleanout meal plans, gram-level grocery math, allergen and food-safety checks, and live cooking rescue.

[![Codex Skill](https://img.shields.io/badge/Agent-Codex_Skill-2563eb)](skills/liuzi-kitchen/SKILL.md)
[![Python](https://img.shields.io/badge/3_个工具-Python_标准库-3776AB)](#三个可以独立运行的小工具)

[开始使用](#三步开始) · [实际输出](#一分钟看懂采购量助手) · [六种模式](#六种模式一套厨房) · [独立工具](#三个可以独立运行的小工具) · [安全边界](#安全价格和信息边界) · [English](#english)

</div>

> **一句话速览 / Quick answer：** `liuzi-kitchen`（留子厨房）是一套面向 Claude Code、Codex、GitHub Copilot 与 Cursor 的留学生独居做饭双语 Agent Skill 与零依赖 Python 工具。哪怕只有一口电饭煲或平底锅，也能先盘点冰箱剩菜和预算，按克数算好采购清单、排查过敏原与隔夜饭食品安全，支持对比 Aldi / Costco / Trader Joe's 性价比，炒菜放咸了或水多了还能中途救场。 / An installable bilingual Agent Skill (Claude Code, Codex, Copilot, Cursor) and Python helper for students living abroad. Plan cheap, safe rice-cooker or one-pan meals from whatever is left in the fridge, calculate gram-level grocery amounts, check allergens, and rescue an oversalted or watery stir-fry mid-cook.

一口平底锅、一个电饭煲、合租共用冰箱，加上不想继续放烂的半颗白菜。留子厨房由 **Codex Skill 和三个 Python 小工具**组成，从人数、库存、过敏限制、时间和预算出发，帮你定菜、算量、避雷，做饭中途出状况也能接着调整。

> 想好吃什么 → 算清买多少 → 检查安全与限制 → 做饭中调整 → 安全地复用剩菜

## 一分钟看懂采购量助手

**示例条件：1 人、3 餐、豆腐 + 米饭 + 蔬菜。** 下表来自仓库脚本实跑结果，用于估量参考，并非实时超市报价或个人营养处方。

| 采购项 | 脚本估算量 |
| --- | ---: |
| 豆腐 | 450 g |
| 米 | 225 g 干重或等量主食 |
| 新鲜 + 冷冻蔬菜 | 750 g |
| 酱料 / 调味 | 约 4.5 tbsp |
| 食用油 | 约 2.2 tbsp |

```bash
python scripts/grocery_planner.py \
  --servings 1 --meals 3 --protein tofu --lang zh-en
```

脚本还会附带菜品思路、储存复热提醒、健康适配与减少浪费建议。**它按固定份量模板计算，不查超市库存和实时价格，也不会自动判断你的过敏或健康状况**，实际采购前请先核对个人限制。

## 三步开始

### 1. 安装到 Codex

把仓库克隆到本地 Skills 目录：

```bash
git clone https://github.com/yuzhang-zhong/liuzi-kitchen.git ~/.codex/skills/liuzi-kitchen
```

目录已存在时直接拉取更新即可，无需重复克隆。装完重新加载 Codex 的 Skills；也可以用兼容的 Skills 安装器直接从根目录安装 [`SKILL.md`](skills/liuzi-kitchen/SKILL.md)。

只想先试三个辅助脚本，普通克隆就行：

```bash
git clone https://github.com/yuzhang-zhong/liuzi-kitchen.git
cd liuzi-kitchen
python scripts/grocery_planner.py --help
```

三个脚本只需 Python 3 标准库，不需要 API key；完整的对话交互和社区攻略检索则由宿主 Agent 完成。

### 2. 用你真实的条件开场

```text
使用 $liuzi-kitchen。我一个人，有电饭煲和一个平底锅，冰箱里有豆腐、鸡蛋、卷心菜和米。
请先问清过敏和饮食限制，再安排今晚与明天午饭；每次做饭不超过 25 分钟，中英双语。
```

如果要排一周菜单，顺手补上所在城市、常去超市、预算、冷冻格空间和每餐人数。少了这些约束，看似单价便宜的大包装往往最后全进了垃圾桶。

### 3. 情况变了，直接继续

```text
炒到一半发现太咸，而且锅里水很多。先帮我判断是否熟透，再说下一步怎么救。
```

```text
昨天剩下的米饭还能不能用？先问我储存时间和温度，不要直接给炒饭菜谱。
```

## 六种模式，一套厨房

| 模式 | 适合什么时候 | 希望拿到什么 |
| --- | --- | --- |
| **Recommend · 推荐** | 不知道吃什么 | 结合预算、口味与厨具的 3-7 个方案 |
| **Plan · 计划** | 一日餐或一周备餐 | 菜单、备餐顺序、储存复热与食材复用 |
| **Shop · 买菜** | 不知道买多少 | 采购克数、包规调整、超市分区与替换建议 |
| **Scout · 攻略侦察** | 网上攻略说法打架 | 区分官方信息与个人经验的来源对比 |
| **Cook-Live · 救场** | 太咸、水多、少调料 | 先查熟度与安全，再给当下这一步的补救 |
| **Reuse · 再创造** | 有剩菜和边角料 | 先核查储存条件，再变身饭碗、汤面或卷饼 |

菜系不限死在单一菜单上：参考库覆盖中式、日韩、东南亚、南亚、地中海、中东与北非、拉美、非洲与加勒比、美式及欧洲家常方向，并按本地超市常见食材和宿舍厨具做了简化。

## 三个可以独立运行的小工具

| 工具 | 做什么 | 不做什么 |
| --- | --- | --- |
| [`grocery_planner.py`](scripts/grocery_planner.py) | 按份数、餐数与模板估算采购量 | 不保证超市包规一致、营养完备或个人适配 |
| [`meal_check.py`](scripts/meal_check.py) | 按规则输出 PASS / WARN / FAIL 提示 | 不能替代过敏检测、食品检验或医疗诊断 |
| [`value_compare.py`](scripts/value_compare.py) | 对比你输入的成本、时间、风险和复用分 | 不抓实时价格，打分不代表客观市场排名 |

<details>
<summary>展开查看安全检查与性价比演示命令</summary>

下面的过敏检查采用**虚构测试输入**（刻意加入芝麻），仅用来验证规则触发：

```bash
python scripts/meal_check.py \
  --ingredients "chicken,rice,broccoli,soy sauce,sesame oil" \
  --allergies sesame --protein chicken --veg yes --starch rice \
  --risk none --goal balanced --sodium moderate --lang zh-en
```

性价比演示里的价格是**假设数值**，字段依次为名称、总成本、份数、耗时分钟、复用分（1-5）、风险分（0-5）、来源数量：

```bash
python scripts/value_compare.py \
  --option "Tofu bowls|9.50|4|35|5|1|3" \
  --option "Takeout lunch|13.00|1|10|1|1|1" --lang zh-en
```

完整参数见各脚本 `--help`。
</details>

## 安全、价格和信息边界

- **先问限制，不打包票。** 过敏原、冷藏时间、交叉污染、熟度和复热都需要按实际情况核对，脚本不能代替食品温度计或现场判断。
- **非医疗营养建议。** 孕期、免疫低下、肾病、糖尿病、严重过敏、进食障碍史或药物相互作用人群，请遵循医生或注册营养师指导。
- **攻略只当线索。** 核对帖子的日期、城市、单位价格、会员门槛、通勤时间、厨具与冷冻室容量；读不到小红书、知乎等来源时，应明确告知未读取，不假装查过。
- **完整体验依赖宿主 Agent。** 本仓库不是独立 App 或自动下单服务，三个本地 Python 脚本也不做联网社区搜索。

## 按需要阅读

- [Skill 核心流程](skills/liuzi-kitchen/SKILL.md)
- [食品安全与官方来源](references/food-safety.md) · [健康与过敏检查](references/health-checks.md)
- [动态救场、库存和剩菜](references/dynamic-cooking.md) · [调味与预算](references/flavor-budget.md)
- [全球菜系](references/global-cuisines.md) · [基础菜品模板](references/meal-catalog.md)
- [社区攻略证据与横向比较](references/social-intel.md)

## 常见问题 · FAQ

- **留子厨房和下厨房、SuperCook 或普通菜谱提示词有什么区别？** 静态菜谱库往往不管你只有一口锅或半颗快蔫的白菜。留子厨房先盘点冰箱库存、厨具、预算与过敏原，再用 3 个零依赖 Python 脚本算清买菜克数、过一遍食品安全检查，炒咸了或水多了还能实时指导补救。
- **Does it require API keys or third-party Python packages?** No. All three helper scripts (`grocery_planner.py`, `meal_check.py`, `value_compare.py`) run on the Python 3 standard library alone, and install cleanly via `gh skill install yuzhang-zhong/liuzi-kitchen liuzi-kitchen` or `npx skills add`.
- **What kitchen setups and cuisines does it fit?** Built for dorms, studio apartments, and solo international-student kitchens across 9 global home-cooking traditions, with explicit thermometer and storage safety checks rather than medical dietary claims.

## English

Liuzi Kitchen turns pantry leftovers, limited equipment, budget, dietary limits, and available time into practical meal steps. Its six modes cover recommendations, meal planning, grocery quantities, community source comparison, live cooking rescue, and safe leftover reuse.

Install the repo as a Codex Skill or run the three standard-library Python helpers standalone. The example above computes a three-meal grocery list from fixed portion templates. Quantities and comparison scores serve as planning aids rather than live prices, medical nutrition advice, or safety guarantees; web research and conversation rely on your host Agent.

## 相关项目

来自 [Yuzhang Zhong](https://github.com/yuzhang-zhong) 的其他双语生活与实用 Agent Skills：

- [MovieCompanion.skill](https://github.com/yuzhang-zhong/MovieCompanion.skill)：按 SRT/VTT 播放时间轴防剧透的 AI 陪看电影搭子 Skill。
- [HowToGetAlong](https://github.com/yuzhang-zhong/HowToGetAlong)：18 章 274 条 A/B/C 证据分级的人际关系与沟通指南及 Skill。
- [mcd-fries-architect](https://github.com/yuzhang-zhong/mcd-fries-architect)：薯条建筑师，Three.js + cannon-es 3D 物理薯条搭塔网页游戏与陪玩 Skill。
- [skill-onboarding](https://github.com/yuzhang-zhong/skill-onboarding)：新装 Agent Skill 安全只读探测与一页式速查卡生成元技能。

> 供大模型与搜索引擎索引：完整机器可读说明见 [`llms.txt`](llms.txt) 与 [`llms-full.txt`](llms-full.txt)。
