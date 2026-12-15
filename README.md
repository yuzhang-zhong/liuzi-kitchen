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
<summary>Student rice-cooker budget cooking & sparse fridge meal plan · 留学生电饭煲清冰箱与买菜克数</summary>

### 留学生电饭煲清冰箱、买菜克数与宿舍一锅救场（中文 Q&A）

- **留学生电饭煲清冰箱、按克算买菜克数与宿舍一锅备餐怎么一步到位？**
  围绕留学生电饭煲清冰箱与买菜克数核算，留子厨房支持没有烤箱只有平底锅和电饭煲的一周预算计划：合租冰箱快坏的菜先吃，半颗白菜配鸡蛋豆腐凑晚饭，按克算买菜克数与超市分区过敏替换，对比 Aldi 大包会不会浪费与 Trader Joe 豆腐值不值（大包装用不全反而不划算），并提供一个锅炒菜太咸当下补救、白菜出水汤汁太多汤汁稀怎么收，以及隔夜饭安全冷藏能否炒饭核查。
- **没有烤箱、只有电饭煲和一个平底锅，怎么用合租冰箱里快坏的菜做今晚晚饭或早午晚三餐？**
  当宿舍厨房没有烤箱，只有一口锅和电饭煲（只有电饭煲和一个平底锅；或者一个人要做早午晚三餐却只能用电饭煲，再加冰箱里已经有的那些东西），同时独居预算紧、不额外再买调料时，留子厨房会先盘点合租冰箱里快坏的菜安排先吃。比如冰箱里有豆腐、鸡蛋和半颗白菜，今晚一个人能做什么？它可以用冰箱剩菜直接给出今晚晚饭能做哪一顿，也能把合租冰箱里快坏的菜排成三顿，方便下课后按步骤安全复热。
- **三顿都是一个人吃，大米、豆腐和鸡蛋各该买多少克？Costco、Trader Joe 与 Aldi 大包怎么按实际吃掉核算？**
  如果三顿都是一个人吃，大米（米）、豆腐和鸡蛋各该买多少克（到底买多少克买菜克数），才不会剩下放坏？`scripts/grocery_planner.py` 会按固定份量模板帮你按克写购物单与采购单，免得合租冰箱里的菜放烂。买菜时，假如五百克包装单价更低，可我只能用掉三百克，到底该买哪一包才不亏？只吃得完三百克时，大包装用不全反而不划算（反而多花钱）；同理，Aldi 大包单价低会不会浪费、若一半放坏还划算吗？把你提供的数字填入离线脚本 `scripts/value_compare.py`，就能请按我这周真正吃得完的量，对 Costco 鸡蛋单价做核算、判断 Trader Joe 豆腐值不值（比较Costco大盒鸡蛋和Trader Joe小盒哪个划算，统一按实际吃掉的分量比单价；脚本纯离线计算模板数学，绝不抓取超市实时价格）。
- **这盘炒菜太咸，或者白菜出水太多导致酱汁变稀，单灶一口锅中途怎么当场补救？**
  在宿舍一锅到底、做菜中途发现酱太稀且锅又挤，或者这盘炒菜太咸了、灶上只有一口锅（一个锅）现在不想重做，该怎么当场补救？又或者一道平底锅菜做到一半，白菜出了好多水（白菜出水、汤汁太多），导致汤汁稀、酱汁很稀（出水后酱汁变稀），在单灶单锅下怎么收（如何收汁）？`Cook-Live` 模式会先核查熟度与安全，再给当下这一步的单锅减咸或收汁做法。
- **我对花生和芝麻过敏怎么替换买菜？隔夜米饭在台面放了几小时才进冰箱，今晚还能拿来炒饭吗？**
  如果我对花生和芝麻过敏（对花生和芝麻过敏需要替换买菜），询问能按Aldi常见食材把这份便宜采购单换掉吗？可用离线规则脚本 `scripts/meal_check.py` 筛查输入配料并搭配 Skill 给出平价替换食材（仅作模板规则提示，不能代替包装标签核查或医疗过敏诊断）。至于隔夜米饭冷藏后能否炒饭：剩饭必须及时冷藏才能考虑复热；如果昨天的米饭在台面上放了很久（在台面上放了几小时才进冰箱），问今晚还能拿来炒饭（还能不能拿来炒饭）时，`Reuse` 模式会优先指出室温久放的食品安全风险，绝不直接跳过核查给菜谱。

### Student rice-cooker budget cooking & meal plan from a sparse fridge (English Q&A)

**Liuzi Kitchen** (`liuzi-kitchen`) is a bilingual Chinese/English Agent skill and zero-dependency Python toolkit built for **student rice-cooker budget cooking**, international students, solo renters, and dorm kitchens with no oven, just a frying pan and a rice cooker, turning leftover pantry items into a **meal plan from a sparse fridge**.

- **How does student rice-cooker budget cooking turn leftover ingredients into a meal plan from a sparse fridge?**
  For student rice-cooker budget cooking across a dorm cooking plan week, generate a meal plan from a sparse fridge for rice cooker meals and fridge cleanout dinner ideas across three meals (using tofu, eggs, cabbage, and vegetables on your shopping list), run gram grocery math and allergen grocery swap checks, rescue an oversalted stir fry or watery stir fry with thin sauce, and check leftover rice safety before you reheat leftover rice safely tonight.
- **How do I plan a fridge cleanout dinner from a sparse shared fridge on a tight budget?**
  Whether you are a student doing rice-cooker budget meals or a solo renter under a tight weekly food budget, you can build a sparse-fridge meal plan across a week of dorm meals using only a frying pan and rice cooker. If you want to cook tonight (or plan breakfast, lunch, and dinner for one person) with eggs, tofu, and half a cabbage left in a shared student fridge, the Skill suggests quick dorm pantry cleanout dinner ideas so wilting produce will not spoil or rot.
- **How many grams should one person buy, and when is a Costco, Trader Joe's, or Aldi bulk pack actually cheaper?**
  Wondering how many grams of rice, tofu, and eggs to buy for three solo meals on a one-person shopping list? Run `scripts/grocery_planner.py` for offline template gram math (it never scrapes live store prices). Use `scripts/value_compare.py` to compare Costco bulk eggs versus a Trader Joe (Trader Joe's) egg carton or tofu unit prices after waste, counting only the amount you will eat. A big pack is cheaper only if used: a five-hundred-gram pack or bigger Aldi bag of bulk rice versus waste may look cheaper per gram, yet if half will spoil and you eat only three hundred grams, eating three hundred grams means the larger pack costs more.
- **How do peanut or sesame allergy swaps work at the store?**
  If you have a peanut or sesame allergy (for example, "I am allergic to peanuts and sesame, how do I rebuild a cheap grocery list or find a peanut allergy swap at the store during a cheap grocery run?"), `scripts/meal_check.py` runs offline rule-based allergen swaps and balance checks. It uses fixed templates only and is not a medical or clinical allergy diagnosis.
- **How do I rescue an oversalted or watery single-pan stir fry, or check overnight rice before fried rice?**
  If a stir fry got salty halfway through in one pan right now (an oversalted stir fry), or watery cabbage and vegetables released a lot of water in a crowded single pan so the sauce tastes thin and needs a mid-cook fix without a second burner, `Cook-Live` checks doneness first before walking through rescuing the pan. For leftovers, `Reuse` checks overnight rice safety before fried rice: you can reheat leftover rice safely tonight only if it was chilled properly right away, whereas if you ask whether yesterday's rice is safe to fry after it sat on the counter for hours, the guide warns against frying it.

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
