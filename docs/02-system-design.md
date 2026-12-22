# System Design · সিস্টেম ডিজাইন

System design is planning how the parts of a big app work together, so it stays fast and keeps running with many users. Think of it as planning a wedding kitchen, not cooking one dinner.

সিস্টেম ডিজাইন মানে বড় একটা অ্যাপের অংশগুলো কীভাবে একসঙ্গে চলবে তার পরিকল্পনা, যাতে অনেক মানুষ এলেও অ্যাপ না থামে। এটা এক বেলার রান্না নয়, পুরো বিয়েবাড়ির রান্নার আয়োজন।

## 1. Vertical vs Horizontal Scaling · ভার্টিক্যাল বনাম হরাইজন্টাল স্কেলিং

**In simple words:** More users are coming. Vertical scaling means buying one bigger, stronger computer. Horizontal scaling means adding more ordinary computers.

**Easy example:** Many guests are coming. You can buy one giant pot (vertical), or cook in five normal pots (horizontal). If the giant pot breaks, nobody eats.

**Real example:** A small shop website starts on one server and moves to a bigger one. Later, on sale days, it runs on many servers at once.

```text
Vertical:    [ small server ]  ->  [ BIG SERVER ]
Horizontal:  [ server ]        ->  [ server ] [ server ] [ server ]
```

**সহজ কথায়:** ব্যবহারকারী বাড়লে দুটো উপায়। ভার্টিক্যাল মানে একটাই কম্পিউটার, কিন্তু আরও শক্তিশালী। হরাইজন্টাল মানে সাধারণ কম্পিউটারই, কিন্তু সংখ্যায় বেশি।

**উদাহরণ:** বাড়িতে ১০০ মেহমান। একটা বিশাল ডেকচি কিনবেন, নাকি পাঁচটা সাধারণ হাঁড়িতে রাঁধবেন? বিশাল ডেকচি ফুটো হলে সব শেষ। পাঁচ হাঁড়ির একটা নষ্ট হলেও বাকি চারটায় রান্না চলবে।

## 2. Load Balancing · লোড ব্যালেন্সিং

**In simple words:** A load balancer stands in front of many servers and shares the visitors among them, so no single server gets tired.

**Easy example:** A bank guard who says, "Counter 3 is free, please go there."

**Real example:** Nginx and HAProxy are popular programs that do this job for websites.

```python
from itertools import cycle

servers = cycle(["server-A", "server-B", "server-C"])
for visitor in range(1, 6):
    print("visitor", visitor, "->", next(servers))
```

```output
visitor 1 -> server-A
visitor 2 -> server-B
visitor 3 -> server-C
visitor 4 -> server-A
visitor 5 -> server-B
```

**সহজ কথায়:** লোড ব্যালেন্সার অনেকগুলো সার্ভারের সামনে দাঁড়িয়ে কাজ ভাগ করে দেয়, যাতে একজনের ওপর সব চাপ না পড়ে।

**উদাহরণ:** ব্যাংকে ঢুকলে দারোয়ান বলেন, "তিন নম্বর কাউন্টার খালি, ওখানে যান।" তিনি না থাকলে সবাই এক নম্বরেই ভিড় করত, আর বাকি কাউন্টার বসে থাকত।

## 3. Caching · ক্যাশিং

**In simple words:** Keep a copy of things you need often in a place that is quick to reach. The copy can become old, so you must refresh it sometimes.

**Easy example:** You keep salt on the dining table, not in the shop. You don't go to the market each time you need a pinch.

**Real example:** Redis is widely used to keep popular data in memory so the main database is asked less often.

```python
cache = {}

def price(item):
    if item in cache:
        return "from cache"
    cache[item] = 60               # pretend this was a slow database trip
    return "from database"

print(price("rice"))
print(price("rice"))
```

```output
from database
from cache
```

**সহজ কথায়:** যেটা বারবার লাগে, তার একটা কপি হাতের কাছে রাখা। তবে কপিটা পুরোনো হয়ে যেতে পারে, তাই মাঝে মাঝে বদলে নিতে হয়।

**উদাহরণ:** লবণ খাবার টেবিলেই রাখেন, প্রতিবার দোকানে দৌড়ান না। টেবিলের লবণদানি হলো ক্যাশ, আর দোকান হলো আসল ডেটাবেস।

## 4. CDN · সিডিএন

**In simple words:** CDN means Content Delivery Network. It keeps copies of pictures, videos and pages in many cities. You get the copy nearest to you, so it loads faster.

**Easy example:** A soap factory is in one city, but you buy the soap at your corner shop.

**Real example:** Netflix places its own video boxes, called Open Connect, near internet providers around the world.

```text
Without CDN:  Dhaka  ------------ very far ------------>  main server in USA
With CDN:     Dhaka  -- near -->  copy kept close by
```

**সহজ কথায়:** সিডিএন ছবি, ভিডিও আর পাতার কপি নানা শহরে রেখে দেয়। আপনি পান সবচেয়ে কাছের কপিটা, তাই তাড়াতাড়ি আসে।

**উদাহরণ:** সাবানের কারখানা চট্টগ্রামে, কিন্তু আপনি কেনেন পাড়ার দোকান থেকে। একটা সাবানের জন্য কেউ চট্টগ্রাম যায় না। পাড়ার দোকানটাই হলো সিডিএন।

## 5. Database Sharding · ডেটাবেস শার্ডিং

**In simple words:** When one database is too full, split the data into parts and keep each part on a different machine. A rule tells you which part holds what.

**Easy example:** A school with 2,000 students keeps separate registers for each class, not one giant book.

**Real example:** A big app may keep users 1 to 1,000,000 on one database and the next million on another.

```python
def shard_for(user_id):
    return "database-" + str(user_id % 3)

for user in [10, 11, 12]:
    print(user, "->", shard_for(user))
```

```output
10 -> database-1
11 -> database-2
12 -> database-0
```

**সহজ কথায়:** একটা ডেটাবেসে আর জায়গা না হলে তথ্য ভাগ করে আলাদা আলাদা কম্পিউটারে রাখা হয়। কোন তথ্য কোথায় আছে, একটা নিয়ম তা বলে দেয়।

**উদাহরণ:** স্কুলে দুই হাজার ছাত্রের নাম এক খাতায় রাখলে খুঁজতেই দিন শেষ। তাই প্রতিটা ক্লাসের আলাদা খাতা। ক্লাস ফাইভের রিনাকে খুঁজতে শুধু ক্লাস ফাইভের খাতাটাই খোলেন।

## 6. Replication · রেপ্লিকেশন

**In simple words:** Keep the **same** data on several machines. If one breaks, another has everything. Sharding splits data; replication copies it.

**Easy example:** You keep photocopies of your land papers at your brother's house too.

**Real example:** In PostgreSQL and MySQL, one main database accepts changes and its copies answer read requests.

```text
write -> [ MAIN ]  --copies to-->  [ replica 1 ]   <- read
                   --copies to-->  [ replica 2 ]   <- read
```

**সহজ কথায়:** একই তথ্য কয়েকটা কম্পিউটারে রাখা, যাতে একটা নষ্ট হলেও অন্যটায় সব পাওয়া যায়। শার্ডিং মানে ভাগ করা, রেপ্লিকেশন মানে কপি করা।

**উদাহরণ:** জমির দলিলের এক কপি আপনার আলমারিতে, এক কপি ভাইয়ের বাড়িতে। আপনার আলমারিতে পানি ঢুকলেও দলিল হারায় না।

## 7. CAP Theorem · ক্যাপ থিওরেম

**In simple words:** Your data lives on several machines. One day the link between them breaks. Now you must choose. Either refuse to answer until you are sure (consistency), or answer now with data that may be old (availability).

**Easy example:** Two brothers run two shops with one shared stock book, and the phone line is dead. A customer wants the last fan. Do you say "please wait", or sell it and risk selling it twice?

**Real example:** For a bank balance, giving an error is better than a wrong number. For a "likes" count, a slightly old number is fine.

```text
C = Consistency          everyone sees the same latest data
A = Availability         every request gets an answer
P = Partition tolerance  keeps working when the link is cut

When the link is cut: choose C or A. You cannot have both.
```

**সহজ কথায়:** তথ্য কয়েকটা কম্পিউটারে আছে, হঠাৎ তাদের যোগাযোগ কেটে গেল। তখন দুটোর একটা বেছে নিতে হয়: নিশ্চিত না হয়ে উত্তর দেব না, অথবা উত্তর দেব কিন্তু সেটা পুরোনো হতে পারে।

**উদাহরণ:** দুই ভাইয়ের দুই দোকান, মাল একটাই গুদামে। ফোন নষ্ট, আর শেষ ফ্যানটার ক্রেতা হাজির। "একটু দাঁড়ান, জেনে বলি" বললে ভুল হবে না, কিন্তু ক্রেতা বিরক্ত হবেন। এখনই বেচলে ক্রেতা খুশি, কিন্তু অন্য ভাইও হয়তো ওটাই বেচে ফেলেছেন।

## 8. Consistency Models · কনসিস্টেন্সি মডেল

**In simple words:** These are promises about how soon everyone sees a change. Strong: everyone sees it at once. Eventual: everyone sees it after a little while.

**Easy example:** Strong is an announcement on the mosque loudspeaker: everyone hears it together. Eventual is news passed from house to house.

**Real example:** Money transfer needs strong consistency. A new profile picture can be eventual, so a friend may see the old one for a minute.

```text
Strong:    write "5"  ->  everyone reads 5 immediately
Eventual:  write "5"  ->  some still read 4  ->  soon all read 5
```

**সহজ কথায়:** একটা তথ্য বদলালে অন্যরা কত তাড়াতাড়ি নতুনটা দেখবে, এটা তারই প্রতিশ্রুতি। স্ট্রং মানে সবাই সঙ্গে সঙ্গে দেখবে। ইভেনচুয়াল মানে একটু পরে হলেও সবাই দেখবে।

**উদাহরণ:** মসজিদের মাইকে ঘোষণা দিলে পুরো পাড়া একসঙ্গে শোনে, এটা স্ট্রং। আর খবরটা মুখে মুখে ছড়ালে কেউ সকালে শোনে, কেউ বিকেলে, এটা ইভেনচুয়াল।

## 9. Consistent Hashing · কনসিস্টেন্ট হ্যাশিং

**In simple words:** Put servers and data around a circle. Each piece of data belongs to the next server clockwise. If a server leaves, only its own data moves. Everything else stays where it was.

**Easy example:** Guests sit around a round table and each helper serves the guests just before them. If one helper goes home, only the next helper gets extra guests.

**Real example:** Apache Cassandra and Amazon's Dynamo design use this to spread data over many machines.

```python
servers = {10: "A", 40: "B", 80: "C"}     # places on a circle of 0 to 99

def owner(key, ring):
    later = [p for p in sorted(ring) if p >= key]
    return ring[later[0]] if later else ring[min(ring)]

keys = [5, 25, 60, 95]
print([owner(k, servers) for k in keys])
del servers[40]                            # server B breaks
print([owner(k, servers) for k in keys])
```

```output
['A', 'B', 'C', 'A']
['A', 'C', 'C', 'A']
```

**সহজ কথায়:** সার্ভার আর তথ্যকে একটা গোল চক্রে সাজানো হয়। প্রতিটা তথ্য যায় সামনের প্রথম সার্ভারে। একটা সার্ভার চলে গেলে শুধু তার তথ্যটুকুই সরে, বাকিরা যেখানে ছিল সেখানেই থাকে।

**উদাহরণ:** গোল টেবিলে মেহমান বসেছেন, তিনজন পরিবেশন করছেন, প্রত্যেকে নিজের দিকটা দেখেন। একজন চলে গেলে শুধু পাশের জন তাঁর মেহমানদের দায়িত্ব নেন। সবাইকে নতুন করে বসাতে হয় না।

## 10. Message Queues · মেসেজ কিউ

**In simple words:** One program leaves a job in a line. Another program picks it up when it is free. The first one does not have to wait.

**Easy example:** A restaurant waiter pins your order on the kitchen board and goes back to serve others. The cook takes orders one by one.

**Real example:** You upload a video and see "Processing…". Your upload is finished; the conversion job is waiting in a queue. RabbitMQ and Amazon SQS are such queues.

```python
from queue import Queue

board = Queue()
board.put("2 tea")          # waiter leaves the order and walks away
board.put("1 biryani")
while not board.empty():    # cook works at his own speed
    print("cooking", board.get())
```

```output
cooking 2 tea
cooking 1 biryani
```

**সহজ কথায়:** একজন কাজটা লাইনে রেখে চলে যায়, আরেকজন সময়মতো তুলে নিয়ে করে। প্রথমজনকে দাঁড়িয়ে থাকতে হয় না।

**উদাহরণ:** হোটেলের ওয়েটার আপনার অর্ডার কাগজে লিখে রান্নাঘরের বোর্ডে গেঁথে দেন, তারপর অন্য টেবিলে যান। বাবুর্চি একটার পর একটা কাগজ দেখে রাঁধেন। ওই বোর্ডটাই মেসেজ কিউ।

## 11. Rate Limiting · রেট লিমিটিং

**In simple words:** A rule on how many requests one person may make in a given time. It keeps the system safe from overload and abuse.

**Easy example:** "Only two packets of oil per customer." Everyone gets some, and nobody empties the shop.

**Real example:** Enter the wrong password too many times and the app says "Try again later."

```python
limit = 3
count = {}

def ask(user):
    count[user] = count.get(user, 0) + 1
    return "ok" if count[user] <= limit else "too many, wait"

for _ in range(4):
    print(ask("Karim"))
```

```output
ok
ok
ok
too many, wait
```

**সহজ কথায়:** নির্দিষ্ট সময়ে একজন কতবার চাইতে পারবে তার সীমা। এতে সিস্টেম অতিরিক্ত চাপ আর দুষ্টু লোকের হাত থেকে বাঁচে।

**উদাহরণ:** টিসিবির ট্রাকে নিয়ম, "একজন দুই লিটারের বেশি তেল পাবেন না।" নিয়ম না থাকলে প্রথম কয়েকজনই সব তুলে নিত, পেছনের মানুষ খালি হাতে ফিরত।

## 12. API Gateway · এপিআই গেটওয়ে

**In simple words:** One front door for the whole system. It checks who you are and sends your request to the right place inside.

**Easy example:** The reception desk of a hospital. You don't wander looking for the right doctor. Reception checks your card and sends you to room 12.

**Real example:** Amazon API Gateway and Kong are ready-made products for this.

```text
phone app ->  [ API GATEWAY ]  -> /orders    -> order service
              checks login     -> /payments  -> payment service
              counts requests  -> /users     -> user service
```

**সহজ কথায়:** পুরো সিস্টেমের একটাই সদর দরজা। সে আগে দেখে আপনি কে, তারপর আপনাকে ঠিক জায়গায় পাঠায়।

**উদাহরণ:** হাসপাতালের রিসেপশন। রোগী নিজে ঘরে ঘরে ডাক্তার খোঁজেন না। রিসেপশনে কার্ড দেখান, তারা বলে দেয়, "১২ নম্বর রুমে যান।"

## 13. Monolith vs Microservices · মনোলিথ বনাম মাইক্রোসার্ভিস

**In simple words:** A monolith is one big program that does everything. Microservices are many small programs, each doing one job. Big is simple to start; small pieces are easier to change separately but harder to manage.

**Easy example:** One shopkeeper who sells, cooks and delivers, compared with a market where each stall does one thing.

**Real example:** Most new products sensibly start as a monolith and split later, only if the team and traffic grow.

```text
Monolith:       [ login + orders + payment + delivery ]
Microservices:  [ login ]  [ orders ]  [ payment ]  [ delivery ]
```

**সহজ কথায়:** মনোলিথ মানে একটা বড় প্রোগ্রামেই সব কাজ। মাইক্রোসার্ভিস মানে অনেকগুলো ছোট প্রোগ্রাম, একেকটার একেক কাজ। শুরুতে একটাই সহজ, বড় হলে ভাগ করলে সুবিধা।

**উদাহরণ:** পাড়ার ছোট দোকানে একজনই চাল, ডাল, ওষুধ, খাতা সব বেচেন। বড় বাজারে মাছের দোকান আলাদা, কাপড়ের দোকান আলাদা। মাছের দোকান বন্ধ থাকলেও কাপড় কেনা যায়।

## 14. SQL vs NoSQL · এসকিউএল বনাম নোএসকিউএল

**In simple words:** SQL databases keep data in neat tables with fixed columns. NoSQL databases are more flexible, and each record can look different.

**Easy example:** SQL is a printed form where everyone fills the same boxes. NoSQL is a diary where every page can be written differently.

**Real example:** PostgreSQL and MySQL are SQL, good for money and orders. MongoDB is NoSQL and stores flexible documents.

```text
SQL table                     NoSQL documents
id | name  | phone            {"name": "Karim", "phone": "017"}
1  | Karim | 017              {"name": "Rina", "likes": ["tea", "books"]}
```

**সহজ কথায়:** এসকিউএল ডেটাবেসে তথ্য থাকে ছক কাটা টেবিলে, সবার জন্য একই ঘর। নোএসকিউএলে নিয়ম ঢিলা, একেকজনের তথ্য একেক রকম হতে পারে।

**উদাহরণ:** এসকিউএল হলো ভর্তি ফরম: নাম, বাবার নাম, ঠিকানা, সবার একই ঘর। নোএসকিউএল হলো ডায়েরি: এক পাতায় বাজারের হিসাব, আরেক পাতায় রান্নার রেসিপি।

## 15. Indexing · ইনডেক্সিং

**In simple words:** An index is a small sorted list that tells the database where each thing is. Searching becomes quick. In return it takes some space, and saving new data gets a little slower.

**Easy example:** The index pages at the back of a book. Look up "mango", see page 84, go there.

**Real example:** A shop's website finds your order by phone number at once because that column has an index.

```python
rows = [("Jamal", 40), ("Rina", 25), ("Karim", 33)]
index = {name: place for place, (name, age) in enumerate(rows)}
print(index["Karim"])
print(rows[index["Karim"]])
```

```output
2
('Karim', 33)
```

**সহজ কথায়:** ইনডেক্স হলো ছোট একটা সাজানো তালিকা, যেটা বলে দেয় কোন জিনিস কোথায়। খোঁজা তাড়াতাড়ি হয়, তবে নতুন কিছু যোগ করলে তালিকাটাও ঠিক করতে হয়।

**উদাহরণ:** বইয়ের সূচিপত্র। "আম" কোথায় আছে জানতে পুরো বই পড়েন না। সূচিপত্রে দেখেন ৮৪ পৃষ্ঠা, সোজা সেখানে যান।

## 16. Forward & Reverse Proxy · ফরোয়ার্ড ও রিভার্স প্রক্সি

**In simple words:** A proxy is a go-between. A forward proxy speaks for the **users**. A reverse proxy stands in front of the **servers**.

**Easy example:** Forward: you send your nephew to buy fish, and the seller never sees you. Reverse: you phone a company's one number, and the operator passes you to someone inside you never see.

**Real example:** An office may send all staff browsing through a forward proxy. Nginx and Cloudflare are used as reverse proxies in front of websites.

```text
Forward:  you -> [ proxy ] -> internet            hides YOU
Reverse:  internet -> [ proxy ] -> real servers   hides the SERVERS
```

**সহজ কথায়:** প্রক্সি মানে মাঝখানের লোক। ফরোয়ার্ড প্রক্সি কাজ করে ব্যবহারকারীর হয়ে। রিভার্স প্রক্সি দাঁড়ায় সার্ভারের সামনে।

**উদাহরণ:** ভাগ্নেকে মাছ কিনতে পাঠালেন, মাছওয়ালা জানলই না আসল ক্রেতা কে: এটা ফরোয়ার্ড প্রক্সি। আবার অফিসে ফোন করলে অপারেটর ধরে ভেতরে লাইন দেন, ভেতরের লোকের নম্বর আপনি জানেন না: এটা রিভার্স প্রক্সি।

## 17. Heartbeats & Health Checks · হার্টবিট ও হেলথ চেক

**In simple words:** A heartbeat is a server saying "I am alive" every few seconds. A health check is someone asking it "are you alright?" If no good answer comes, the server is taken out of work.

**Easy example:** Your son calls every night at 9. If two nights pass with no call, you worry and send someone to look.

**Real example:** Load balancers often ask a page such as `/health`. If it fails several times, visitors are sent to other servers.

```python
last_call = {"server-A": 2, "server-B": 45}   # seconds since last heartbeat

for name, seconds in last_call.items():
    print(name, "alive" if seconds < 30 else "not answering")
```

```output
server-A alive
server-B not answering
```

**সহজ কথায়:** হার্টবিট মানে সার্ভার কয়েক সেকেন্ড পরপর জানায়, "আমি ঠিক আছি।" হেলথ চেক মানে কেউ গিয়ে জিজ্ঞেস করে, "ঠিক আছ তো?" উত্তর না এলে তাকে কাজ থেকে সরিয়ে রাখা হয়।

**উদাহরণ:** বিদেশে থাকা ছেলে রোজ রাত ৯টায় ফোন করে। দুদিন ফোন না এলে মা চিন্তায় পড়েন আর কাউকে খোঁজ নিতে পাঠান।

## 18. Idempotency · আইডেমপোটেন্সি

**In simple words:** Doing the same thing twice gives the same result as doing it once. So it is safe to try again.

**Easy example:** Pressing a lift button five times. The lift still comes once.

**Real example:** You press "Pay" and the internet drops, so you press again. A good payment system knows it is the same payment and takes money only once.

```python
balance = 1000
done = set()

def pay(payment_id, amount):
    global balance
    if payment_id not in done:
        done.add(payment_id)
        balance -= amount
    return balance

print(pay("pay-77", 200))
print(pay("pay-77", 200))     # pressed twice by mistake
```

```output
800
800
```

**সহজ কথায়:** একই কাজ একবার করলে যা ফল, দশবার করলেও তাই। তাই ভুলে দুবার চাপ পড়লেও ক্ষতি নেই।

**উদাহরণ:** লিফটের বোতাম পাঁচবার চাপলেও লিফট একবারই আসে। তেমনি মোবাইলে টাকা পাঠাতে গিয়ে নেট চলে গেল, আবার চাপলেন। ভালো সিস্টেম বোঝে এটা একই লেনদেন, টাকা একবারই কাটে।

## 19. Bloom Filters · ব্লুম ফিল্টার

**In simple words:** A tiny memory that answers "have I seen this before?" It says either "definitely no" or "probably yes". It is never wrong when it says no.

**Easy example:** A guard who remembers only shirt colours. "Nobody in green came today" is certain. "Someone in red came" does not prove it was your friend.

**Real example:** Cassandra uses Bloom filters to avoid searching files that surely do not hold the data.

```python
bits = [0] * 20

def places(word):
    return [sum(map(ord, word)) % 20, len(word) * 7 % 20]

for word in ["tea", "rice"]:
    for p in places(word):
        bits[p] = 1

for word in ["tea", "mango"]:
    print(word, "probably yes" if all(bits[p] for p in places(word)) else "definitely no")
```

```output
tea probably yes
mango definitely no
```

**সহজ কথায়:** খুব অল্প জায়গায় মনে রাখার কৌশল। "আগে দেখেছ?" জিজ্ঞেস করলে বলে, "একদম না" অথবা "সম্ভবত হ্যাঁ"। "না" বললে সেটা সবসময় ঠিক।

**উদাহরণ:** দারোয়ান শুধু জামার রং মনে রাখেন। "আজ সবুজ জামার কেউ আসেনি" বললে নিশ্চিত। কিন্তু "লাল জামার একজন এসেছে" মানেই যে আপনার ভাই এসেছেন তা নয়, অন্য কেউও হতে পারেন।

## 20. Distributed Transactions · ডিস্ট্রিবিউটেড ট্রানজ্যাকশন

**In simple words:** One job touches several systems. Either **all** of them finish, or **none** do. Half-done is not allowed.

**Easy example:** Swapping goods with a stranger. Both must hand over together. If one steps back, both keep their own things.

**Real example:** Sending money between two banks. It must leave one account and reach the other, never only one of the two.

```text
Two-phase commit
1. Ask all:   "Can you do it?"   Bank A: yes    Bank B: yes
2. Tell all:  "Do it now."       both do it

If even one says no:  "Cancel."  nobody does anything
```

**সহজ কথায়:** একটা কাজে কয়েকটা সিস্টেম জড়িত। হয় সবাই কাজটা শেষ করবে, নয়তো কেউই করবে না। আধাআধি চলবে না।

**উদাহরণ:** আপনার ব্যাংক থেকে ৫০০ টাকা কাটল, কিন্তু মেয়ের ব্যাংকে পৌঁছাল না। এটা হতে দেওয়া যায় না। তাই আগে দুই ব্যাংককেই জিজ্ঞেস করা হয়, "তৈরি?" দুজনই হ্যাঁ বললে তবেই টাকা নড়ে।
