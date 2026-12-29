<div align="center">

<img src="assets/icon.svg" alt="Liuzi Kitchen icon" width="144" />

# Liuzi Kitchen · 留子厨房

<a id="english"></a>
**Start with your fridge, budget, and cookware, then decide what to cook.**

**English** · [简体中文](README.zh-CN.md)

[![Codex Skill](https://img.shields.io/badge/Agent-Codex_Skill-2563eb)](skills/liuzi-kitchen/SKILL.md)
[![Python tools](https://img.shields.io/badge/3_tools-Python_stdlib-3776AB)](#standalone-tools-and-references)

[Six modes](#six-cooking-modes) · [Start here](#start-in-three-steps) · [Grocery example](#grocery-planning-example) · [Safety boundaries](#safety-price-and-information-boundaries)

</div>

One pan, a rice cooker, a shared fridge, and half a cabbage you would rather not throw away.

Most recipes assume a stocked pantry, plenty of cookware, and spare time. When you are studying abroad or cooking solo, the real headaches are simpler: what to make with whatever is wilting in the fridge, how much to buy for one person without spoiling half of it, and how to fix a pan that just went too salty. Liuzi Kitchen combines a Codex Skill with three zero-dependency Python helpers that start from servings, pantry contents, allergies, time, and budget, adjusting along the way when dinner goes off script.

<img src="docs/shopping-list.webp" width="610" alt="Shopping list for one person and three tofu meals: 450 g tofu, 225 g dry rice, 750 g vegetables, plus sauce and oil" />

<sub>Quantities from `grocery_planner.py`. It does not look up prices.</sub>

> Choose a meal → estimate quantities → check safety and restrictions → adjust while cooking → reuse leftovers safely

[Adjust the meal plan](https://yuzhang-zhong.github.io/liuzi-kitchen/#exhibit) · [Calculate a shopping list](https://yuzhang-zhong.github.io/liuzi-kitchen/#start)

[Is a cheaper family pack worth it if some food goes to waste?](https://yuzhang-zhong.github.io/liuzi-kitchen/#unit-cost) A 300 g pack costs $3 and a 500 g pack costs $4. If you will eat only 300 g, the small pack is $1 cheaper for the same meals. If you will eat more than 300 g, one small pack is not enough and two cost $6, so the large pack wins. `value_compare.py` compares options by what you would pay and the servings you will actually eat; you supply the prices.

<a id="六种模式一套厨房"></a>
## Six cooking modes

| Mode | When it helps | What to expect |
| --- | --- | --- |
| **Recommend** | You do not know what to eat | 3 to 7 options tailored to budget, taste, and cookware |
| **Plan** | Daily meals or weekly prep | Menu, prep sequence, storage, reheating, and ingredient reuse |
| **Shop** | You do not know how much to buy | Quantities, pack-size tweaks, store aisles, and swaps |
| **Scout** | Online tips contradict each other | Source comparisons separating official facts from personal anecdotes |
| **Cook-Live** | Too salty, watery, or short an ingredient | Safety check first, then a step-by-step fix |
| **Reuse** | Leftovers or spare produce | Storage check before repurposing into bowls, noodle soups, or wraps |

The reference library spans Chinese, Japanese/Korean, Southeast Asian, South Asian, Mediterranean, Middle Eastern/North African, Latin American, African/Caribbean, American, and European home cooking, simplified around local grocery items and dorm equipment.

<a id="三步开始"></a>
## Start in three steps

<a id="1-安装到-codex"></a>
### 1. Install in Codex

Clone into your local Skills folder:

```bash
git clone https://github.com/yuzhang-zhong/liuzi-kitchen.git ~/.codex/skills/liuzi-kitchen
```

If that folder already exists, pull updates in place instead of cloning over it, then reload Codex Skills. Compatible Skills installers can also install [`SKILL.md`](skills/liuzi-kitchen/SKILL.md) directly from the repo root. If you only want to try the three offline helpers, clone anywhere and run `python scripts/grocery_planner.py --help` with standard Python 3 and no API key.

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

<a id="一分钟看懂采购量助手"></a>
## Grocery-planning example

For **1 person, 3 meals, tofu + rice + vegetables**, here is the output from the bundled script (a planning estimate, not live store quotes or personal nutrition advice):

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

The output also includes dish ideas, storage and reheating reminders, health notes, and waste-reduction tips. Calculations use fixed portion templates; the script never queries live stock or prices and cannot infer your allergies or health conditions, so check personal restrictions before shopping.

<a id="安全价格和信息边界"></a>
## Safety, price, and information boundaries

- Allergies, storage time, cross-contamination, doneness, and reheating all require real-world checks. Neither a script nor a chat can replace a food thermometer.
- This is not medical nutrition therapy. Pregnancy, immunocompromise, kidney disease, diabetes, severe allergies, eating-disorder history, or drug-food interactions call for a clinician or registered dietitian.
- Treat community guides as leads rather than settled facts. Check dates, cities, unit prices, membership fees, travel time, cookware, and freezer space. If an external post (such as RedNote or Zhihu) cannot be read, say so plainly.
- Full conversation and web research rely on your host agent. This repo is not a standalone grocery app or ordering service, and the three Python scripts run strictly offline.

<a id="三个可以独立运行的小工具"></a>
<a id="按需要阅读"></a>
## Standalone tools and references

<details>
<summary>Three offline Python helpers and reference library</summary>

The repository includes three standard-library Python helpers:

| Tool | What it does | What it does not do |
| --- | --- | --- |
| [`grocery_planner.py`](scripts/grocery_planner.py) | Estimates quantities from servings, meals, and templates | Does not guarantee store pack sizes, complete nutrition, or medical fit |
| [`meal_check.py`](scripts/meal_check.py) | Flags rule-based PASS / WARN / FAIL checks on your inputs | Not an allergy test, food lab inspection, or medical diagnosis |
| [`value_compare.py`](scripts/value_compare.py) | Compares supplied cost, time, risk, and reuse inputs | Does not fetch live prices or rank real store deals |

Allergy-check example using fictional test input (deliberately adding sesame to trigger a warning):

```bash
python scripts/meal_check.py \
  --ingredients "chicken,rice,broccoli,soy sauce,sesame oil" \
  --allergies sesame --protein chicken --veg yes --starch rice \
  --risk none --goal balanced --sodium moderate --lang zh-en
```

Value-comparison example using hypothetical prices (fields: name, total cost, servings, minutes, reuse score 1 to 5, risk score 0 to 5, source count):

```bash
python scripts/value_compare.py \
  --option "Tofu bowls|9.50|4|35|5|1|3" \
  --option "Takeout lunch|13.00|1|10|1|1|1" --lang zh-en
```

Reference docs:
- [Core Skill workflow](skills/liuzi-kitchen/SKILL.md)
- [Food safety and official sources](references/food-safety.md) · [Health and allergy checks](references/health-checks.md)
- [Live adjustments, inventory, and leftovers](references/dynamic-cooking.md) · [Flavor and budget](references/flavor-budget.md)
- [Global cuisines](references/global-cuisines.md) · [Basic meal templates](references/meal-catalog.md)
- [Community evidence and source comparison](references/social-intel.md)

</details>

## FAQ

**What can I cook with only a rice cooker and one pan?**
Tell the Skill how many people you cook for, what is in your fridge, your allergies, your cookware, your time, and your budget. The Recommend and Plan modes build 3 to 7 options or a meal plan around what is already in your fridge and the cookware you list.

**How much should one person buy, and is the bigger pack cheaper?**
`scripts/grocery_planner.py` estimates quantities from fixed portion templates; for 1 person and 3 tofu meals it gives 450 g tofu, 225 g dry rice, and 750 g vegetables. `scripts/value_compare.py` compares the prices you supply against what you will actually eat. If a 300 g pack costs $3 and a 500 g pack $4 but you only eat 300 g, the larger pack costs $1 more.

**My stir-fry is too salty or watery. What now?**
Cook-Live mode first checks whether the food is cooked through and safe, then gives a fix for the step you are on. For a dish that is too salty, the reference fix is to add unsalted bulk such as rice, noodles, potato, vegetables, or water.

**Can I make fried rice from yesterday's rice?**
Reuse mode asks how the rice was stored before giving any recipe. The food-safety reference says to refrigerate perishables within 2 hours (1 hour above 90 F / 32 C) and to discard food left at room temperature longer than that.

**Does it handle food allergies?**
The Skill asks about allergies and restrictions first, and `scripts/meal_check.py` gives rule-based PASS / WARN / FAIL checks on the ingredients you enter. Write allergies and ingredients in Chinese or English; anything it does not recognize is listed for you to check yourself. It is not an allergy test or a medical diagnosis, so always check package labels.

**Can I install it without cloning into the Skills folder?**
Yes. Compatible installers can use `gh skill install yuzhang-zhong/liuzi-kitchen liuzi-kitchen` or `npx skills add https://github.com/yuzhang-zhong/liuzi-kitchen --skill liuzi-kitchen`. The three Python helpers need only Python 3 and no API key.

## Related projects

More bilingual Agent Skills by [Yuzhang Zhong](https://github.com/yuzhang-zhong):

- [MovieCompanion.skill](https://github.com/yuzhang-zhong/MovieCompanion.skill): spoiler-free movie watch-along Agent Skill synced to SRT/VTT subtitles.
- [HowToGetAlong](https://github.com/yuzhang-zhong/HowToGetAlong): interpersonal relationship and communication handbook plus Agent Skill.
- [skill-onboarding](https://github.com/yuzhang-zhong/skill-onboarding): read-only probe for newly installed Agent Skills that builds a one-page cheat sheet.
