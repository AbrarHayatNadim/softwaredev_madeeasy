# Math for Machine Learning · মেশিন লার্নিংয়ের গণিত

Machine learning means a computer learns from examples instead of being told every rule. Underneath it is ordinary maths: adding, multiplying, slopes and chances. This chapter explains 20 of those ideas with shopping bills, hills, rotis and rain clouds.

মেশিন লার্নিং মানে কম্পিউটারকে সব নিয়ম না বলে উদাহরণ দেখিয়ে শেখানো। ভেতরে আছে সাধারণ গণিত: যোগ, গুণ, ঢাল আর সম্ভাবনা। এই অধ্যায়ে ২০টি বিষয় বোঝানো হয়েছে বাজারের হিসাব, পাহাড়, রুটি আর মেঘ-বৃষ্টি দিয়ে।

## 1. Vectors · ভেক্টর

**In simple words:** A vector is a list of numbers kept in order. You can also see it as an arrow: how far to go this way, and how far to go that way.

**Easy example:** "From my house, go 3 steps east and 2 steps north." Those two numbers, (3, 2), bring anyone to the shop.

**Real example:** To a computer, a word or a photo becomes a long vector. Words with similar meanings get arrows that point in similar directions.

```python
home = [0, 0]
shop = [3, 2]                       # 3 east, 2 north
then = [1, 1]                       # and a little further
print([a + b for a, b in zip(shop, then)])
```

```output
[4, 3]
```

**সহজ কথায়:** ভেক্টর মানে পরপর সাজানো কয়েকটা সংখ্যা। একে একটা তীরও ভাবা যায়: এদিকে কতটা যাব, ওদিকে কতটা যাব।

**উদাহরণ:** "আমার বাড়ি থেকে পুবে ৩ পা, উত্তরে ২ পা।" এই দুটো সংখ্যা (৩, ২) বললেই যে কেউ দোকানে পৌঁছে যাবে।

## 2. Dot Product · ডট প্রোডাক্ট

**In simple words:** Multiply matching numbers from two lists, then add everything up. For two arrows, a big positive answer means they point roughly the same way, and zero means they are at a right angle.

**Easy example:** A shopping bill: 2 teas at 10 taka and 3 samosas at 20 taka. 2×10 + 3×20 = 80.

**Real example:** A film app can compare your taste list with a film's list. A bigger dot product suggests a better match.

```python
how_many = [2, 3]       # tea, samosa
price = [10, 20]
print(sum(n * p for n, p in zip(how_many, price)))
```

```output
80
```

**সহজ কথায়:** দুই তালিকার জোড়া জোড়া সংখ্যা গুণ করে সব যোগ করা। দুটো তীরের বেলায় উত্তর বড় ও ধনাত্মক হলে তারা মোটামুটি একই দিকে, শূন্য হলে সমকোণে।

**উদাহরণ:** বাজারের হিসাব। ১০ টাকার চা ২ কাপ, ২০ টাকার সমুচা ৩টা। ২×১০ + ৩×২০ = ৮০ টাকা। দোকানি রোজই ডট প্রোডাক্ট করেন!

## 3. Matrix Multiplication · ম্যাট্রিক্স গুণ

**In simple words:** A matrix is a table of numbers. Multiplying two matrices means doing many dot products at once: every row of the first with every column of the second.

**Easy example:** Two customers, two shops. You work out what each customer would pay in each shop: four bills in one go.

**Real example:** Each layer of a neural network is mostly one big matrix multiplication. That is why AI uses graphics cards, which are very good at it.

```python
buys = [[2, 1],         # Karim: 2 tea, 1 samosa
        [1, 3]]         # Rina:  1 tea, 3 samosas
prices = [[10, 8],      # tea in shop A, shop B
          [20, 25]]     # samosa in shop A, shop B

for row in buys:
    print([sum(row[k] * prices[k][shop] for k in range(2)) for shop in range(2)])
```

```output
[40, 41]
[70, 83]
```

**সহজ কথায়:** ম্যাট্রিক্স মানে সংখ্যার ছক। দুটো ম্যাট্রিক্স গুণ মানে একসঙ্গে অনেকগুলো ডট প্রোডাক্ট: প্রথমটার প্রতিটা সারির সঙ্গে দ্বিতীয়টার প্রতিটা কলাম।

**উদাহরণ:** দুজন ক্রেতা, দুটো দোকান। কে কোন দোকানে কিনলে কত লাগবে, একবারেই চারটা হিসাব। করিমের জন্য ক দোকান ৪০ আর খ দোকান ৪১ টাকা, রিনার জন্য ৭০ আর ৮৩।

## 4. Norms · নর্ম

**In simple words:** A norm is the size of a vector, one number that says how long the arrow is. There is more than one way to measure it.

**Easy example:** The shop is 3 roads east and 4 roads north. A bird flies straight: 5 (called L2). You must follow the roads: 3 + 4 = 7 (called L1).

**Real example:** While training, a model can be punished when its numbers grow too large. The norm measures "too large". This is called regularization.

```python
arrow = [3, 4]
print("bird, L2:", sum(x * x for x in arrow) ** 0.5)
print("road, L1:", sum(abs(x) for x in arrow))
```

```output
bird, L2: 5.0
road, L1: 7
```

**সহজ কথায়:** নর্ম মানে ভেক্টর কত বড়, অর্থাৎ তীরটা কত লম্বা, সেটা এক সংখ্যায় বলা। মাপার উপায় একের বেশি।

**উদাহরণ:** দোকান ৩ গলি পুবে, ৪ গলি উত্তরে। পাখি সোজা উড়ে যায়: ৫ (এর নাম L2)। আপনাকে রাস্তা ধরে যেতে হয়: ৩ + ৪ = ৭ (এর নাম L1)।

## 5. Eigenvectors · আইগেনভেক্টর

**In simple words:** A matrix can stretch and turn arrows. Most arrows change direction. An eigenvector is a special arrow that stays on its own line and only gets longer or shorter. How much it stretches is its eigenvalue.

**Easy example:** Roll out dough from left to right. A line drawn left to right gets longer but keeps its direction. A slanted line leans over.

**Real example:** PCA uses eigenvectors to find the main directions in data, so a table with hundreds of columns can be squeezed into a few.

```python
def roll(arrow):                 # stretches 2 times, left to right only
    x, y = arrow
    return [2 * x, 1 * y]

print(roll([1, 0]))   # same direction, 2 times longer: eigenvector
print(roll([0, 1]))   # not changed at all: eigenvector, eigenvalue 1
print(roll([1, 1]))   # leaned over: not an eigenvector
```

```output
[2, 0]
[0, 1]
[2, 1]
```

**সহজ কথায়:** ম্যাট্রিক্স তীরকে টানে আর ঘোরায়। বেশিরভাগ তীরের দিক বদলে যায়। যে বিশেষ তীর নিজের লাইনেই থাকে, শুধু লম্বা বা খাটো হয়, সেটাই আইগেনভেক্টর। কতগুণ হলো, সেটা আইগেনভ্যালু।

**উদাহরণ:** রুটির খামির বাঁ থেকে ডানে বেলছেন। বাঁ-ডানে টানা দাগটা লম্বা হলো, দিক বদলাল না। কিন্তু কোনাকুনি দাগটা কাত হয়ে গেল। প্রথম দাগটাই আইগেনভেক্টর।

## 6. SVD · এসভিডি

**In simple words:** SVD means Singular Value Decomposition. It splits any table of numbers into simple layers, the most important first. Keep the first few layers and you still have nearly the whole picture.

**Easy example:** An artist draws a village. First the big shapes, then the house, then the windows, last the blades of grass. Stop early and you can still tell it is a village.

**Real example:** Shrinking photos, removing noise, and finding hidden tastes in film ratings.

```python
# This whole table is only ONE layer: a column times a row
column, row = [1, 2, 3], [10, 20, 30]
print([[c * r for r in row] for c in column])

# A 1000 x 1000 photo, keeping only 50 layers
print("all numbers :", 1000 * 1000)
print("with 50 only:", 50 * (1000 + 1000 + 1))
```

```output
[[10, 20, 30], [20, 40, 60], [30, 60, 90]]
all numbers : 1000000
with 50 only: 100050
```

**সহজ কথায়:** এসভিডি যেকোনো সংখ্যার ছককে সহজ কয়েকটা স্তরে ভাগ করে, সবচেয়ে জরুরিটা আগে। প্রথম কয়েকটা স্তর রাখলেই প্রায় পুরো ছবিটা পাওয়া যায়।

**উদাহরণ:** শিল্পী গ্রামের ছবি আঁকছেন। আগে আকাশ আর মাঠ, তারপর ঘর, তারপর জানালা, শেষে ঘাস। মাঝপথে থামলেও বোঝা যায় এটা গ্রাম। শেষের খুঁটিনাটি বাদ দিলে ক্ষতি সামান্য, জায়গা বাঁচে অনেক।

## 7. Derivatives · ডেরিভেটিভ

**In simple words:** A derivative tells how fast something is changing at this exact moment. On a graph, it is how steep the line is at one point.

**Easy example:** The trip took 2 hours for 60 km, so the average speed was 30. But the speedometer shows your speed right now. That is the derivative.

**Real example:** While learning, a model asks: if I raise this number a tiny bit, does my mistake grow or shrink? The derivative answers.

```python
def f(x):
    return x * x

tiny = 0.000001
print(round((f(3 + tiny) - f(3)) / tiny, 3))    # how steep is it at 3?
```

```output
6.0
```

**সহজ কথায়:** ডেরিভেটিভ বলে ঠিক এই মুহূর্তে কোনো কিছু কত দ্রুত বদলাচ্ছে। গ্রাফে এটা হলো এক জায়গায় ঢাল কতটা খাড়া।

**উদাহরণ:** ৬০ কিলোমিটার যেতে লাগল ২ ঘণ্টা, গড় গতি ৩০। কিন্তু মাঝপথে বাস কখনো ৫০-এ চলেছে, কখনো থেমেছে। স্পিডমিটার যে এখনকার গতিটা দেখায়, সেটাই ডেরিভেটিভ।

## 8. Gradients · গ্রেডিয়েন্ট

**In simple words:** When a result depends on several things, take one derivative for each. Together they form an arrow, the gradient, which points in the direction of the steepest climb.

**Easy example:** You stand on a hillside. Going east climbs 4, going north climbs 3. The steepest way up is between them, leaning a little to the east.

**Real example:** A model with millions of numbers has a gradient with millions of parts, one for each number.

```python
def height(x, y):
    return x * x + 3 * y

tiny, x, y = 0.000001, 2, 1
east = (height(x + tiny, y) - height(x, y)) / tiny
north = (height(x, y + tiny) - height(x, y)) / tiny
print([round(east, 3), round(north, 3)])
```

```output
[4.0, 3.0]
```

**সহজ কথায়:** ফল যদি কয়েকটা জিনিসের ওপর নির্ভর করে, তাহলে প্রতিটার জন্য আলাদা ডেরিভেটিভ লাগে। সব মিলে হয় একটা তীর, নাম গ্রেডিয়েন্ট। তীরটা দেখায় কোন দিকে উঠলে সবচেয়ে খাড়া।

**উদাহরণ:** পাহাড়ের গায়ে দাঁড়িয়ে আছেন। পুবে গেলে ওঠা ৪, উত্তরে গেলে ওঠা ৩। সবচেয়ে খাড়া পথটা দুটোর মাঝখানে, পুবের দিকে একটু বেশি হেলে।

## 9. Chain Rule · চেইন রুল

**In simple words:** When one thing changes a second, and the second changes a third, multiply the effects to get the total effect.

**Easy example:** Petrol goes up by 1 taka. Bus fare rises 2 for each taka of petrol. Vegetables rise 3 for each taka of fare. So vegetables rise 2 × 3 = 6.

**Real example:** Neural networks learn this way. "Backpropagation" is the chain rule used layer by layer, from the end back to the start.

```python
fare_per_petrol = 2
vegetable_per_fare = 3
print(fare_per_petrol * vegetable_per_fare)
```

```output
6
```

**সহজ কথায়:** একটা জিনিস দ্বিতীয়টাকে বদলায়, দ্বিতীয়টা তৃতীয়টাকে। তাহলে মোট প্রভাব পেতে প্রভাবগুলো গুণ করতে হয়।

**উদাহরণ:** তেলের দাম ১ টাকা বাড়লে ভাড়া বাড়ে ২ টাকা। ভাড়া ১ টাকা বাড়লে সবজির দাম বাড়ে ৩ টাকা। তাহলে তেল ১ টাকা বাড়লে সবজি বাড়বে ২ × ৩ = ৬ টাকা।

## 10. Gradient Descent · গ্রেডিয়েন্ট ডিসেন্ট

**In simple words:** To find the lowest point, feel which way is down, take a small step, and repeat. The size of the step is called the learning rate.

**Easy example:** Coming down a hill in thick fog. You can't see the bottom, but your feet can feel the slope.

**Real example:** Most neural networks are trained this way. The "height" is the model's mistake, so going down means making fewer mistakes.

```python
x = 10.0
for step in range(5):
    slope = 2 * x            # the slope of x * x
    x = x - 0.25 * slope     # go the opposite way, a small step
    print(x)
```

```output
5.0
2.5
1.25
0.625
0.3125
```

**সহজ কথায়:** সবচেয়ে নিচু জায়গা খুঁজতে হলে পায়ে টের নিন কোন দিকটা নিচু, ছোট একটা পা ফেলুন, আবার একই কাজ করুন। পা কত বড় ফেলবেন, তার নাম লার্নিং রেট।

**উদাহরণ:** ঘন কুয়াশায় পাহাড় থেকে নামছেন। নিচটা দেখা যায় না, কিন্তু পায়ে ঢাল টের পান। একটু একটু করে নিচের দিকে পা ফেলতে ফেলতে নেমে এলেন।

## 11. Convexity · কনভেক্সিটি

**In simple words:** A convex shape is like a bowl. It has no false bottoms, so if you keep going down you reach the true lowest level.

**Easy example:** Drop a marble in a bowl and it always settles at the bottom. Drop it on a bumpy field and it may stop in a small hole, not the deepest one.

**Real example:** Linear regression has a convex error, so a lowest error can be found surely. Deep neural networks are not convex, so training may settle in different places.

```python
def bowl(x):
    return x * x

a, b = -2, 4
middle = bowl((a + b) / 2)
rope = (bowl(a) + bowl(b)) / 2      # a rope tied between two points
print(middle, "<=", rope, middle <= rope)
```

```output
1.0 <= 10.0 True
```

**সহজ কথায়:** কনভেক্স মানে বাটির মতো আকার। এতে কোনো নকল তলা নেই, নামতে থাকলে আসল সবচেয়ে নিচেই পৌঁছাবেন।

**উদাহরণ:** বাটিতে মার্বেল ছাড়লে সেটা সবসময় তলায় গিয়ে থামে। উঁচু-নিচু মাঠে ছাড়লে ছোট একটা গর্তেই আটকে যেতে পারে, অথচ পাশেই হয়তো আরও গভীর গর্ত আছে।

## 12. Probability Distributions · সম্ভাবনার বণ্টন

**In simple words:** A probability distribution lists everything that can happen and how likely each one is. All the chances together make 1, that is 100%.

**Easy example:** Throw two dice and add them. 7 comes most often, because six different pairs make it. 2 comes rarely, because only 1+1 makes it.

**Real example:** A language model does not pick a word straight away. It first gives a chance to every possible next word.

```python
from collections import Counter

ways = Counter(a + b for a in range(1, 7) for b in range(1, 7))
for total in [2, 7, 12]:
    print(total, "comes", ways[total], "times in 36")
```

```output
2 comes 1 times in 36
7 comes 6 times in 36
12 comes 1 times in 36
```

**সহজ কথায়:** কী কী ঘটতে পারে আর প্রতিটার সম্ভাবনা কত, তার পুরো তালিকা। সব সম্ভাবনা যোগ করলে হয় ১, মানে ১০০%।

**উদাহরণ:** দুটো ছক্কা ফেলে যোগ করুন। ৭ আসে সবচেয়ে বেশি, কারণ ছয়ভাবে ৭ হয়। ২ আসে খুব কম, কারণ শুধু ১+১ হলেই ২ হয়।

## 13. Expected Value · প্রত্যাশিত মান

**In simple words:** Expected value is the average you would get if you did the same thing many, many times. Multiply each result by its chance, then add.

**Easy example:** A lottery ticket costs 20 taka. 1 ticket in 10 wins 100 taka. On average a ticket pays back 10, so each one loses you 10.

**Real example:** A model is trained to make its expected mistake small, not only its mistake on one example.

```python
prize = 100 * (1 / 10) + 0 * (9 / 10)
print("pays back on average:", prize)
print("you gain on average :", prize - 20)
```

```output
pays back on average: 10.0
you gain on average : -10.0
```

**সহজ কথায়:** একই কাজ অনেক অনেকবার করলে গড়ে যা পাবেন, সেটাই প্রত্যাশিত মান। প্রতিটা ফলকে তার সম্ভাবনা দিয়ে গুণ করে যোগ করতে হয়।

**উদাহরণ:** লটারির টিকিট ২০ টাকা। ১০টার মধ্যে ১টায় পুরস্কার ১০০ টাকা। গড়ে একটা টিকিট ফেরত দেয় ১০ টাকা। মানে প্রতি টিকিটে গড়ে ১০ টাকা লস।

## 14. Variance · ভ্যারিয়েন্স

**In simple words:** Variance tells how spread out the numbers are around their average. Small means steady, big means it jumps about. Its square root is the standard deviation.

**Easy example:** Two buses both come after 10 minutes on average. One comes at 9, 10 or 11. The other at 1, 10 or 19. You would trust the first one.

**Real example:** Before training, numbers like age and income are often rescaled using their average and standard deviation, so that no column drowns out the others.

```python
def variance(numbers):
    average = sum(numbers) / len(numbers)
    return sum((n - average) ** 2 for n in numbers) / len(numbers)

print("steady bus:", round(variance([9, 10, 11]), 2))
print("wild bus  :", variance([1, 10, 19]))
```

```output
steady bus: 0.67
wild bus  : 54.0
```

**সহজ কথায়:** সংখ্যাগুলো গড়ের চারপাশে কতটা ছড়িয়ে আছে, সেটাই ভ্যারিয়েন্স। কম হলে স্থির, বেশি হলে এলোমেলো। এর বর্গমূলের নাম স্ট্যান্ডার্ড ডেভিয়েশন।

**উদাহরণ:** দুটো বাসই গড়ে ১০ মিনিটে আসে। একটা আসে ৯, ১০ বা ১১ মিনিটে। আরেকটা কখনো ১, কখনো ১০, কখনো ১৯ মিনিটে। গড় এক, কিন্তু ভরসা করবেন প্রথমটাকেই।

## 15. Central Limit Theorem · সেন্ট্রাল লিমিট থিওরেম

**In simple words:** Add up or average many independent random things, and the results pile up in a bell shape, even if each single thing is not bell-shaped.

**Easy example:** One die: 1 to 6 are all equally likely, so it is flat. Add three dice, and middle totals like 10 and 11 come most. The bell appears.

**Real example:** It lets us trust averages. By asking 1,000 people chosen at random, we can say how far the result may be from the whole country.

```python
from itertools import product
from collections import Counter

ways = Counter(sum(dice) for dice in product(range(1, 7), repeat=3))
for total in range(3, 19):
    print(f"{total:2}", "#" * ways[total])
```

```output
 3 #
 4 ###
 5 ######
 6 ##########
 7 ###############
 8 #####################
 9 #########################
10 ###########################
11 ###########################
12 #########################
13 #####################
14 ###############
15 ##########
16 ######
17 ###
18 #
```

**সহজ কথায়:** একে অন্যের ওপর নির্ভর করে না এমন অনেকগুলো এলোমেলো জিনিস যোগ বা গড় করলে ফলগুলো ঘণ্টার আকারে জমা হয়, আলাদা আলাদা জিনিসগুলো তেমন না হলেও।

**উদাহরণ:** একটা ছক্কায় ১ থেকে ৬ সবই সমান, ছবিটা সমতল। তিনটা ছক্কা যোগ করলে ১০ বা ১১ আসে সবচেয়ে বেশি, ৩ বা ১৮ খুব কম। মাঝখানে উঁচু, দুপাশে ঢালু: ঠিক ঘণ্টার মতো।

## 16. Bayes' Theorem · বেইজের উপপাদ্য

**In simple words:** Bayes' theorem is a rule for changing your mind when you get new evidence. Start with what you knew before, then weigh in the clue.

**Easy example:** In 100 days, 10 are rainy. Black clouds come on 8 of those 10, but also on 18 dry days. So when you see clouds, the chance of rain is 8 out of 26, about 31%.

**Real example:** Spam filters use it: given that the mail says "you won a prize", how likely is it to be spam?

```python
rain, dry = 10, 90                 # out of 100 days
cloud_and_rain = rain * 80 // 100  # clouds on 80% of rainy days
cloud_and_dry = dry * 20 // 100    # clouds on 20% of dry days
print(cloud_and_rain, "of", cloud_and_rain + cloud_and_dry, "cloudy days had rain")
print(round(100 * cloud_and_rain / (cloud_and_rain + cloud_and_dry)), "%")
```

```output
8 of 26 cloudy days had rain
31 %
```

**সহজ কথায়:** নতুন প্রমাণ পেলে মত কতটা বদলাবেন, তার নিয়ম। আগে যা জানতেন সেটা দিয়ে শুরু, তারপর নতুন সূত্রটা মিলিয়ে নেওয়া।

**উদাহরণ:** ১০০ দিনের ১০ দিন বৃষ্টি হয়। ওই ১০ দিনের ৮ দিন কালো মেঘ থাকে। কিন্তু শুকনো দিনেরও ১৮ দিন মেঘ থাকে। তাই মেঘ দেখলে বৃষ্টির সম্ভাবনা ২৬-এর মধ্যে ৮, প্রায় ৩১%। মেঘ মানেই বৃষ্টি নয়!

## 17. Maximum Likelihood · ম্যাক্সিমাম লাইকলিহুড

**In simple words:** You see some results and don't know the cause. Choose the explanation that makes those results most likely.

**Easy example:** Someone pulls 7 red and 3 blue marbles from a hidden bag, putting each one back. Is the bag 30%, 50% or 70% red? 70% explains it best.

**Real example:** Many models are trained like this: adjust the numbers until the examples we really saw become as likely as possible.

```python
from math import comb

for red in [0.3, 0.5, 0.7]:
    chance = comb(10, 7) * red ** 7 * (1 - red) ** 3
    print(f"bag with {red:.0%} red: {chance:.1%}")
```

```output
bag with 30% red: 0.9%
bag with 50% red: 11.7%
bag with 70% red: 26.7%
```

**সহজ কথায়:** ফল দেখেছেন, কিন্তু কারণ জানেন না। যে ব্যাখ্যা ধরলে এই ফল পাওয়ার সম্ভাবনা সবচেয়ে বেশি, সেটাই বেছে নিন।

**উদাহরণ:** ঢাকা থলে থেকে একটা একটা করে মার্বেল তুলে আবার রেখে দেওয়া হচ্ছে। ১০ বারে ৭ বার লাল। থলেতে লাল ৩০%, ৫০%, নাকি ৭০%? ৭০% ধরলেই ব্যাপারটা সবচেয়ে ভালো মেলে।

## 18. Softmax · সফটম্যাক্স

**In simple words:** Softmax turns any scores into percentages that add up to 100%. The highest score gets the biggest share, and gaps between scores are stretched.

**Easy example:** You score three drinks: tea 2, coffee 1, juice 0. Softmax turns that into shares: 66.5%, 24.5% and 9%.

**Real example:** It is often the last step of a model that chooses between options: cat 90%, dog 9%, cow 1%.

```python
from math import exp

scores = {"tea": 2, "coffee": 1, "juice": 0}
total = sum(exp(s) for s in scores.values())
for drink, s in scores.items():
    print(f"{drink}: {exp(s) / total:.1%}")
```

```output
tea: 66.5%
coffee: 24.5%
juice: 9.0%
```

**সহজ কথায়:** সফটম্যাক্স যেকোনো নম্বরকে শতাংশে বদলে দেয়, সব মিলে ১০০%। যার নম্বর বেশি সে পায় সবচেয়ে বড় ভাগ, আর নম্বরের ফারাকটা আরও বড় হয়ে ওঠে।

**উদাহরণ:** তিনটা পানীয়কে নম্বর দিলেন: চা ২, কফি ১, শরবত ০। সফটম্যাক্স বলল: চা ৬৬.৫%, কফি ২৪.৫%, শরবত ৯%। শরবত শূন্য পেয়েও একটু ভাগ পেল।

## 19. Cross Entropy · ক্রস এনট্রপি

**In simple words:** Cross entropy is a penalty for wrong confidence. If you gave a high chance to what really happened, the penalty is small. If you were sure of the opposite, it is large.

**Easy example:** It rained today. The one who said "90% rain" loses 0.11 points. The one who said "10% rain" loses 2.30.

**Real example:** It is the usual mistake score for models that choose between options, including language models guessing the next word.

```python
from math import log

for said in [0.9, 0.5, 0.1]:       # chance given to rain, and it did rain
    print(f"said {said:.0%}: penalty {-log(said):.2f}")
```

```output
said 90%: penalty 0.11
said 50%: penalty 0.69
said 10%: penalty 2.30
```

**সহজ কথায়:** ভুল আত্মবিশ্বাসের জরিমানা। যেটা সত্যি ঘটল তাকে আগে বেশি সম্ভাবনা দিয়ে থাকলে জরিমানা কম। উল্টোটা নিয়ে নিশ্চিত থাকলে জরিমানা অনেক।

**উদাহরণ:** আজ বৃষ্টি হলো। যিনি বলেছিলেন "৯০% বৃষ্টি", তাঁর জরিমানা মাত্র ০.১১। যিনি বলেছিলেন "১০% বৃষ্টি", তাঁর জরিমানা ২.৩০। বেশি জোর দিয়ে ভুল বললে শাস্তিও বেশি।

## 20. KL Divergence · কেএল ডাইভারজেন্স

**In simple words:** KL divergence measures how far your belief is from the truth. It is 0 when they match, and grows as they differ. Swapping the two gives a different number, so it is not an ordinary distance.

**Easy example:** Really, 80% of customers want tea and 20% coffee. You believe it is half and half, and prepare that way. KL measures how costly the wrong belief is.

**Real example:** It is used to train a small model to copy a big one, by keeping the small one's chances close to the big one's.

```python
from math import log

def kl(p, q):
    return sum(a * log(a / b) for a, b in zip(p, q))

truth, belief = [0.8, 0.2], [0.5, 0.5]       # tea, coffee
print(round(kl(truth, belief), 2))
print(round(kl(belief, truth), 2), "the other way round")
print(round(kl(truth, truth), 2), "when they match")
```

```output
0.19
0.22 the other way round
0.0 when they match
```

**সহজ কথায়:** আপনার ধারণা সত্যি থেকে কতটা দূরে, কেএল ডাইভারজেন্স সেটা মাপে। মিলে গেলে ০, যত অমিল তত বেশি। দুটো উল্টে দিলে সংখ্যা বদলে যায়, তাই এটা সাধারণ দূরত্বের মতো নয়।

**উদাহরণ:** আসলে ৮০% ক্রেতা চান চা, ২০% কফি। আপনি ভেবেছেন অর্ধেক-অর্ধেক, সেভাবেই বানালেন। চা কম পড়ল, কফি নষ্ট হলো। ভুল ধারণাটা কত বড়, কেএল সেটাই বলে: ০.১৯।
