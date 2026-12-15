<div align="center">

<img src="assets/icon.svg" alt="留子厨房图标" width="144" />

# 留子厨房 · Liuzi Kitchen

**先看冰箱、预算和厨具，再决定今天吃什么。**

**简体中文** · [English](README.en.md)

[![Codex Skill](https://img.shields.io/badge/Agent-Codex_Skill-2563eb)](skills/liuzi-kitchen/SKILL.md)
[![Python](https://img.shields.io/badge/3_个工具-Python_标准库-3776AB)](#独立工具与参考文档)

[六种模式](#六种模式一套厨房) · [三步开始](#三步开始) · [采购量示例](#采购量示例) · [安全与边界](#安全价格和信息边界)

</div>

一口平底锅、一个电饭煲、合租共用冰箱，加上不想继续放烂的半颗白菜。

多数菜谱默认你调料齐全、锅具够用、时间充裕，实际海外留学生或独居做饭时，真正卡住人的往往是清冰箱凑一顿饭、按克算买菜免得大包装放坏、炒菜太咸救场，以及判断隔夜饭安全。留子厨房把双语 Agent Skill（兼容 Codex、Claude Code 等）和三个零依赖的 Python 小工具合在一起，哪怕只有电饭煲和平底锅，也能从人数、冰箱库存、过敏限制、时间和预算出发，陪你把一顿饭从日常备餐、买菜一直照顾到剩菜复用。

> 想好吃什么 → 算清买多少 → 检查安全与限制 → 做饭中调整 → 安全地复用剩菜

[一个人做三顿饭，豆腐和米到底买多少？](https://yuzhang-zhong.github.io/liuzi-kitchen/zh/)

[大包单价低就划算吗？](https://yuzhang-zhong.github.io/liuzi-kitchen/zh/#unit-cost) 假设 300 克卖 3 元，500 克卖 4 元。若只能用掉 300 克，同样几顿饭大包多花 1 元。把实际份数和复用机会填入 value_compare.py，价格自行提供。

## 六种模式，一套厨房

| 模式 | 适合什么时候 | 你会拿到什么 |
| --- | --- | --- |
| **Recommend · 推荐** | 不知道吃什么 | 结合预算、口味与厨具的 3 到 7 个方案 |
| **Plan · 计划** | 一日餐或一周备餐 | 菜单、备餐顺序、储存复热与食材复用 |
| **Shop · 买菜** | 不知道买多少 | 按克算买菜、包规调整、超市分区与替换建议 |
| **Scout · 攻略侦察** | 网上攻略说法打架 | 区分官方信息与个人经验的来源对比 |
| **Cook-Live · 救场** | 炒菜太咸救场、水多、少调料 | 先查熟度与安全，再给当下这一步的补救 |
| **Reuse · 再创造** | 清冰箱剩菜、核查隔夜饭安全 | 先核查储存条件，再变身饭碗、汤面或卷饼 |

菜系不限死在单一菜单上。参考库覆盖中式、日韩、东南亚、南亚、地中海、中东与北非、拉美、非洲与加勒比、美式及欧洲家常方向，并按本地超市常见食材和宿舍厨具做了简化。

## 三步开始

### 1. 安装到 Codex

把仓库克隆到本地 Skills 目录：

```bash
git clone https://github.com/yuzhang-zhong/liuzi-kitchen.git ~/.codex/skills/liuzi-kitchen
```

目录已存在时直接拉取更新即可，装完重新加载 Codex 的 Skills；兼容的 Skills 安装器也可以直接从根目录安装 [`SKILL.md`](skills/liuzi-kitchen/SKILL.md)。如果只想先试试三个本地小脚本，普通克隆后执行 `python scripts/grocery_planner.py --help` 即可，只需要 Python 3 标准库，不需要 API key。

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

<a id="一分钟看懂采购量助手"></a>
## 采购量示例

以 **1 人、3 餐、豆腐 + 米饭 + 蔬菜** 为例，下面来自仓库脚本实跑输出（仅供估量参考，非实时超市报价或个人营养处方）：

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

脚本还会附带菜品思路、储存复热提醒、健康适配与减少浪费建议。它按固定份量模板计算，不查超市库存和实时价格，也不会自动判断你的过敏或健康状况，采购前请先核对个人限制。

## 安全、价格和信息边界

- 过敏原、冷藏时间、交叉污染、熟度和复热都需要按实际情况核对，脚本和对话都不能代替食品温度计或现场判断。
- 本项目不提供医疗营养建议。孕期、免疫低下、肾病、糖尿病、严重过敏、进食障碍史或药物相互作用人群，请遵循医生或注册营养师指导。
- 网上攻略只当线索，记得核对帖子日期、城市、单位价格、会员门槛、通勤时间、厨具与冷冻室容量；读不到小红书、知乎等来源时应明确说明未读取，不假装查过。
- 完整的对话交互和联网检索依赖宿主 Agent。本仓库不是独立 App 或自动下单服务，三个本地 Python 脚本均离线运行。

<a id="三个可以独立运行的小工具"></a>
<a id="按需要阅读"></a>
## 独立工具与参考文档

<details>
<summary>三个本地 Python 辅助脚本与参考资料清单</summary>

仓库包含三个只用 Python 3 标准库的独立脚本：

| 工具 | 做什么 | 不做什么 |
| --- | --- | --- |
| [`grocery_planner.py`](scripts/grocery_planner.py) | 按份数、餐数与模板估算采购量 | 不保证超市包规一致、营养完备或个人适配 |
| [`meal_check.py`](scripts/meal_check.py) | 按规则输出 PASS / WARN / FAIL 提示 | 不能替代过敏检测、食品检验或医疗诊断 |
| [`value_compare.py`](scripts/value_compare.py) | 对比你输入的成本、时间、风险和复用分 | 不抓实时价格，打分不代表客观市场排名 |

过敏检查示例（采用刻意加入芝麻的虚构输入验证规则触发）：

```bash
python scripts/meal_check.py \
  --ingredients "chicken,rice,broccoli,soy sauce,sesame oil" \
  --allergies sesame --protein chicken --veg yes --starch rice \
  --risk none --goal balanced --sodium moderate --lang zh-en
```

性价比对比示例（采用假设价格；字段依次为名称、总成本、份数、耗时分钟、复用分 1 到 5、风险分 0 到 5、来源数量）：

```bash
python scripts/value_compare.py \
  --option "Tofu bowls|9.50|4|35|5|1|3" \
  --option "Takeout lunch|13.00|1|10|1|1|1" --lang zh-en
```

延伸参考：
- [Skill 核心流程](skills/liuzi-kitchen/SKILL.md)
- [食品安全与官方来源](references/food-safety.md) · [健康与过敏检查](references/health-checks.md)
- [动态救场、库存和剩菜](references/dynamic-cooking.md) · [调味与预算](references/flavor-budget.md)
- [全球菜系](references/global-cuisines.md) · [基础菜品模板](references/meal-catalog.md)
- [社区攻略证据与横向比较](references/social-intel.md)

</details>

<details>
<summary>English overview & common scenarios</summary>

### Bilingual International Student Budget Cooking & Rice-Cooker Skill

**Liuzi Kitchen** (`liuzi-kitchen`) is a bilingual Chinese/English Agent skill and zero-dependency Python toolkit designed for international student solo living, dorm kitchens, and budget cooking with a single pan or rice-cooker setup.

- **Fridge-cleanout & weekly meal prep**: Plan quick meals around whatever tofu, eggs, cabbage, or rice are left in a shared fridge without assuming a full pantry.
- **Gram grocery math & allergen screening**: Run `grocery_planner` (`scripts/grocery_planner.py`) for portion-based gram grocery math, `meal_check` (`scripts/meal_check.py`) for rule-based allergen and balance checks, and `value_compare.py` to test whether bulk packs beat single portions once waste is counted.
- **Mid-cook stir-fry rescue & leftover rice safety**: Step-by-step stir-fry rescue when a pan turns out too salty or watery, plus storage-time and temperature checks before reusing leftover rice.
- **Zero-dependency Python helpers**: All three offline CLI scripts use only the Python 3 standard library and pair with Claude Code, Codex, Cursor, and GitHub Copilot.

```bash
gh skill install yuzhang-zhong/liuzi-kitchen liuzi-kitchen
npx skills add https://github.com/yuzhang-zhong/liuzi-kitchen --skill liuzi-kitchen
```

Read the full English guide in [README.en.md](README.en.md) and the interactive worked example at [yuzhang-zhong.github.io/liuzi-kitchen](https://yuzhang-zhong.github.io/liuzi-kitchen/).

</details>

## 相关项目

[Yuzhang Zhong](https://github.com/yuzhang-zhong) 维护的其他双语生活与实用 Agent Skills：

- [MovieCompanion.skill](https://github.com/yuzhang-zhong/MovieCompanion.skill)：按 SRT/VTT 播放时间轴防剧透的 AI 陪看电影搭子。
- [HowToGetAlong](https://github.com/yuzhang-zhong/HowToGetAlong)：人际关系与沟通指南及配套 Skill。
- [skill-onboarding](https://github.com/yuzhang-zhong/skill-onboarding)：给刚装好的 Agent Skill 做只读探测，整理成一页速查卡。
