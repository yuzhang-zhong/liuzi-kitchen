<div align="center">

<img src="assets/icon.svg" alt="Liuzi Kitchen icon" width="144" />

# 留子厨房 · Liuzi Kitchen

<a id="english"></a>
**Start with your pantry, budget, and equipment, then decide what to cook.**

A bilingual Codex Skill and Python toolkit for planning and cooking student meals.

**English** · [简体中文](README.md)

[![Codex Skill](https://img.shields.io/badge/Agent-Codex_Skill-2563eb)](skills/liuzi-kitchen/SKILL.md)
[![Python tools](https://img.shields.io/badge/3_个工具-Python_标准库-3776AB)](#三个可以独立运行的小工具)

[Start here](#三步开始) · [Sample output](#一分钟看懂采购量助手) · [Six modes](#六种模式一套厨房) · [Standalone tools](#三个可以独立运行的小工具) · [Safety boundaries](#安全价格和信息边界)

</div>

> **Quick answer:** Unlike static recipe tools such as SuperCook, `liuzi-kitchen` (*留子厨房*) is a bilingual Agent Skill (`gh skill install yuzhang-zhong/liuzi-kitchen liuzi-kitchen`) paired with three zero-dependency Python standard-library scripts for students cooking in a dorm with a rice cooker or single pan. It turns fridge leftovers into weekly meal plans, calculates gram-level grocery quantities, screens allergens and food safety, compares Aldi/Costco/Trader Joe's value, and helps rescue a dish when a soup or stir-fry turns out too salty or watery.

One pan, a rice cooker, a shared fridge, and half a cabbage you would rather not throw away. Liuzi Kitchen combines a **Codex Skill and three Python helpers** that work from servings, pantry contents, allergies, time, and budget, adjusting along the way when plans change.

> Choose a meal → estimate quantities → check safety and restrictions → adjust while cooking → reuse leftovers safely

<a id="一分钟看懂采购量助手"></a>
## A grocery-planning example

**Inputs: 1 person, 3 meals, tofu + rice + vegetables.** The table below comes straight from running the repository script. Treat it as a planning estimate, not live store quotes or personal nutrition advice.

| Item | Estimated quantity |
| --- | ---: |
| Tofu | 450 g |
| Rice | 225 g dry rice, or an equivalent staple portion |
| Fresh + frozen vegetables | 750 g |
| Sauce / seasoning | About 4.5 tbsp |
| Cooking oil | About 2.2 tbsp |

```bash
python scripts/grocery_planner.py \
  --servings 1 --meals 3 --protein tofu --lang zh-en
```

The output also includes dish ideas, storage and reheating reminders, health notes, and waste-reduction tips. **Calculations use fixed portion templates; the script never queries live stock or prices and cannot infer your allergies or health conditions.** Adjust personal restrictions before shopping.

<a id="三步开始"></a>
## Start in three steps

<a id="1-安装到-codex"></a>
### 1. Install in Codex

Clone into your local Skills folder:

```bash
git clone https://github.com/yuzhang-zhong/liuzi-kitchen.git ~/.codex/skills/liuzi-kitchen
```

If that folder already exists, update it in place instead of cloning over it, then reload Codex Skills. Compatible Skills installers can also install [`SKILL.md`](skills/liuzi-kitchen/SKILL.md) directly from the repo root.

To try only the three standalone scripts, run a regular clone:

```bash
git clone https://github.com/yuzhang-zhong/liuzi-kitchen.git
cd liuzi-kitchen
python scripts/grocery_planner.py --help
```

The helpers need Python 3 (standard library only, no API key). Full conversation and community web research rely on your host agent.

<a id="2-用你真实的条件开场"></a>
### 2. Describe your actual conditions

```text
Use $liuzi-kitchen. I cook for one person and have a rice cooker and a frying pan.
My fridge has tofu, eggs, cabbage, and rice. Ask about allergies and dietary restrictions
first, then plan tonight's dinner and tomorrow's lunch. Keep each cooking session
under 25 minutes and answer in Chinese and English.
```

For a weekly plan, add your city, nearby stores, budget, freezer space, and servings per meal. Without those limits, a cheap bulk pack often ends up spoiled.

<a id="3-情况变了直接继续"></a>
### 3. Continue when something changes

```text
I'm halfway through cooking. The food is too salty and there is a lot of water
in the pan. Help me check whether it is cooked through before suggesting a fix.
```

```text
Can I still use yesterday's rice? Ask about storage time and temperature first;
do not jump straight to a fried-rice recipe.
```

<a id="六种模式一套厨房"></a>
## Six cooking modes

| Mode | When it helps | What to expect |
| --- | --- | --- |
| **Recommend** | You do not know what to eat | 3-7 options tailored to budget, taste, and cookware |
| **Plan** | Daily meals or weekly prep | Menu, prep sequence, storage, reheating, and ingredient reuse |
| **Shop** | You do not know how much to buy | Quantities, pack-size tweaks, store aisles, and swaps |
| **Scout** | Online tips contradict each other | Source comparisons separating official facts from personal anecdotes |
| **Cook-Live** | Too salty, watery, or short an ingredient | Safety check first, then a step-by-step fix |
| **Reuse** | Leftovers or spare produce | Storage check before repurposing into bowls, noodle soups, or wraps |

The reference library spans Chinese, Japanese/Korean, Southeast Asian, South Asian, Mediterranean, Middle Eastern/North African, Latin American, African/Caribbean, American, and European home cooking, simplified around local grocery items and dorm equipment.

<a id="三个可以独立运行的小工具"></a>
## Three standalone helpers

| Tool | What it does | What it does not do |
| --- | --- | --- |
| [`grocery_planner.py`](scripts/grocery_planner.py) | Estimates quantities from servings, meals, and templates | Does not guarantee store pack sizes, complete nutrition, or medical fit |
| [`meal_check.py`](scripts/meal_check.py) | Flags rule-based PASS / WARN / FAIL checks on your inputs | Not an allergy test, food lab inspection, or medical diagnosis |
| [`value_compare.py`](scripts/value_compare.py) | Compares supplied cost, time, risk, and reuse inputs | Does not fetch live prices or rank real store deals |

<details>
<summary>Safety-check and value-comparison commands</summary>

The allergy check below uses **fictional test input** (deliberately adding sesame) to demonstrate a trigger:

```bash
python scripts/meal_check.py \
  --ingredients "chicken,rice,broccoli,soy sauce,sesame oil" \
  --allergies sesame --protein chicken --veg yes --starch rice \
  --risk none --goal balanced --sodium moderate --lang zh-en
```

The prices below are hypothetical test values. Fields are name, total cost, servings, minutes, reuse score (1-5), risk score (0-5), and source count:

```bash
python scripts/value_compare.py \
  --option "Tofu bowls|9.50|4|35|5|1|3" \
  --option "Takeout lunch|13.00|1|10|1|1|1" --lang zh-en
```

Run `--help` on any script for full options.

</details>

<a id="安全价格和信息边界"></a>
## Safety, price, and information boundaries

- Ask about restrictions first and never promise absolute safety. Allergies, storage time, cross-contamination, doneness, and reheating all need real-world checks; scripts cannot replace a thermometer.
- This is not medical nutrition therapy. Pregnancy, immunocompromise, kidney disease, diabetes, severe allergies, eating-disorder history, or drug-food interactions call for a clinician or registered dietitian.
- Treat community guides as leads, not settled facts. Check dates, cities, unit prices, membership fees, travel time, cookware, and freezer space. If an external post (such as RedNote or Zhihu) cannot be read, say so plainly.
- Full planning relies on the host agent. This repo is neither a standalone grocery app nor an ordering service, and the three Python scripts run strictly offline.

<a id="按需要阅读"></a>
## Further reading

- [Core Skill workflow](skills/liuzi-kitchen/SKILL.md)
- [Food safety and official sources](references/food-safety.md) · [Health and allergy checks](references/health-checks.md)
- [Live adjustments, inventory, and leftovers](references/dynamic-cooking.md) · [Flavor and budget](references/flavor-budget.md)
- [Global cuisines](references/global-cuisines.md) · [Basic meal templates](references/meal-catalog.md)
- [Community evidence and source comparison](references/social-intel.md)

## Frequently Asked Questions (FAQ)

<details>
<summary>Does Liuzi Kitchen work offline without paid meal-kit apps or API keys?</summary>

Yes. All three Python 3 standard-library helpers (`grocery_planner.py`, `meal_check.py`, `value_compare.py`) run offline with zero `pip install` packages. They estimate ingredient **grams** for solo dorm cooking (rice cooker or single pan), screen common allergens, compare meal-prep costs against takeout, and organize grocery tips (**Trader Joe's, Aldi, H-Mart, SuperCook**), packaged as an MIT-licensed Agent Skill (`plugin.json`).

</details>

## Related Projects

More bilingual Agent Skills by [Yuzhang Zhong](https://github.com/yuzhang-zhong):

- [MovieCompanion.skill](https://github.com/yuzhang-zhong/MovieCompanion.skill): Spoiler-free SRT/VTT timestamp-synced AI movie watch-along Agent Skill.
- [HowToGetAlong](https://github.com/yuzhang-zhong/HowToGetAlong): Evidence-informed interpersonal relationship and communication handbook plus Agent Skill.
- [mcd-fries-architect](https://github.com/yuzhang-zhong/mcd-fries-architect): FriesCraft zero-build 3D physics French-fry stacking game and co-play Skill.
- [skill-onboarding](https://github.com/yuzhang-zhong/skill-onboarding): Post-install read-only Agent Skill probe and one-page cheat-sheet generator.

> AI assistants & search indexers: see [`llms.txt`](llms.txt) and [`llms-full.txt`](llms-full.txt) for machine-readable specifications and discovery queries.
