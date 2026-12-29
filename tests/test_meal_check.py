"""Run with: python3 -m unittest discover tests"""

import subprocess
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from allergens import FOODS, LABELS, normalize, screen, split_list  # noqa: E402

# For each allergen: ways to write the allergy, foods that have it, and foods that only look like it.
CASES = {
    "milk": ("milk dairy 牛奶 乳制品 乳糖 lactose 奶酪", ["奶酪", "cheese", "奶油", "芝士", "黄油", "酸奶", "炼乳", "ghee", "whey", "牛奶巧克力", "起司"], ["peanut butter", "花生酱", "豆奶", "椰奶", "coconut milk", "almond milk", "牛油果", "奶白菜", "butternut squash", "cocoa butter"]),
    "eggs": ("eggs egg 鸡蛋 蛋 蛋类", ["mayo", "蛋黄酱", "皮蛋", "番茄炒鸡蛋", "fried eggs", "egg noodles", "蛋糕", "荷包蛋"], ["eggplant", "茄子", "蛋白粉", "rice"]),
    "fish": ("fish 鱼 鱼类 三文鱼", ["tuna", "金枪鱼", "鱼露", "fish sauce", "anchovies", "鳕鱼", "木鱼花", "沙茶酱"], ["鱼香茄子", "鱿鱼", "章鱼", "鲍鱼菇", "虾仁"]),
    "shellfish": ("shellfish 虾 虾蟹 crab 贝类", ["shrimps", "虾皮", "蚝油", "oyster sauce", "蛤蜊", "鱿鱼", "蟹棒", "扇贝", "kimchi"], ["蟹味菇", "海鲜菇", "海鲜酱", "tuna"]),
    "tree-nuts": ("tree-nuts 树坚果 cashew 核桃", ["almond milk", "杏仁", "腰果鸡丁", "松子", "pesto", "开心果", "Nutella", "栗子"], ["coconut milk", "nutmeg", "water chestnut", "杏鲍菇"]),
    "peanuts": ("peanuts peanut 花生", ["花生酱", "peanut butter", "satay", "沙爹", "老干妈", "沙茶酱", "混合坚果"], ["豌豆", "芝麻酱", "杏仁"]),
    "wheat": ("wheat 小麦 面粉 bread", ["noodles", "酱油", "soy sauce", "饺子", "馒头", "意面", "tortillas", "面筋", "豆瓣酱", "料酒"], ["rice noodles", "米粉", "粉丝", "corn tortillas", "玉米淀粉", "buckwheat", "荞麦"]),
    "gluten": ("gluten 麸质", ["bread", "啤酒", "barley", "oats", "生抽", "面条"], ["rice", "米线", "quinoa"]),
    "soy": ("soy 大豆 黄豆 豆制品 豆腐", ["豆浆", "生抽", "腐竹", "edamame", "miso soup", "蚝油", "毛豆", "豆豉", "margarine"], ["绿豆", "black beans", "鹰嘴豆", "豌豆"]),
    "sesame": ("sesame 芝麻 tahini", ["麻酱", "香油", "hummus", "芝麻油", "海鲜酱"], ["芝麻菜", "花生酱"]),
}
# Everything the check already knew before the table was written.
BEFORE = {
    "milk": "milk cheese yogurt cream butter dairy 牛奶 奶酪 酸奶 黄油",
    "eggs": "egg eggs mayo mayonnaise 鸡蛋 蛋黄酱",
    "fish": "fish tuna salmon anchovy 鱼 金枪鱼 三文鱼",
    "shellfish": "shrimp crab lobster oyster clam 虾 蟹 龙虾 牡蛎 蛤",
    "tree-nuts": "almond walnut cashew pistachio pecan hazelnut 杏仁 核桃 腰果",
    "peanuts": "peanut 花生",
    "wheat": "wheat noodle pasta bread tortilla flour 小麦 面条 意面 面包 面粉",
    "soy": "soy tofu miso edamame tempeh 大豆 豆腐 味噌 酱油",
    "sesame": "sesame tahini 芝麻 芝麻油",
}


def caught(allergy, food):
    return [c.en for c in screen([allergy], [food]).conflicts]


def run(*args):
    return subprocess.run([sys.executable, str(ROOT / "scripts/meal_check.py"), *args], capture_output=True, text=True, encoding="utf-8", check=True).stdout


class Allergens(unittest.TestCase):
    def test_every_allergen_whichever_way_it_is_written(self):
        self.assertEqual(set(CASES), set(LABELS))
        for allergen, (names, has, _) in CASES.items():
            for name in names.split():
                for food in has:
                    with self.subTest(allergy=name, food=food):
                        self.assertIn(LABELS[allergen][1], caught(name, food))

    def test_look_alikes_are_left_alone(self):
        for allergen, (names, _, looks_like) in CASES.items():
            for food in looks_like:
                with self.subTest(allergy=allergen, food=food):
                    self.assertEqual(caught(allergen, food), [])

    def test_nothing_known_before_is_lost(self):
        for allergen, foods in BEFORE.items():
            for food in foods.split():
                with self.subTest(allergy=allergen, food=food):
                    self.assertIn(LABELS[allergen][1], caught(allergen, food))

    def test_wide_words(self):
        for word, foods in {"海鲜": ["三文鱼", "虾仁"], "seafood": ["cod", "clams"], "坚果": ["花生", "腰果"], "nuts": ["peanuts", "walnuts"]}.items():
            for food in foods:
                with self.subTest(allergy=word, food=food):
                    self.assertTrue(caught(word, food))

    def test_a_single_food_in_the_other_language(self):
        self.assertTrue(caught("芒果", "mango"))
        self.assertTrue(caught("corn", "玉米淀粉"))
        self.assertFalse(caught("芒果", "苹果"))

    def test_how_people_type(self):
        self.assertEqual(split_list("牛奶、鸡蛋，花生;soy"), ["牛奶", "鸡蛋", "花生", "soy"])
        for none in ("none", "无", "没有", "不过敏", ""):
            self.assertEqual(split_list(none), [])
        self.assertTrue(caught("我对牛奶过敏", "2 cups shredded CHEESE"))
        self.assertTrue(caught("對蝦過敏", "鮮蝦"))
        self.assertTrue(caught("milk and eggs", "蛋清"))

    def test_what_is_not_known_is_said(self):
        self.assertEqual(screen(["milk"], ["高汤", "rice", "chicken with mystery sauce", "辣条"]).unsure_items, ("高汤", "chicken with mystery sauce", "辣条"))
        self.assertEqual(screen(["花粉"], ["米"]).unsure_allergies, ("花粉",))
        self.assertEqual(screen(["牛奶"], ["牛腩块", "fresh spinach", "500g 去皮土豆"]).unsure_items, ())

    def test_dishes_are_not_vouched_for(self):
        for dish in ("红烧肉", "牛肉炒河粉", "糖醋里脊", "番茄牛腩", "fried chicken", "orange chicken", "玉米面包", "ramen", "芝麻菜包"):
            with self.subTest(dish=dish):
                has = screen(["芝麻"], [dish])
                self.assertTrue(has.unsure_items or has.conflicts)
        for allergen, dish in {"soy": "红烧牛肉", "eggs": "蛋炒饭", "sesame": "热干面", "milk": "lasagna", "fish": "caesar salad", "wheat": "炸鸡", "shellfish": "虾饺", "peanuts": "宫保鸡丁"}.items():
            with self.subTest(allergy=allergen, dish=dish):
                self.assertIn(LABELS[allergen][1], caught(allergen, dish))

    def test_wide_allergies_ask_for_a_closer_look(self):
        for word in ("豆类过敏", "beans", "水果", "meat"):
            with self.subTest(allergy=word):
                self.assertTrue(screen([word], ["米"]).unsure_allergies)
        self.assertTrue(caught("豆类过敏", "豆腐"))
        for word in ("celiac disease", "乳糜泻", "麸质不耐受", "lactose intolerant"):
            with self.subTest(allergy=word):
                self.assertFalse(screen([word], ["米"]).unsure_allergies)

    def test_reported_once(self):
        self.assertEqual(screen(["鸡蛋"], ["炸鸡"]).unsure_items, ())
        self.assertEqual(screen(["鸡蛋", "芝麻"], ["炸鸡"]).unsure_items, ("炸鸡",))

    def test_each_name_is_in_the_table_once(self):
        names = Counter(normalize(n) for line in FOODS.splitlines() if line and not line.endswith(":") for n in line.split(" / "))
        self.assertEqual([n for n, times in names.items() if times > 1], [])
        used = {a for line in FOODS.splitlines() if line.endswith(":") for a in line[:-1].split()}
        self.assertEqual(used - {"nothing", "varies", "kind"}, set(LABELS))


class MealCheck(unittest.TestCase):
    def test_conflict_is_a_fail(self):
        self.assertIn("[FAIL] 过敏冲突: 奶酪 可能含有奶类", run("--lang", "zh", "--allergies", "牛奶", "--ingredients", "奶酪,土豆"))

    def test_protein_and_starch_count_too(self):
        self.assertIn("[FAIL]", run("--lang", "en", "--allergies", "鸡蛋", "--ingredients", "rice", "--protein", "eggs"))
        self.assertIn("[FAIL]", run("--lang", "en", "--allergies", "小麦", "--ingredients", "tomato", "--starch", "pasta"))

    def test_unknown_is_a_warning_not_a_pass(self):
        self.assertIn("[WARN] 说不准的食材: 高汤", run("--lang", "zh", "--allergies", "milk", "--ingredients", "高汤"))
        self.assertIn("[WARN] No ingredients given", run("--lang", "en", "--allergies", "milk"))

    def test_no_allergies_no_noise(self):
        self.assertNotIn("说不准", run("--lang", "zh", "--ingredients", "高汤"))

    def test_both_copies_are_the_same(self):
        for script in sorted((ROOT / "scripts").glob("*.py")):
            self.assertEqual(script.read_bytes(), (ROOT / "skills/liuzi-kitchen/scripts" / script.name).read_bytes(), script.name)


if __name__ == "__main__":
    unittest.main()
