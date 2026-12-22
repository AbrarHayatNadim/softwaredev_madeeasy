# Data Structures & Algorithms · ডেটা স্ট্রাকচার ও অ্যালগরিদম

A data structure is a way to **keep** things tidy. An algorithm is a **step-by-step way** to get something done with them. A kitchen has both: shelves and jars (data structure), and a recipe (algorithm).

ডেটা স্ট্রাকচার মানে জিনিস **গুছিয়ে রাখার** নিয়ম। অ্যালগরিদম মানে কাজ করার **ধাপে ধাপে** নিয়ম। রান্নাঘরে দুটোই আছে: তাক আর বয়াম হলো ডেটা স্ট্রাকচার, আর রান্নার রেসিপি হলো অ্যালগরিদম।

## 1. Arrays · অ্যারে

**In simple words:** An array is a row of boxes placed side by side. Every box has a number, and the counting starts from 0. If you know the number, you can open that box at once.

**Easy example:** An egg tray. You can say "give me the egg in the third hole" and pick it straight away, without touching the others.

**Real example:** The photos in your phone gallery are shown from a list. Tap the 5th photo and the app opens item number 4, because it counts from 0.

```python
eggs = ["white", "brown", "white", "spotted"]
print(eggs[0])
print(eggs[3])
```

```output
white
spotted
```

**সহজ কথায়:** অ্যারে মানে পাশাপাশি রাখা এক সারি বাক্স। প্রতিটা বাক্সের একটা নম্বর আছে, আর গোনা শুরু হয় ০ থেকে। নম্বর জানলে সোজা সেই বাক্সটাই খোলা যায়।

**উদাহরণ:** ডিমের ট্রের কথা ভাবুন। "তিন নম্বর ঘরের ডিমটা দাও" বললে সরাসরি সেটাই তোলা যায়, বাকিগুলো ধরতে হয় না।

## 2. Strings · স্ট্রিং

**In simple words:** A string is text: letters joined one after another. A name, a phone message and a password are all strings.

**Easy example:** A flower garland. Each flower is one letter, and the thread holds them in order. Change the order and it becomes a different garland.

**Real example:** When you type a name in your phone contacts, the app compares your letters with every saved name.

```python
name = "Rahima"
print(len(name))
print(name[0])
print(name.upper())
```

```output
6
R
RAHIMA
```

**সহজ কথায়:** স্ট্রিং মানে লেখা, অর্থাৎ একটার পর একটা অক্ষর সাজানো। নাম, মেসেজ, পাসওয়ার্ড সবই স্ট্রিং।

**উদাহরণ:** ফুলের মালার মতো। প্রতিটা ফুল একটা অক্ষর, সুতা তাদের পরপর ধরে রাখে। "মালা" শব্দের অক্ষর উল্টে দিলে হয়ে যায় "লামা", মানেই বদলে গেল।

## 3. Hashing · হ্যাশিং

**In simple words:** Hashing turns a name into a place number by a fixed rule. Next time, you use the same rule and go straight to that place. No searching.

**Easy example:** Spice jars with labels. You don't open every jar to find turmeric. You read the label and take the right one.

**Real example:** Python's `dict` and Java's `HashMap` work this way. Websites also store a hash of your password instead of the password itself.

```python
phone_book = {"Karim": "01711", "Salma": "01822"}
print(phone_book["Salma"])
```

```output
01822
```

**সহজ কথায়:** হ্যাশিং একটা নির্দিষ্ট নিয়মে নামকে জায়গার নম্বরে বদলে দেয়। পরে একই নিয়মে হিসাব করলেই সোজা সেই জায়গায় পৌঁছানো যায়, খুঁজতে হয় না।

**উদাহরণ:** রান্নাঘরে বয়ামের গায়ে লেখা "হলুদ", "মরিচ", "জিরা"। হলুদ লাগলে সব বয়াম খুলে দেখেন না, লেখা দেখে একবারেই হলুদেরটা নেন।

## 4. Two Pointers · টু পয়েন্টার

**In simple words:** Use two fingers on a sorted list, one at the start and one at the end. Move them towards each other until you find what you need.

**Easy example:** Two people clean a long corridor, starting from opposite ends. They meet in the middle and the job is done in one pass.

**Real example:** Finding two items in a sorted price list that together cost exactly your budget, without trying every pair.

```python
prices = [10, 20, 35, 50, 70]
budget = 85
left, right = 0, len(prices) - 1
while left < right:
    total = prices[left] + prices[right]
    if total == budget:
        print(prices[left], "+", prices[right])
        break
    if total < budget:
        left += 1     # need more money, move left finger
    else:
        right -= 1    # too much, move right finger
```

```output
35 + 50
```

**সহজ কথায়:** ছোট থেকে বড় সাজানো তালিকার দুই মাথায় দুই আঙুল রাখুন। যোগফল কম হলে বাঁ আঙুল এগোবে, বেশি হলে ডান আঙুল পেছাবে। এভাবে মাঝখানে আসতে আসতে উত্তর মিলে যায়।

**উদাহরণ:** ৮৫ টাকায় ঠিক দুটো জিনিস কিনবেন। দাম সাজানো আছে ১০, ২০, ৩৫, ৫০, ৭০। সবচেয়ে সস্তা আর সবচেয়ে দামিটা ধরে শুরু করলেন, একটু একটু সরিয়ে পেলেন ৩৫ + ৫০ = ৮৫।

## 5. Sliding Window · স্লাইডিং উইন্ডো

**In simple words:** Look at a few neighbours at a time through a small window. To move on, drop one from the back and add one at the front. You don't count everything again.

**Easy example:** Looking out of a bus window. As the bus moves, one tree leaves your view and a new tree enters.

**Real example:** A health app finding your best 3 days of walking in a row.

```python
steps = [2, 5, 1, 8, 6, 3]     # thousands of steps per day
window = sum(steps[:3])
best = window
for i in range(3, len(steps)):
    window = window + steps[i] - steps[i - 3]
    best = max(best, window)
print(best)
```

```output
17
```

**সহজ কথায়:** ছোট একটা জানালা দিয়ে একসঙ্গে কয়েকটা জিনিস দেখা। জানালা একঘর সরলে পেছনের একটা বাদ যায়, সামনের একটা যোগ হয়। পুরোটা আবার গুনতে হয় না।

**উদাহরণ:** চলন্ত বাসের জানালা দিয়ে একসঙ্গে তিনটা গাছ দেখা যায়। বাস এগোলে পেছনের গাছটা চলে যায়, সামনে নতুন একটা আসে। এভাবেই বের করা যায় কোন টানা তিন দিনে দোকানে বিক্রি সবচেয়ে বেশি ছিল।

## 6. Binary Search · বাইনারি সার্চ

**In simple words:** In a sorted list, look at the middle first. If your item comes later, throw away the first half. If it comes earlier, throw away the second half. Repeat.

**Easy example:** Finding a word in a paper dictionary. You open the middle, then go left or right. You never read from page 1.

**Real example:** Among 1,000,000 sorted names, this finds one in about 20 looks. Databases use the same halving idea.

```python
pages = [3, 8, 15, 22, 40, 57, 91]
target = 57
low, high, looks = 0, len(pages) - 1, 0
while low <= high:
    looks += 1
    mid = (low + high) // 2
    if pages[mid] == target:
        print("found after", looks, "looks")
        break
    if pages[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
```

```output
found after 2 looks
```

**সহজ কথায়:** সাজানো তালিকার প্রথমে মাঝখানে দেখুন। যা খুঁজছেন তা পরে হলে আগের অর্ধেক বাদ, আগে হলে পরের অর্ধেক বাদ। বারবার অর্ধেক করলে খুব তাড়াতাড়ি পাওয়া যায়।

**উদাহরণ:** অভিধানে "মধু" শব্দটা খুঁজবেন। প্রথম পাতা থেকে পড়েন না, মাঝখানে খোলেন। দেখলেন "প" চলছে, তাহলে "ম" আরও পরে। তাই আগের অর্ধেক আর দেখার দরকার নেই।

## 7. Recursion · রিকার্শন

**In simple words:** Recursion is when a job calls a smaller copy of itself, again and again, until the job is so small that the answer is obvious.

**Easy example:** Nested dolls. Open one and there is a smaller one inside. You stop when you reach the doll that does not open.

**Real example:** Counting all files in a folder that has folders inside it, which have more folders inside.

```python
def countdown(n):
    if n == 0:            # the smallest doll: stop here
        print("done")
        return
    print(n)
    countdown(n - 1)      # same job, a little smaller

countdown(3)
```

```output
3
2
1
done
```

**সহজ কথায়:** রিকার্শন মানে একটা কাজ নিজেরই ছোট সংস্করণকে ডাকে, বারবার। কাজটা যখন একদম ছোট হয়ে যায়, তখন থামে। থামার নিয়ম না থাকলে কাজ কোনোদিন শেষ হবে না।

**উদাহরণ:** বাক্সের ভেতর বাক্স, তার ভেতর আরও ছোট বাক্স। একটার পর একটা খুলতে খুলতে শেষ ছোট বাক্সে পেলেন আংটিটা। আর খোলার কিছু নেই, তাই থামলেন।

## 8. Backtracking · ব্যাকট্র্যাকিং

**In simple words:** Try one path. If it is a dead end, go back one step and try another. Continue until something works.

**Easy example:** Walking in a maze. You hit a wall, return to the last turn and take the other road.

**Real example:** A Sudoku app fills a number, finds it causes a problem later, erases it and tries the next number.

```python
def pick(coins, target, chosen=()):
    if target == 0:
        print(chosen)
        return True
    for i, c in enumerate(coins):
        if c <= target and pick(coins[i + 1:], target - c, chosen + (c,)):
            return True
    return False          # dead end, go back

pick([5, 4, 3], 7)
```

```output
(4, 3)
```

**সহজ কথায়:** একটা পথ ধরে এগোন। পথ বন্ধ দেখলে এক ধাপ পেছনে এসে অন্য পথ ধরুন। ঠিক পথ না পাওয়া পর্যন্ত এভাবেই চলে।

**উদাহরণ:** অচেনা গলিতে বন্ধুর বাড়ি খুঁজছেন। ডানের গলি শেষ হলো দেয়ালে। মোড়ে ফিরে এসে এবার বাঁয়ের গলি ধরলেন, আর বাড়িটা পেয়ে গেলেন।

## 9. Linked Lists · লিংকড লিস্ট

**In simple words:** Each item knows only who comes next. The items can live anywhere. Adding one in the middle is easy, but to reach the 10th you must walk through the first nine.

**Easy example:** A treasure hunt. Every note tells you only where the next note is.

**Real example:** The "next song" and "previous song" buttons in a music player.

```python
class Node:
    def __init__(self, name, next=None):
        self.name, self.next = name, next

chain = Node("Karim", Node("Rina", Node("Salma")))
person = chain
while person:
    print(person.name)
    person = person.next
```

```output
Karim
Rina
Salma
```

**সহজ কথায়:** এখানে প্রত্যেকে শুধু জানে তার পরে কে আছে। মাঝখানে নতুন কাউকে ঢোকানো সহজ, কিন্তু দশ নম্বর জনের কাছে যেতে হলে আগের নয়জনকে পার হতে হয়।

**উদাহরণ:** বাচ্চারা হাত ধরে লাইন করে দাঁড়িয়েছে। প্রত্যেকে শুধু পরের জনের হাত ধরে আছে। মাঝখানে নতুন কেউ এলে দুজন হাত ছেড়ে তাকে ধরে নেয়, বাকি কাউকে নড়তে হয় না।

## 10. Stacks & Queues · স্ট্যাক ও কিউ

**In simple words:** In a stack, the last one in comes out first. In a queue, the first one in comes out first.

**Easy example:** Stack: a pile of plates, where you take the top one. Queue: people in a ticket line, where the first person is served first.

**Real example:** The Undo button is a stack, because it removes your latest change. A printer uses a queue, because the first document sent prints first.

```python
from collections import deque

plates = ["red", "blue", "green"]
print("stack gives:", plates.pop())

line = deque(["Karim", "Rina", "Salma"])
print("queue gives:", line.popleft())
```

```output
stack gives: green
queue gives: Karim
```

**সহজ কথায়:** স্ট্যাকে যে শেষে ঢোকে সে আগে বের হয়। কিউতে যে আগে আসে সে আগে যায়।

**উদাহরণ:** ধোয়া প্লেট একটার ওপর একটা রাখলে ওপরেরটাই আগে নিতে হয়, এটা স্ট্যাক। আর ট্রেনের টিকিটের লাইনে যে আগে দাঁড়িয়েছে সে আগে টিকিট পায়, এটা কিউ।

## 11. Heaps / Priority Queue · হিপ বা অগ্রাধিকার সারি

**In simple words:** A heap always keeps the most important item ready on top. It is a line where urgency matters, not who came first.

**Easy example:** A hospital emergency room. A heart patient is seen before someone with a small cut, even if the cut came first.

**Real example:** An operating system uses priorities to choose which task to run next.

```python
import heapq

patients = []
heapq.heappush(patients, (3, "small cut"))
heapq.heappush(patients, (1, "heart attack"))
heapq.heappush(patients, (2, "broken arm"))
while patients:
    print(heapq.heappop(patients)[1])
```

```output
heart attack
broken arm
small cut
```

**সহজ কথায়:** হিপ সবচেয়ে জরুরি জিনিসটাকে সবসময় সবার ওপরে রাখে। এখানে কে আগে এসেছে সেটা নয়, কার দরকার বেশি সেটাই আসল।

**উদাহরণ:** হাসপাতালের জরুরি বিভাগে হাত কাটা রোগী আগে এসেছেন, পরে এলেন হার্টের রোগী। ডাক্তার আগে হার্টের রোগীকেই দেখবেন।

## 12. Binary Trees · বাইনারি ট্রি

**In simple words:** A binary tree starts from one item at the top. Each item can have at most two children below it, a left and a right.

**Easy example:** A knockout tournament chart. The winner is on top, and every match below has two sides.

**Real example:** When a calculator reads `(2 + 3) * 4`, it can store the sum as a tree, with `*` on top.

```python
tree = ("Dadi", ("Baba", None, None), ("Chacha", None, None))

def show(node, depth=0):
    if node:
        name, left, right = node
        print("  " * depth + name)
        show(left, depth + 1)
        show(right, depth + 1)

show(tree)
```

```output
Dadi
  Baba
  Chacha
```

**সহজ কথায়:** ওপরে একজন, তার নিচে বড়জোর দুজন, তাদের প্রত্যেকের নিচে আবার বড়জোর দুজন। এই গাছটা উল্টো, শিকড় থাকে ওপরে।

**উদাহরণ:** ওপরে দাদি, নিচে তাঁর দুই ছেলে: বাবা আর চাচা। তাঁদের নিচে তাঁদের সন্তান। কারও যদি দুজনের বেশি সন্তান না থাকে, তাহলে এই বংশতালিকাটাই একটা বাইনারি ট্রি।

## 13. Binary Search Trees · বাইনারি সার্চ ট্রি

**In simple words:** This is a binary tree with one rule: smaller goes left, bigger goes right. So at each step you know which way to walk.

**Easy example:** Guess my number. "Is it more than 50?" Each answer sends you to one side only.

**Real example:** Java's `TreeMap` keeps its keys sorted with a self-balancing tree of this kind.

```python
def insert(node, value):
    if node is None:
        return [value, None, None]
    side = 1 if value < node[0] else 2      # 1 = left, 2 = right
    node[side] = insert(node[side], value)
    return node

def in_order(node):
    return in_order(node[1]) + [node[0]] + in_order(node[2]) if node else []

root = None
for v in [50, 30, 70, 20, 40]:
    root = insert(root, v)
print(in_order(root))
```

```output
[20, 30, 40, 50, 70]
```

**সহজ কথায়:** এটা এমন গাছ যেখানে ছোট সংখ্যা যায় বাঁয়ে, বড় সংখ্যা যায় ডানে। তাই খোঁজার সময় প্রতি ধাপে বোঝা যায় কোন দিকে যেতে হবে।

**উদাহরণ:** জুতার দোকানে দোকানি বললেন, "৪০-এর ছোট মাপ বাঁয়ের তাকে, বড় মাপ ডানের তাকে।" আপনার লাগবে ৩৮। সোজা বাঁয়ে গেলেন, ডানের তাক দেখারই দরকার হলো না।

## 14. Tries · ট্রাই

**In simple words:** A trie stores words letter by letter. Words that begin the same share the same path. It is made for "words starting with…".

**Easy example:** Walking down a road where each turn is a letter. "Ban" is one road. From there one turn leads to "Bank" and another to "Bangla".

**Real example:** Suggestions that appear when you type the first few letters of a word can be built with a trie.

```python
trie = {}
for word in ["bank", "bangla", "tea"]:
    node = trie
    for letter in word:
        node = node.setdefault(letter, {})
    node["end"] = True

def words(node, prefix):
    for key, child in node.items():
        if key == "end":
            print(prefix)
        else:
            words(child, prefix + key)

words(trie["b"]["a"]["n"], "ban")
```

```output
bank
bangla
```

**সহজ কথায়:** ট্রাই শব্দ জমা রাখে অক্ষর ধরে ধরে। যে শব্দগুলোর শুরু এক, তারা একই পথ ভাগ করে নেয়।

**উদাহরণ:** মোবাইলে "বাং" লিখলেই নিচে আসে "বাংলা", "বাংলাদেশ"। কারণ দুটো শব্দ একই পথে শুরু, পরে গিয়ে আলাদা হয়েছে। ফোনকে সব শব্দ খুঁজতে হয় না।

## 15. Graphs: BFS & DFS · গ্রাফ: বিএফএস ও ডিএফএস

**In simple words:** A graph is dots joined by lines, such as people and friendships. BFS visits the nearest ones first, ring by ring. DFS follows one path to its end, then comes back.

**Easy example:** You lost your keys. BFS: check every room quickly, then check deeper. DFS: search one room completely, down to the last drawer, before the next room.

**Real example:** "People you may know" suggestions come from looking at friends of friends, which is a BFS idea.

```python
from collections import deque
friends = {"You": ["Rina", "Karim"], "Rina": ["Salma"], "Karim": ["Jamal"],
           "Salma": [], "Jamal": []}

def bfs(start):
    seen, line = [start], deque([start])
    while line:
        for f in friends[line.popleft()]:
            if f not in seen:
                seen.append(f)
                line.append(f)
    return seen

def dfs(person, seen):
    seen.append(person)
    for f in friends[person]:
        if f not in seen:
            dfs(f, seen)
    return seen

print("BFS:", bfs("You"))
print("DFS:", dfs("You", []))
```

```output
BFS: ['You', 'Rina', 'Karim', 'Salma', 'Jamal']
DFS: ['You', 'Rina', 'Salma', 'Karim', 'Jamal']
```

**সহজ কথায়:** গ্রাফ মানে কিছু বিন্দু, আর তাদের মধ্যে যোগাযোগের দাগ। বিএফএস আগে কাছের সবাইকে দেখে, তারপর দূরে যায়। ডিএফএস এক পথ ধরে শেষ পর্যন্ত যায়, তারপর ফিরে এসে অন্য পথ ধরে।

**উদাহরণ:** বিয়ের দাওয়াত দিচ্ছেন। আগে পাশের সব বাড়ি, তারপর একটু দূরের বাড়ি: এটা বিএফএস। আর এক চাচার বাড়ি গিয়ে তাঁর ছেলে, তারপর তাঁর নাতির বাড়ি পর্যন্ত শেষ করে ফেরা: এটা ডিএফএস।

## 16. Topological Sort · টপোলজিক্যাল সর্ট

**In simple words:** Some jobs must be done before others. Topological sort gives you an order where nothing is done too early.

**Easy example:** Getting dressed. Socks before shoes, always. The watch can go on any time.

**Real example:** When you install software, the installer first installs the other pieces it depends on.

```python
from graphlib import TopologicalSorter

needs = {
    "cook rice": ["wash rice"],
    "wash rice": ["buy rice"],
    "eat": ["cook rice"],
}
print(list(TopologicalSorter(needs).static_order()))
```

```output
['buy rice', 'wash rice', 'cook rice', 'eat']
```

**সহজ কথায়:** কিছু কাজ অন্য কাজের আগে করতেই হয়। টপোলজিক্যাল সর্ট এমন একটা ক্রম বানায়, যাতে কোনো কাজ সময়ের আগে এসে না পড়ে।

**উদাহরণ:** ভাত খেতে হলে আগে চাল কেনা, তারপর ধোয়া, তারপর রান্না, শেষে খাওয়া। আগে রান্না করে পরে চাল কেনা তো যায় না!

## 17. Dijkstra's Shortest Path · ডাইকস্ট্রার সবচেয়ে ছোট পথ

**In simple words:** It finds the cheapest way from one place to all others. It always goes next to the nearest place not yet finished. It works when no road has a negative cost.

**Easy example:** Two buses at 10 minutes each may be quicker than one direct bus that takes 40 minutes.

**Real example:** Map and navigation apps build on this idea to find the quickest route.

```python
import heapq
roads = {"Home": {"Market": 10, "School": 40}, "Market": {"School": 10}, "School": {}}

best = {"Home": 0}
heap = [(0, "Home")]
while heap:
    time, place = heapq.heappop(heap)
    if time > best[place]:
        continue
    for nxt, minutes in roads[place].items():
        if time + minutes < best.get(nxt, float("inf")):
            best[nxt] = time + minutes
            heapq.heappush(heap, (best[nxt], nxt))
print(best)
```

```output
{'Home': 0, 'Market': 10, 'School': 20}
```

**সহজ কথায়:** এক জায়গা থেকে বাকি সব জায়গায় সবচেয়ে কম খরচে যাওয়ার পথ বের করে। প্রতিবার সবচেয়ে কাছের জায়গাটা আগে ধরে, তারপর সেখান থেকে হিসাব করে।

**উদাহরণ:** বাড়ি থেকে স্কুলে সোজা রাস্তায় জ্যাম, লাগে ৪০ মিনিট। বাজার হয়ে ঘুরে গেলে ১০ + ১০ = ২০ মিনিট। দেখতে ঘোরা পথ হলেও আসলে এটাই তাড়াতাড়ি।

## 18. Union-Find · ইউনিয়ন-ফাইন্ড

**In simple words:** It keeps track of groups. It does two things: join two groups, and tell if two people are in the same group.

**Easy example:** Two families become one through a wedding. Now every cousin on both sides belongs to one big family.

**Real example:** Checking whether two computers in a network are connected to each other, directly or through others.

```python
leader = {p: p for p in ["Karim", "Rina", "Salma", "Jamal"]}

def find(p):
    while leader[p] != p:
        p = leader[p]
    return p

def union(a, b):
    leader[find(a)] = find(b)

union("Karim", "Rina")
union("Rina", "Salma")
print(find("Karim") == find("Salma"))
print(find("Karim") == find("Jamal"))
```

```output
True
False
```

**সহজ কথায়:** কে কোন দলে আছে তার হিসাব রাখে। কাজ দুটো: দুই দলকে এক করা, আর দুজন একই দলের কি না তা বলা।

**উদাহরণ:** করিমের পরিবারে রিনার বিয়ে হলো, দুই পরিবার এক হলো। পরে রিনার বোনের বিয়েতে আরেক পরিবার যোগ হলো। এখন কেউ যদি জিজ্ঞেস করে "করিম আর সালমা কি আত্মীয়?", দুজনের মুরুব্বি এক কি না দেখলেই উত্তর মেলে।

## 19. Dynamic Programming · ডায়নামিক প্রোগ্রামিং

**In simple words:** Break a big problem into small ones, and write down each small answer. When the same small problem comes again, read the note instead of working it out again.

**Easy example:** What is 1+1+1+1+1? Five. Add one more +1. You say six at once, because you remembered five.

**Real example:** `git diff` and spell checkers compare two texts using this kind of idea.

```python
# In how many ways can you climb 10 stairs, taking 1 or 2 at a time?
ways = [1, 1]
for step in range(2, 11):
    ways.append(ways[step - 1] + ways[step - 2])
print(ways[10])
```

```output
89
```

**সহজ কথায়:** বড় সমস্যাকে ছোট ছোট ভাগ করুন, আর প্রতিটা ছোট উত্তর খাতায় লিখে রাখুন। একই হিসাব আবার এলে নতুন করে না কষে খাতা দেখে বলে দিন।

**উদাহরণ:** দোকানি জানেন ৫ কেজি চালের দাম ৩০০ টাকা। কেউ ৬ কেজি চাইলে শুরু থেকে গোনেন না, ৩০০-র সঙ্গে আর ১ কেজির ৬০ টাকা যোগ করে বলেন ৩৬০।

## 20. Greedy · গ্রিডি

**In simple words:** At each step, take what looks best right now, and never look back. It is fast and simple. But it is not always right, so you must check that it fits the problem.

**Easy example:** Giving change with the biggest notes first: for 80 taka, a 50, a 20 and a 10.

**Real example:** Huffman coding, used inside ZIP files, builds short codes greedily for the letters used most.

```python
def change(amount, notes):
    given = []
    for note in notes:             # biggest first
        while amount >= note:
            given.append(note)
            amount -= note
    return given

print(change(80, [50, 20, 10]))
print(change(6, [4, 3, 1]))        # greedy fails: 3 + 3 is better
```

```output
[50, 20, 10]
[4, 1, 1]
```

**সহজ কথায়:** প্রতি ধাপে এই মুহূর্তে যেটা সবচেয়ে ভালো মনে হয় সেটাই নিন, পেছনে তাকাবেন না। কাজ তাড়াতাড়ি হয়, তবে সবসময় সেরা উত্তর মেলে না।

**উদাহরণ:** দোকানি ৮০ টাকা ফেরত দেবেন। আগে সবচেয়ে বড় নোট ৫০, তারপর ২০, তারপর ১০। তিনটা নোটেই কাজ শেষ, খুচরা গুনতে হলো না।
