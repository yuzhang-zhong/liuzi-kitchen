"""What is in a food, in Chinese and English, for both sides of the allergy check.

The same table reads the allergies and the ingredients, so "牛奶", "milk" and "cheese"
all lead to milk, and "奶酪" is found whichever way the allergy was written.

FOODS is meant to be edited. A line that ends with a colon says what the foods below it
contain, "nothing:" being none of the allergens. "varies" marks foods whose recipe differs too
much to vouch for: they are always reported too. "kind" marks words like fruit, which are fine
to cook with but too wide to check as an allergy. Each line after it is one food with all
its names, separated by " / ". The longest name wins, so "peanut butter" is not butter
and "eggplant" is not egg. A food that is not here, or an item made of several foods, is
reported as something to look up. It is never passed as safe.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

LABELS = {
    "milk": ("奶类", "milk"),
    "eggs": ("蛋类", "eggs"),
    "fish": ("鱼类", "fish"),
    "shellfish": ("虾蟹贝类", "shellfish"),
    "tree-nuts": ("树坚果", "tree nuts"),
    "peanuts": ("花生", "peanuts"),
    "wheat": ("小麦", "wheat"),
    "gluten": ("麸质", "gluten"),
    "soy": ("大豆", "soy"),
    "sesame": ("芝麻", "sesame"),
}

FOODS = """
milk:
milk / dairy / lactose / buttermilk / goat milk / sheep milk / evaporated milk / condensed milk / milk powder / 牛奶 / 奶 / 鲜奶 / 奶类 / 奶制品 / 乳制品 / 乳糖 / 羊奶 / 奶粉 / 炼乳 / 炼奶 / 淡奶 / half and half
cheese / cream cheese / mozzarella / cheddar / parmesan / feta / ricotta / paneer / quesadilla / 奶酪 / 芝士 / 起司 / 乳酪 / 干酪 / 奶油奶酪 / 马苏里拉 / 帕尔马干酪 / brie / gouda / halloumi / mascarpone / 马斯卡彭
yogurt / yoghurt / kefir / lassi / 酸奶 / 优格 / 优酪乳
cream / whipped cream / sour cream / heavy cream / crema / 奶油 / 淡奶油 / 鲜奶油 / 稀奶油 / 酸奶油
butter / ghee / 黄油 / 牛油 / 酥油
whey / casein / 乳清 / 酪蛋白
奶豆腐 / 乳扇 / 乳类

eggs:
egg / eggs / 蛋 / 鸡蛋 / 蛋类 / 鸭蛋 / 鹌鹑蛋 / 皮蛋 / 咸蛋 / 咸鸭蛋 / 溏心蛋 / 荷包蛋 / 蛋花
egg white / egg yolk / meringue / 蛋清 / 蛋白 / 蛋黄 / 蛋液

fish:
fish / 鱼 / 鱼类 / 鱼肉 / 鱼排
tuna / 金枪鱼 / 吞拿鱼 / 鲔鱼
salmon / 三文鱼 / 鲑鱼
anchovy / anchovies / 凤尾鱼 / 鳀鱼
cod / tilapia / haddock / halibut / trout / sardine / mackerel / herring / catfish / bass / snapper / pollock / basa / eel / 鳕鱼 / 罗非鱼 / 沙丁鱼 / 鲭鱼 / 鲈鱼 / 带鱼 / 鲷鱼 / 巴沙鱼 / 龙利鱼 / 鳗鱼 / 鲶鱼 / 草鱼 / 鲫鱼
fish sauce / bonito / katsuobushi / dashi / 鱼露 / 柴鱼 / 柴鱼片 / 木鱼花 / 鱼子 / 鱼籽 / roe / caviar

shellfish:
shellfish / crustacean / mollusk / mollusc / 贝类 / 甲壳类 / 虾蟹 / 虾蟹贝类 / shell fish / 贝壳类 / 软体动物 / 有壳类
shrimp / prawn / krill / crayfish / crawfish / 虾 / 虾仁 / 虾米 / 虾皮 / 虾酱 / 虾油 / 海米 / 小龙虾 / shrimp paste
crab / 蟹 / 蟹肉 / 螃蟹 / 蟹黄
lobster / 龙虾
oyster / clam / mussel / scallop / abalone / conch / 牡蛎 / 生蚝 / 蚝 / 蚵 / 蛤 / 蛤蜊 / 花甲 / 青口 / 贻贝 / 扇贝 / 干贝 / 瑶柱 / 蛏子 / 鲍鱼 / 海螺 / 田螺 / 螺蛳
squid / calamari / octopus / cuttlefish / 鱿鱼 / 章鱼 / 墨鱼 / 八爪鱼

fish shellfish:
seafood / 海鲜 / 海鲜类 / 海产 / 水产 / 水产品
kimchi / 泡菜 / 韩国泡菜 / 辣白菜
curry paste / 咖喱酱

tree-nuts:
tree nut / 树坚果 / 木本坚果
almond / almond milk / almond butter / marzipan / 杏仁 / 巴旦木 / 扁桃仁 / 杏仁奶 / 杏仁露 / almond flour / 杏仁粉
walnut / 核桃 / 核桃露
cashew / 腰果 / cashew milk / cashew butter
pistachio / 开心果
pecan / 碧根果 / 山核桃
hazelnut / 榛子
macadamia / 夏威夷果 / macadamia nut
brazil nut / 巴西坚果
pine nut / 松子 / 松仁
chestnut / 栗子 / 板栗

tree-nuts peanuts:
nut / mixed nuts / nut butter / trail mix / 坚果 / 坚果类 / 果仁 / 混合坚果 / 坚果酱

peanuts:
peanut / peanut butter / peanut oil / groundnut / 花生 / 花生酱 / 花生油 / 花生碎 / 花生米 / monkey nut

wheat:
wheat / flour / semolina / durum / bulgur / couscous / spelt / farro / whole grain / 小麦 / 面粉 / 全麦 / 小麦粉 / 高筋面粉 / 低筋面粉 / all purpose flour
noodle / udon / soba / wheat noodles / 面 / 面条 / 挂面 / 乌冬 / 乌冬面 / 荞麦面 / 面片
pasta / spaghetti / macaroni / penne / fettuccine / linguine / 意面 / 意大利面 / 通心粉 / 意粉
tortilla / flour tortilla / burrito / wrap / 墨西哥饼 / 卷饼 / 墨西哥卷饼
cracker / pretzel / 苏打饼干
馒头
seitan / vital wheat gluten / 面筋 / 烤麸
black vinegar / chinkiang vinegar / 陈醋 / 香醋 / 镇江醋
cooking wine / shaoxing wine / 料酒 / 绍兴酒 / 黄酒
triticale

gluten:
gluten / 麸质 / 麦麸 / 谷蛋白 / celiac / coeliac / 乳糜泻
barley / rye / malt / malt vinegar / 大麦 / 黑麦 / 麦芽 / 青稞
oat / oatmeal / oat milk / 燕麦 / 燕麦片 / 燕麦奶 / 麦片粥

soy:
soy / soya / soybean / soy milk / soymilk / soybean oil / soy lecithin / lecithin / 大豆 / 黄豆 / 黑豆 / 豆奶 / 豆浆 / 大豆油 / 豆制品 / 大豆卵磷脂
tofu / 豆腐 / 豆干 / 豆腐干 / 豆皮 / 腐竹 / 千张 / 百叶 / 油豆腐 / 冻豆腐 / 臭豆腐  / 豆花 / 豆腐脑
edamame / 毛豆
tempeh / natto / 天贝 / 纳豆
fermented black bean / 豆豉
soybean sprout / 黄豆芽
tamari

soy wheat:
soy sauce / shoyu / 酱油 / 生抽 / 老抽 / 蒸鱼豉油 / 豉油 / 豉汁
teriyaki / teriyaki sauce / 照烧 / 照烧酱 / 照烧汁
doubanjiang / black bean sauce / gochujang / ssamjang / 豆瓣酱 / 豆瓣 / 郫县豆瓣 / 韩式辣酱 / 甜面酱 / 黄豆酱
mapo tofu / 麻婆豆腐
腐乳 / 豆腐乳 / 素鸡
fish fragrant / 鱼香
ham sausage / 火腿肠

soy peanuts:
chili crisp / lao gan ma / 老干妈 / 油辣椒

soy wheat sesame:
hoisin / hoisin sauce / 海鲜酱

soy wheat shellfish:
oyster sauce / 蚝油

soy wheat fish shellfish sesame peanuts:
shacha sauce / sa cha sauce / 沙茶酱 / 沙茶
xo sauce / xo酱

fish shellfish eggs wheat soy:
surimi / crab stick / imitation crab / fish ball / 蟹棒 / 蟹肉棒 / 蟹柳

fish shellfish eggs soy wheat sesame:
sushi / 寿司

fish shellfish peanuts eggs soy wheat:
pad thai / 泰式炒河粉

wheat milk soy:
curry roux / curry cube / 咖喱块

sesame:
sesame / sesame oil / sesame seed / 芝麻 / 芝麻油 / 香油 / 麻油 / 白芝麻 / 黑芝麻 / 芝麻糊
hummus / 鹰嘴豆泥 / 胡姆斯

wheat milk:
pizza / 披萨 / 比萨
mac and cheese / 奶酪通心粉
alfredo / 白酱
croissant / 可颂 / 牛角包

wheat eggs milk:
cake / pancake / waffle / muffin / cookie / biscuit / brownie / donut / doughnut / pastry / 蛋糕 / 松饼 / 华夫饼 / 饼干 / 曲奇 / 甜甜圈 / 蛋挞 / 泡芙 / 月饼 / 点心
french toast / 法式吐司

wheat eggs:
egg noodle / egg noodles / 鸡蛋面 / 春卷皮

wheat soy:

milk soy:
margarine / 人造黄油 / 植物黄油 / 人造奶油 / 植物奶油
protein powder / 蛋白粉

milk eggs:
salad cream / ranch / ranch dressing / 沙拉酱
custard / 奶昔 / milkshake / pudding / creme brulee / 布丁 / 双皮奶 / 焦糖布丁

milk soy tree-nuts:
nutella / 榛子巧克力酱
chocolate / milk chocolate / 巧克力 / 牛奶巧克力

milk tree-nuts:
pesto / 青酱

wheat sesame soy varies:
凉面 / 热干面 / 担担面 / dan dan noodles / 麻酱面

wheat milk eggs varies:
lasagna / 千层面

fish eggs milk varies:
caesar dressing / 凯撒酱 / caesar salad / 凯撒沙拉

wheat eggs milk varies:
蛋卷 / egg roll / 鸡蛋卷

wheat soy eggs varies:
chow mein / lo mein / 炒面 / ramen / 拉面 / 煎饼 / 手抓饼 / 葱油拌面 / 拌面 / 油泼面 / 炸酱面 / 牛肉面 / 汤面 / 日式拉面 / 葱油饼 / 煎饼果子 / fried noodles / 炒乌冬

wheat soy varies:
instant noodles / 方便面 / 泡面

wheat varies:
dumpling wrapper / wonton wrapper / 饺子皮 / 馄饨皮
bread / toast / bagel / baguette / pita / naan / bun / breadcrumb / crouton / panko / sourdough / 面包 / 吐司 / 贝果 / 馕 / 面包糠 / 面包屑 / brioche / roti / chapati / 面包片 / 汉堡胚 / 玉米面包 / cornbread
包子 / 花卷 / 烧饼 / 大饼 / 油条 / 馅饼 / 肉夹馍 / 芝麻烧饼

wheat soy fish varies:
worcestershire sauce / worcestershire / 伍斯特酱

milk eggs varies:
ice cream / gelato / 冰淇淋 / 冰激凌 / 雪糕
白巧克力 / white chocolate

milk varies:
milk tea / latte / cappuccino / 奶茶 / 拿铁 / 卡布奇诺 / 杏仁奶茶 / hot chocolate / 奶糖 / 杏仁奶糖
土豆泥 / mashed potato / 焗饭 / risotto / 奶油蘑菇汤 / 乳清蛋白 / 牛奶蛋白 / 乳蛋白 / milk protein / whey protein

soy gluten varies:
miso / doenjang / 味噌 / 大酱 / 韩式大酱

fish wheat eggs soy varies:
鱼丸 / 鱼豆腐 / 鱼饼 / fish cake / fish stick

gluten tree-nuts peanuts varies:
granola / muesli / granola bar / 格兰诺拉 / 混合麦片

gluten wheat varies:
麦片 / 麦类

wheat gluten milk soy tree-nuts peanuts varies:
cereal / 谷物圈

soy wheat varies:
红烧 / 卤 / 卤水 / 卤味 / 酱香 / 糖醋 / 盖浇 / 盖饭 / 盖浇饭 / 拌饭 / 石锅拌饭 / bibimbap / 肠粉 / 香肠 / 腊肠 / sausage / 白酱油 / 味极鲜 / 蚝油生抽 / 烤鸭 / 叉烧 / char siu / 小笼包 / 生煎包 / 生煎 / 烧卖 / 肉包 / 猪肉包 / 锅包肉 / orange chicken / general tso chicken / 凉皮 / 酿皮

soy wheat sesame varies:
三杯 / 三杯鸡 / 烤肉酱 / bulgogi / 韩式烤肉

soy wheat eggs varies:
炒饭 / 蛋炒饭 / fried rice / 卤蛋 / 茶叶蛋 / 茶碗蒸 / chawanmushi / katsu / 炸猪排 / 炸鸡排

soy wheat fish varies:
鳗鱼饭 / unagi don / takoyaki / 章鱼小丸子

soy wheat shellfish varies:
蟹黄包 / 蟹粉小笼 / 虾饺 / 鲜虾馄饨
炒河粉 / 干炒牛河 / 牛肉炒河粉 / beef and broccoli

wheat shellfish varies:
虾条 / 鲜虾片

soy wheat peanuts varies:
宫保 / 宫保鸡丁 / kung pao chicken / kung pao

soy wheat peanuts sesame varies:
麻辣烫 / 火锅底料 / 火锅蘸料 / 麻辣香锅 / 口水鸡

peanuts sesame varies:
汤圆 / 麻薯 / mochi

peanuts wheat sesame varies:
油茶 / 沙琪玛

peanuts milk soy:
peanut butter cup

wheat milk eggs soy varies:
burger / hamburger / sandwich / hot dog / fried chicken / chicken nugget / popcorn chicken / chicken fried steak / 汉堡 / 汉堡包 / 三明治 / 热狗 / 炸鸡 / 鸡块 / 麦乐鸡 / 奶黄包 / 菠萝包 / quiche / 蛋饼

wheat milk eggs:
cheesecake / tiramisu / 芝士蛋糕 / 提拉米苏 / pie / brownies mix

eggs varies:
honey mustard / tartar sauce / 塔塔酱 / 日本豆腐 / 玉子豆腐 / 鸡蛋豆腐 / 蛋花汤

varies:
薯片 / potato chips / chips / 肉松 / 午餐肉 / spam / 辣条 / 蛋白质 / protein / protein bar / sriracha / 是拉差

soy varies:
vegan butter / 纯素黄油 / 素肉 / veggie burger / 植物肉
bean / legume / 豆 / 豆子 / 豆类

kind:
fruit / berry / berries / citrus / 水果 / 浆果
vegetable / 蔬菜 / 菜
meat / poultry / 肉 / 肉类 / 禽肉 / 禽类
seed / grain / 谷物 / 香料 / spice

eggs soy:
mayo / mayonnaise / aioli / 蛋黄酱 / 美乃滋

gluten wheat:
beer / 啤酒

soy wheat peanuts sesame shellfish varies:
satay / 沙爹酱 / 沙爹 / 沙嗲

wheat soy shellfish varies:
wonton / 馄饨 / 云吞 / 抄手

wheat soy sesame varies:
dumpling / potsticker / gyoza / spring roll / 饺子 / 水饺 / 锅贴 / 春卷

wheat eggs shellfish varies:
tempura / 天妇罗

eggs milk varies:
omelet / omelette / frittata / shakshuka / scrambled egg / scrambled eggs

sesame varies:
芝麻酱 / 麻酱 / tahini / halva

shellfish varies:
虾滑

nothing:
rice / brown rice / white rice / sticky rice / jasmine rice / basmati / rice paper / rice cake / rice flour / rice vinegar / mirin / 米 / 米饭 / 大米 / 糙米 / 白米 / 糯米 / 饭 / 粥 / 越南春卷皮 / 米纸 / 年糕 / 米粉 / 河粉 / 米线 / 米醋 / 味淋 / rice noodle / rice vermicelli / rice milk / 米浆 / rice pasta / sushi rice / 寿司米
glass noodle / mung bean noodle / 粉丝 / 粉条 / 红薯粉 / 凉粉 / shirataki / konjac / 魔芋 / 魔芋丝
corn / popcorn / polenta / masa / cornstarch / corn starch / cornmeal / corn tortilla / 玉米 / 玉米粒 / 玉米淀粉 / 玉米饼 / 玉米面 / 爆米花 / corn flour / 玉米粉 / corn on the cob / 玉米棒 / corn kernel
starch / potato starch / tapioca / tapioca starch / 淀粉 / 生粉 / 土豆淀粉 / 木薯 / 木薯粉 / 红薯淀粉
quinoa / millet / buckwheat / 藜麦 / 小米 / 荞麦 / buckwheat flour / 荞麦粉
potato / french fries / fries / 土豆 / 马铃薯 / 薯条 / 洋芋 / russet potato / 小土豆
sweet potato / yam / taro / 红薯 / 地瓜 / 山药 / 芋头
chicken / chicken breast / chicken thigh / chicken wing / 鸡 / 鸡肉 / 鸡胸 / 鸡胸肉 / 鸡腿 / 鸡腿肉 / 鸡翅 / drumstick / 鸡翅中 / 鸡翅根 / 琵琶腿
turkey / duck / goose / 火鸡 / 火鸡肉 / 鸭 / 鸭肉 / 鹅 / 鹅肉 / 鸭腿 / 鸭胸 / duck breast
pork / ham / bacon / pork belly / pork rib / 猪 / 猪肉 / 五花肉 / 排骨 / 火腿 / 培根 / 里脊 / 猪蹄 / pork chop / pork loin / pork shoulder / 猪里脊 / 猪排骨
beef / steak / beef brisket / 牛肉 / 牛腩 / 牛排 / 肥牛 / 牛腱 / ribeye / sirloin / 牛腱子 / 肥牛卷 / 牛里脊 / 牛小排
lamb / mutton / goat / 羊肉 / 羊排 / 肥羊
ground meat / 肉馅 / 肉末 / 肉丝 / 肉片
black bean / kidney bean / pinto bean / white bean / butter bean / red bean / mung bean / 红豆 / 绿豆 / 芸豆 / 腰豆 / 白豆 / red bean paste / 豆沙 / 红豆沙
chickpea / garbanzo / lentil / split pea / pea / 鹰嘴豆 / 扁豆 / 红扁豆 / 豌豆 / 荷兰豆 / 蚕豆 / fava bean / chickpea flour
green bean / 四季豆 / 豆角 / 豇豆 / bean sprout / mung bean sprout / 豆芽 / 绿豆芽
tomato / tomato paste / tomato sauce / ketchup / salsa / 番茄 / 西红柿 / 番茄酱 / 番茄膏 / 莎莎酱 / cherry tomato / 小番茄 / 圣女果 / tomato puree
eggplant / aubergine / 茄子
onion / shallot / scallion / green onion / spring onion / leek / chive / 洋葱 / 葱 / 大葱 / 小葱 / 香葱 / 青葱 / 红葱头 / 韭菜 / 蒜苗 / 虾夷葱
garlic / 蒜 / 大蒜 / 蒜末
ginger / galangal / 姜 / 生姜 / 姜片
cabbage / napa cabbage / bok choy / 卷心菜 / 包菜 / 圆白菜 / 高丽菜 / 白菜 / 大白菜 / 小白菜 / 奶白菜 / 上海青 / 青菜 / 油菜 / 菜心
spinach / lettuce / butter lettuce / kale / arugula / greens / watercress / 菠菜 / 生菜 / 奶油生菜 / 羽衣甘蓝 / 芝麻菜 / 空心菜 / 茼蒿 / 油麦菜 / 娃娃菜 / baby spinach / 豌豆苗 / romaine / iceberg lettuce / 苋菜 / 芥蓝 / 西洋菜
broccoli / cauliflower / 西兰花 / 花菜 / 菜花 / 花椰菜
carrot / radish / daikon / beet / turnip / 胡萝卜 / 萝卜 / 白萝卜 / 甜菜根 / burdock / 牛蒡 / parsnip
cucumber / zucchini / squash / butternut squash / pumpkin / okra / winter melon / bitter melon / 黄瓜 / 西葫芦 / 南瓜 / 冬瓜 / 苦瓜 / 丝瓜 / 秋葵
pepper / bell pepper / chili / jalapeno / 青椒 / 彩椒 / 甜椒 / 辣椒 / 尖椒 / 小米辣 / 花椒 / 胡椒 / 黑胡椒 / 白胡椒 / 辣椒粉 / 辣椒油 / 红油 / chili oil / chili powder / paprika / chili flakes / 小米椒
mushroom / shiitake / enoki / wood ear / 蘑菇 / 香菇 / 金针菇 / 平菇 / 杏鲍菇 / 口蘑 / 木耳 / 银耳 / 海鲜菇 / 蟹味菇 / 鲍鱼菇 / oyster mushroom / 秀珍菇 / 蚝菇 / 草菇 / portobello / 黑木耳 / 牛肝菌 / 白玉菇 / 茶树菇 / cremini
celery / 芹菜 / 西芹
mustard / 芥末 / 黄芥末 / 芥菜
asparagus / bamboo shoot / lotus root / water chestnut / 芦笋 / 竹笋 / 笋 / 莲藕 / 藕 / 马蹄 / 荸荠 / 莲子 / lotus seed / 百合
frozen vegetables / mixed vegetables / 冷冻蔬菜
seaweed / nori / kelp / 海带 / 紫菜 / 海苔 / 裙带菜
apple / pear / apple butter / 苹果 / 梨 / crab apple
banana / 香蕉
orange / lemon / lime / grapefruit / 橙子 / 橙 / 柠檬 / 青柠 / 柚子 / 橘子 / lemon juice / lime juice / orange juice / 柠檬汁 / 橙汁
strawberry / strawberries / 草莓
blueberry / blueberries / raspberry / raspberries / 蓝莓 / 树莓
mango / 芒果
pineapple / 菠萝 / 凤梨
peach / plum / cherry / cherries / apricot / 桃 / 桃子 / 李子 / 樱桃 / 杏子
grape / raisin / watermelon / melon / kiwi / papaya / avocado / 葡萄 / 葡萄干 / 西瓜 / 哈密瓜 / 猕猴桃 / 木瓜 / 牛油果 / 鳄梨 / date / jujube / durian / lychee / dragon fruit / 榴莲 / 荔枝 / 龙眼 / 桂圆 / 火龙果 / 红枣 / 枣 / 枸杞 / 山楂
coconut / coconut milk / coconut cream / coconut oil / 椰子 / 椰奶 / 椰浆 / 椰汁 / 椰子油 / coconut flour / coconut water / 椰子水
salt / sugar / brown sugar / honey / syrup / maple syrup / 盐 / 糖 / 白糖 / 红糖 / 冰糖 / 蜂蜜 / 枫糖浆 / kosher salt / sea salt / 海盐
oil / olive oil / canola oil / vegetable oil / sunflower oil / 油 / 食用油 / 橄榄油 / 菜籽油 / 葵花籽油 / 玉米油 / 植物油
vinegar / white vinegar / wine vinegar / apple cider vinegar / 醋 / 白醋 / 苹果醋
cumin / coriander / cilantro / basil / parsley / oregano / thyme / rosemary / dill / mint / turmeric / cinnamon / nutmeg / star anise / bay leaf / bay leaves / lemongrass / herb / 孜然 / 香菜 / 罗勒 / 欧芹 / 牛至 / 百里香 / 迷迭香 / 莳萝 / 薄荷 / 姜黄 / 肉桂 / 桂皮 / 八角 / 香叶 / 香茅 / 肉豆蔻 / 五香粉
cream of tartar / baking soda / baking powder / yeast / msg / cocoa butter / 塔塔粉 / 小苏打 / 泡打粉 / 酵母 / 味精 / 可可脂 / shea butter
water / tea / coffee / 水 / 清水 / 茶 / 咖啡 / green tea / black tea / 绿茶 / 红茶 / cola / coke / soda / juice / 可乐 / 雪碧 / 汽水 / 果汁
鱼腥草 / 折耳根
甲鱼 / 蛙 / 牛蛙
sunflower seed / pumpkin seed / chia seed / flax seed / flaxseed / 瓜子 / 葵花籽 / 南瓜子 / 奇亚籽 / 亚麻籽
"""

# Words around a food that say nothing about what is in it. Anything else left over is reported.
PLAIN = """
fresh frozen dried raw cooked boiled baked roasted grilled steamed scrambled sliced slice chopped diced minced shredded ground
crushed peeled canned can tin jar bag pack bunch cup tbsp tsp oz lb kg g ml l small medium large big half whole organic plain greek
unsalted salted unsweetened sweetened low reduced fat free skim sodium skinless boneless lean leftover cold hot light dark red green
white yellow black extra virgin firm silken soft of with and or in the a an some
allergy allergic allergen intolerance intolerant disease to i am have severe mild no not
我 对 过敏 不耐受 不能吃 不吃 不能碰 忌口 避开 严重 轻微 类 新鲜 冷冻 速冻 罐头 罐装 无 不含 低脂 脱脂 全脂 低盐 有机 剩 切 碎 片 丝 块 丁 末 粒 段
半 整 去皮 去骨 带皮 生 熟 干 鲜 老 嫩 冰 大 小 的 和 与 跟 及 或 加 配 一点 一些 少许 适量
"""
_AMOUNT = re.compile(r"[\d一二两三四五六七八九十几半]+ *(?:千克|公斤|个|只|根|颗|把|勺|杯|碗|盒|包|袋|瓶|罐|克|斤|份|片|块)")
NONE = {"", "none", "no", "nothing", "n a", "nil", "unknown", "无", "没有", "没", "不过敏", "无过敏", "没有过敏", "什么都不"}

TRADITIONAL = str.maketrans(
    "雞魚蝦麵醬麥蠔蠣鮑鮭鱈鰻魷鱸鯖鯛貝豬鴨鵝乾餅餃餛飩饅頭飯條絲優龍蘿蔔薑蔥蘋檸鹽鹹麩質綠紅黃葉蘆筍馬鈴鮮凍開燒醃滷臘腸穀蕎熱無過對沒製納鷹堅漿捲貼賣滷蠶雲飄湯鍋塊罐個顆嚴觸濃鳳螺蟹蛤鮪鰹雜類樹",
    "鸡鱼虾面酱麦蚝蛎鲍鲑鳕鳗鱿鲈鲭鲷贝猪鸭鹅干饼饺馄饨馒头饭条丝优龙萝卜姜葱苹柠盐咸麸质绿红黄叶芦笋马铃鲜冻开烧腌卤腊肠谷荞热无过对没制纳鹰坚浆卷贴卖卤蚕云飘汤锅块罐个颗严触浓凤螺蟹蛤鲔鲣杂类树",
)
_HAN = re.compile(r"[\u3400-\u9fff]")


def normalize(text: str) -> str:
    """One way to write it: lower case, no accents, simplified characters, spaces for hyphens."""
    bare = "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))
    return re.sub(r"[\s_\-]+", " ", bare.lower().translate(TRADITIONAL)).strip()


def split_list(text: str) -> list[str]:
    """The items of a list typed on an English or a Chinese keyboard, without the ones that mean none."""
    items = (part.strip() for part in re.split(r"[,，、;；\n]", text or ""))
    return [item for item in items if normalize(item) not in NONE]


def _forms(name: str) -> tuple[str, ...]:
    return (name,) if _HAN.search(name) else (name, f"{name}s", f"{name}es")


def _longest_first(names) -> re.Pattern:
    """Finds the longest of the names at each place. Latin names are whole words, Chinese ones are not."""
    return re.compile("|".join(re.escape(n) if _HAN.search(n) else rf"(?<![a-z]){re.escape(n)}(?![a-z])" for n in sorted(names, key=len, reverse=True)))


def _read(table: str) -> dict[str, tuple[int, frozenset[str]]]:
    """Every name, with the number of its line and what the food contains."""
    names: dict[str, tuple[int, frozenset[str]]] = {}
    contains: frozenset[str] = frozenset()
    for number, line in enumerate(table.splitlines()):
        if line.endswith(":"):
            contains = frozenset(line[:-1].split()) - {"nothing"}
        else:
            for name in filter(None, map(normalize, line.split(" / "))):
                for form in _forms(name):
                    names.setdefault(form, (number, contains))
    return names


_NAMES = _read(FOODS)
_FOOD = _longest_first(_NAMES)
_FILLER = _longest_first({form for word in PLAIN.split() for form in _forms(word)})


@dataclass(frozen=True)
class Contents:
    """What one item was found to be: the lines of the table, and what they contain, with "varies" and "kind"."""

    foods: frozenset[int]
    contains: frozenset[str]
    unread: bool  # some of its words are in no list


def contents(item: str) -> Contents:
    text = normalize(item)
    found = [_NAMES[name] for name in _FOOD.findall(text)]
    rest = _FILLER.sub(" ", _AMOUNT.sub(" ", _FOOD.sub(" ", text)))
    return Contents(frozenset(food for food, _ in found), frozenset().union(*(what for _, what in found)), not found or bool(re.search(r"[^\W\d_]", rest)))


@dataclass(frozen=True)
class Conflict:
    items: tuple[str, ...]
    zh: str
    en: str


@dataclass(frozen=True)
class Screen:
    conflicts: tuple[Conflict, ...]
    unsure_items: tuple[str, ...]  # ingredients nobody can vouch for: unknown, mixed, or made in many ways
    unsure_allergies: tuple[str, ...]  # allergies this table cannot fully check


def screen(allergies: list[str], ingredients: list[str]) -> Screen:
    """Which ingredients may contain what has to be avoided, and what could not be settled."""
    foods = {item: contents(item) for item in ingredients}
    hits: dict[tuple[str, str], list[str]] = {}
    unsure_allergies = []
    for allergy in allergies:
        avoid = contents(allergy)
        for allergen, label in LABELS.items():
            if allergen in avoid.contains:
                # Wheat always brings gluten with it; gluten does not have to come from wheat.
                hits[label] = [item for item, has in foods.items() if allergen in has.contains or (allergen == "gluten" and "wheat" in has.contains)]
        if not avoid.contains & LABELS.keys():
            hits[allergy, allergy] = [item for item, has in foods.items() if avoid.foods & has.foods or normalize(allergy) in normalize(item)]
        if avoid.unread or avoid.contains & {"varies", "kind"}:
            unsure_allergies.append(allergy)
    return Screen(
        tuple(Conflict(tuple(items), *label) for label, items in hits.items() if items),
        # An item already reported for everything that was asked needs no second line.
        tuple(item for item, has in foods.items() if (has.unread or "varies" in has.contains or len(has.foods) > 1) and not all(item in items for items in hits.values())),
        tuple(unsure_allergies),
    )
