# Microservices · মাইক্রোসার্ভিস

Microservices means building one big app as many small programs that work together. In this chapter, imagine a food delivery app with separate teams for orders, payment and delivery.

মাইক্রোসার্ভিস মানে একটা বড় অ্যাপকে অনেকগুলো ছোট প্রোগ্রামে ভাগ করে বানানো। এই অধ্যায়ে একটা খাবার ডেলিভারি অ্যাপ কল্পনা করুন, যেখানে অর্ডার, টাকা আর ডেলিভারির আলাদা আলাদা দল।

## 1. Monolith vs Microservices · এক দোকান, নাকি অনেক দোকান

**In simple words:** In a monolith, all features are released together as one program. In microservices, each feature is its own program with its own team and its own release day.

**Easy example:** In a joint family with one kitchen, everybody eats the same meal at the same time. With separate kitchens each family cooks when it likes, but must buy its own pots.

**Real example:** Amazon and Netflix both moved from one large system to many services as they grew. Small teams often do better staying with one.

```text
Choose a monolith when       the team is small, the product is new
Choose microservices when    many teams block each other,
                             or one part needs far more power than the rest
```

**সহজ কথায়:** মনোলিথে সব কাজ এক প্রোগ্রামে, তাই ছোট একটা বদলেও পুরোটা আবার চালু করতে হয়। মাইক্রোসার্ভিসে প্রতিটা কাজ আলাদা, তাই একটা বদলালে বাকিগুলোয় হাত পড়ে না। তবে আলাদা রাখার খরচ আর ঝামেলা বেশি।

**উদাহরণ:** যৌথ পরিবারে এক চুলা: সবাই একসঙ্গে একই রান্না খায়, খরচও কম। আলাদা চুলা হলে যে যার মতো রাঁধে, কিন্তু প্রত্যেকের হাঁড়ি-পাতিলও আলাদা কিনতে হয়।

## 2. Service Boundaries (DDD) · সার্ভিসের সীমানা

**In simple words:** Decide what belongs to which service by following the business itself. DDD, Domain-Driven Design, says: let each part of the business own its own words and rules.

**Easy example:** At a wedding, one uncle handles food, another handles guests. If both handle the food, there will be a fight.

**Real example:** To the delivery team, "customer" means an address and a phone. To the payment team, "customer" means a card and a bill. Each keeps its own version.

```text
ORDER service      what was ordered, how many
PAYMENT service    how much, paid or not
DELIVERY service   which address, which rider
```

**সহজ কথায়:** কোন কাজ কোন সার্ভিসের, সেটা ব্যবসার ভাগ দেখে ঠিক করা। প্রত্যেকে নিজের কাজের মালিক, অন্যের কাজে হাত দেয় না।

**উদাহরণ:** বিয়েবাড়িতে এক মামা দেখেন খাবার, এক চাচা দেখেন মেহমান। দুজনই যদি রান্নাঘরে ঢোকেন, ঝগড়া লাগবে। তাই আগেই সীমানা ঠিক করা ভালো।

## 3. API Gateway · মাইক্রোসার্ভিসে এপিআই গেটওয়ে

**In simple words:** With twenty services, the phone app should not need twenty addresses. It talks to one gateway, which can also collect answers from several services and send back one.

**Easy example:** At a food court you tell one cashier everything. He collects fish from one stall, juice from another, and gives you a single tray.

**Real example:** One "home screen" request goes to the gateway, which asks the user, offers and restaurants services.

```python
def user_service():   return {"name": "Rina"}
def offer_service():  return {"offer": "10% off"}

def gateway_home():
    return {**user_service(), **offer_service()}

print(gateway_home())
```

```output
{'name': 'Rina', 'offer': '10% off'}
```

**সহজ কথায়:** বিশটা সার্ভিস থাকলেও ফোনের অ্যাপ কথা বলে একজনের সঙ্গে। গেটওয়ে নিজে ভেতরের কয়েকজনের কাছ থেকে উত্তর এনে একসঙ্গে ফেরত দেয়।

**উদাহরণ:** ফুড কোর্টে একজন ক্যাশিয়ারকেই সব বললেন। তিনি এক দোকান থেকে মাছ, আরেক দোকান থেকে শরবত এনে এক ট্রেতে দিলেন। আপনাকে দোকানে দোকানে ঘুরতে হলো না।

## 4. Service Discovery · সার্ভিস ডিসকভারি

**In simple words:** Services start, stop and move all the time, so their addresses change. Service discovery is a live address book: ask by name, get the current address.

**Easy example:** You don't remember your cousin's new number. You ask your aunt, who always has everyone's latest number.

**Real example:** In Kubernetes, one service can reach another simply by name, for example `http://payment`.

```python
address_book = {}

def register(name, address):
    address_book[name] = address

register("payment", "10.0.0.5")
register("payment", "10.0.0.9")     # it moved to a new machine
print(address_book["payment"])
```

```output
10.0.0.9
```

**সহজ কথায়:** সার্ভিসগুলো বারবার জায়গা বদলায়, তাই ঠিকানাও বদলায়। সার্ভিস ডিসকভারি হলো সবসময় হালনাগাদ থাকা ঠিকানার খাতা। নাম বললেই এখনকার ঠিকানা মেলে।

**উদাহরণ:** খালাতো ভাই আবার বাসা বদলেছে। আপনি ঠিকানা জানেন না, কিন্তু খালা জানেন। খালাকে জিজ্ঞেস করলেই নতুন ঠিকানা পান।

## 5. Sync vs Async Communication · সিঙ্ক বনাম অ্যাসিঙ্ক যোগাযোগ

**In simple words:** Sync: you ask and wait for the answer. Async: you leave a message and carry on with your work.

**Easy example:** A phone call is sync, because both must be there. A letter or voice message is async.

**Real example:** Checking whether a card payment passed is sync, because the user is waiting. Sending the receipt email is async.

```text
Sync:   Order --"is it paid?"--> Payment    (waits)    <--"yes"--
Async:  Order --"order placed"--> [ queue ]            (moves on)
                                     '--> Email service, a bit later
```

**সহজ কথায়:** সিঙ্ক মানে জিজ্ঞেস করে উত্তরের জন্য দাঁড়িয়ে থাকা। অ্যাসিঙ্ক মানে খবর রেখে নিজের কাজে চলে যাওয়া।

**উদাহরণ:** ফোনে কথা বলা সিঙ্ক, দুজনকেই তখন থাকতে হয়। ভয়েস মেসেজ অ্যাসিঙ্ক, পাঠিয়ে দিলেন, সে সময় পেলে শুনবে।

## 6. REST vs gRPC · রেস্ট বনাম জিআরপিসি

**In simple words:** REST usually sends readable text and works everywhere. gRPC sends compact binary data with a strict contract, and is quicker between servers.

**Easy example:** REST is a letter in plain language that anyone can read. gRPC is a printed bank slip: fixed boxes, quick to process, but both sides need the same form.

**Real example:** A common mix: REST for the public and for browsers, gRPC between services inside.

```text
             REST                      gRPC
Data         usually JSON (text)       Protocol Buffers (binary)
Easy to read yes                       needs a tool
Best for     public APIs, browsers     service to service
```

**সহজ কথায়:** রেস্টে সাধারণত পড়ার মতো লেখা যায়, সব জায়গায় চলে। জিআরপিসিতে যায় ছোট সাংকেতিক তথ্য, নিয়ম কড়া, কিন্তু গতি বেশি।

**উদাহরণ:** রেস্ট হলো সাধারণ ভাষায় লেখা চিঠি, যে কেউ পড়তে পারে। জিআরপিসি হলো ব্যাংকের জমা স্লিপ: বাঁধা ঘর, কাজ তাড়াতাড়ি হয়, কিন্তু দুই পক্ষের কাছেই একই ফরম থাকতে হয়।

## 7. Kafka & RabbitMQ · কাফকা ও র‍্যাবিটএমকিউ

**In simple words:** Both carry messages between programs. RabbitMQ is usually used like a post office: deliver the message, then remove it. Kafka is like a diary: events are written in order and kept for a time, so many readers can read them, even again.

**Easy example:** RabbitMQ is a letter handed to you. Kafka is the notice board at the school, which every class can read.

**Real example:** Kafka was first built at LinkedIn for huge streams of activity. RabbitMQ is often chosen for background jobs.

```python
kafka_log = ["order placed", "order paid", "order delivered"]
position = {"email-service": 0, "report-service": 2}    # each reader's bookmark

for reader, start in position.items():
    print(reader, "reads", kafka_log[start:])
```

```output
email-service reads ['order placed', 'order paid', 'order delivered']
report-service reads ['order delivered']
```

**সহজ কথায়:** দুটোই এক প্রোগ্রামের খবর আরেক প্রোগ্রামে পৌঁছায়। র‍্যাবিটএমকিউ সাধারণত ডাকপিয়নের মতো: চিঠি দিয়ে দিলেই শেষ। কাফকা খাতার মতো: খবর পরপর লেখা থাকে, অনেকে পড়তে পারে, আবারও পড়তে পারে।

**উদাহরণ:** ডাকপিয়ন চিঠিটা আপনার হাতে দিলেন, তাঁর কাছে আর নেই: র‍্যাবিটএমকিউ। স্কুলের নোটিশ বোর্ডে লেখা টাঙানো রইল, সব ক্লাস এসে নিজের সময়ে পড়ল: কাফকা।

## 8. Event-Driven Architecture · ইভেন্ট-ড্রিভেন আর্কিটেকচার

**In simple words:** A service announces "this happened". It does not tell others what to do. Whoever cares reacts on their own.

**Easy example:** The school bell rings. Students leave, the guard opens the gate, the tea seller lights his stove. The bell gave no orders to anyone.

**Real example:** "Order placed" is announced once. The kitchen, email and points services each do their own part.

```python
listeners = [
    lambda order: print("kitchen: cook order", order),
    lambda order: print("email: send receipt for", order),
    lambda order: print("points: add 5 for", order),
]

def announce(order):
    for react in listeners:
        react(order)

announce(77)
```

```output
kitchen: cook order 77
email: send receipt for 77
points: add 5 for 77
```

**সহজ কথায়:** একটা সার্ভিস শুধু জানায়, "এটা ঘটেছে।" কাকে কী করতে হবে তা বলে না। যার দরকার, সে নিজেই কাজ শুরু করে।

**উদাহরণ:** স্কুলের ছুটির ঘণ্টা বাজল। ছাত্ররা বের হলো, দারোয়ান গেট খুললেন, ঝালমুড়িওয়ালা তৈরি হলেন। ঘণ্টা কাউকে হুকুম দেয়নি, শুধু জানিয়েছে।

## 9. Database per Service · প্রতি সার্ভিসের নিজের ডেটাবেস

**In simple words:** Each service keeps its own data. Others may not open its database; they must ask the service.

**Easy example:** Every family has its own cupboard. If you need sugar from next door, you knock and ask. You don't open their cupboard.

**Real example:** The payment team can change its tables freely, because no other team's code reads them directly.

```text
Right:  Order  --asks-->  Payment service  -->  payment database
Wrong:  Order  ------------ reaches into ---->  payment database
```

**সহজ কথায়:** প্রতিটা সার্ভিসের তথ্য তার নিজের কাছে। অন্য কেউ সোজা তার ডেটাবেস খুলতে পারবে না, তাকে জিজ্ঞেস করে নিতে হবে।

**উদাহরণ:** পাশের বাসা থেকে চিনি লাগলে দরজায় টোকা দিয়ে চান। নিজে ঢুকে তাদের আলমারি খোলেন না। তাই তারা আলমারি নতুন করে সাজালেও আপনার অসুবিধা হয় না।

## 10. Saga Pattern · সাগা প্যাটার্ন

**In simple words:** A long job is done as small steps in different services. If a later step fails, the earlier steps are undone one by one with opposite actions.

**Easy example:** You booked a hall, then a cook, and then the wedding date moved. So you cancel the cook, then cancel the hall.

**Real example:** Trip booking: the flight is booked, the hotel is booked, the car fails. The system cancels the hotel and the flight.

```python
def book(steps):
    done = []
    for name, works in steps:
        if works:
            print("book", name)
            done.append(name)
        else:
            print(name, "failed")
            for d in reversed(done):
                print("cancel", d)
            return

book([("flight", True), ("hotel", True), ("car", False)])
```

```output
book flight
book hotel
car failed
cancel hotel
cancel flight
```

**সহজ কথায়:** বড় কাজ ছোট ছোট ধাপে হয়, একেক ধাপ একেক সার্ভিসে। মাঝপথে একটা ধাপ আটকে গেলে আগের ধাপগুলো উল্টো দিক থেকে একে একে বাতিল করা হয়।

**উদাহরণ:** বেড়াতে যাবেন। বাসের টিকিট হলো, হোটেলও হলো, কিন্তু গাড়ি পাওয়া গেল না। তাহলে আগে হোটেল বাতিল, তারপর বাসের টিকিট ফেরত।

## 11. CQRS · সিকিউআরএস

**In simple words:** CQRS means Command Query Responsibility Segregation. Use one model for **changing** data and another for **reading** it, because the two have different needs.

**Easy example:** A kitchen has a back door for bringing in vegetables and a front counter for serving food. They don't get in each other's way.

**Real example:** An online shop saves orders in one database and keeps a separate, ready-made copy for quick searching.

```python
orders = []                    # write side: every detail
total_by_item = {}             # read side: ready-made answers

def place_order(item, price):
    orders.append((item, price))
    total_by_item[item] = total_by_item.get(item, 0) + price

place_order("tea", 10)
place_order("tea", 10)
print(total_by_item["tea"])    # no adding up needed when reading
```

```output
20
```

**সহজ কথায়:** লেখার জন্য এক ব্যবস্থা, পড়ার জন্য আরেক ব্যবস্থা। কারণ দুটোর দরকার আলাদা।

**উদাহরণ:** হোটেলের পেছনের দরজা দিয়ে বাজার ঢোকে, সামনের কাউন্টার দিয়ে খাবার যায়। একই দরজায় দুটো হলে ধাক্কাধাক্কি লাগত।

## 12. Event Sourcing · ইভেন্ট সোর্সিং

**In simple words:** Don't save only the final number. Save every event that happened, in order. You can always work out the present, or any past day, from the events.

**Easy example:** A bank passbook. It lists each deposit and withdrawal, and the balance comes from adding them up.

**Real example:** Accountants have worked this way for centuries. A wrong entry is not erased; a correcting entry is added.

```python
passbook = [+1000, -200, +50]
print("today:", sum(passbook))
print("after 2 entries:", sum(passbook[:2]))
```

```output
today: 850
after 2 entries: 800
```

**সহজ কথায়:** শুধু শেষ ফলটা না রেখে, যা যা ঘটেছে সব পরপর লিখে রাখা। সেই লেখা যোগ করলেই আজকের অবস্থা জানা যায়, আগের যেকোনো দিনেরটাও।

**উদাহরণ:** ব্যাংকের পাসবই। জমা ১০০০, তোলা ২০০, জমা ৫০। যোগ-বিয়োগ করলে এখন আছে ৮৫০। শুধু "৮৫০" লেখা থাকলে টাকা কোথায় গেল তা আর বোঝা যেত না।

## 13. Circuit Breaker · সার্কিট ব্রেকার

**In simple words:** If another service keeps failing, stop calling it for a while. Give a quick "not now" instead of waiting each time. Later, try once to see if it is well again.

**Easy example:** The electric breaker at home. When something goes wrong, it switches off and saves the house.

**Real example:** If the "recommended for you" service is down, the shop page still opens, only without recommendations.

```python
failures = 0

def call_payment():
    global failures
    if failures >= 3:
        return "breaker open: not calling"
    failures += 1                 # pretend the call failed
    return "tried and failed"

for _ in range(4):
    print(call_payment())
```

```output
tried and failed
tried and failed
tried and failed
breaker open: not calling
```

**সহজ কথায়:** কোনো সার্ভিস বারবার ব্যর্থ হলে কিছুক্ষণ তাকে ডাকা বন্ধ রাখা। পরে একবার ডেকে দেখা ঠিক হয়েছে কি না। এতে বাকি সিস্টেম আটকে যায় না।

**উদাহরণ:** বাসার বিদ্যুতের ব্রেকার। কোথাও গোলমাল হলে নিজেই নেমে যায়, পুরো বাড়ি বাঁচে। ঠিক হলে আবার তুলে দেন।

## 14. Retries & Timeouts · রিট্রাই ও টাইমআউট

**In simple words:** Timeout: don't wait forever, give up after some seconds. Retry: try again, but wait a little longer each time, and stop after a few tries.

**Easy example:** Nobody picks up the phone. You hang up after some rings, call again in 1 minute, then in 5 minutes. You don't dial 100 times in a row.

**Real example:** Waiting 1, 2, 4, 8 seconds between tries is called exponential backoff. Adding a little randomness stops everyone from retrying at the same moment.

```python
answers = ["busy", "busy", "hello!"]      # pretend phone answers

for attempt, answer in enumerate(answers):
    if answer != "busy":
        print("connected:", answer)
        break
    print("busy, wait", 2 ** attempt, "seconds")
```

```output
busy, wait 1 seconds
busy, wait 2 seconds
connected: hello!
```

**সহজ কথায়:** টাইমআউট মানে অনন্তকাল অপেক্ষা না করে কিছুক্ষণ পর হাল ছাড়া। রিট্রাই মানে আবার চেষ্টা, তবে প্রতিবার একটু বেশি বিরতি দিয়ে, আর কয়েকবারের পর থামা।

**উদাহরণ:** মেয়েকে ফোন করলেন, ধরল না। এক মিনিট পর আবার, তারপর পাঁচ মিনিট পর। একটানা একশোবার ফোন করলে তার ফোনই ব্যস্ত থাকবে, কথা হবে না।

## 15. Load Balancing · মাইক্রোসার্ভিসে লোড ব্যালেন্সিং

**In simple words:** Each small service may run as several copies. The caller, or something in between, picks one copy for each request, for example the least busy one.

**Easy example:** At a supermarket you join the shortest queue.

**Real example:** On a holiday evening the order service may run 20 copies while the settings service runs only 2.

```python
waiting = {"copy-1": 7, "copy-2": 2, "copy-3": 5}
print(min(waiting, key=waiting.get))
```

```output
copy-2
```

**সহজ কথায়:** প্রতিটা সার্ভিসের কয়েকটা কপি চলে। প্রতিটা অনুরোধের জন্য একটা কপি বেছে নেওয়া হয়, যেমন যার হাতে কাজ সবচেয়ে কম।

**উদাহরণ:** সুপারশপে টাকা দিতে গিয়ে যে লাইনটা সবচেয়ে ছোট, সেখানেই দাঁড়ান। ঈদের আগে ভিড় বাড়লে দোকান আরও কাউন্টার খুলে দেয়।

## 16. Docker · ডকার

**In simple words:** Docker packs a program with everything it needs into one box, called a container. The box runs the same way on any computer that has Docker.

**Easy example:** A lunch box with rice, curry, salt and spoon. Wherever you open it, the meal is complete.

**Real example:** It ends the old excuse, "but it works on my computer!"

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY app.py .
CMD ["python", "app.py"]
```

**সহজ কথায়:** ডকার একটা প্রোগ্রামকে তার দরকারি সবকিছুসহ একটা বাক্সে ভরে দেয়। সেই বাক্স যে কম্পিউটারেই খুলুন, একইভাবে চলে।

**উদাহরণ:** টিফিন বাক্স। ভাত, তরকারি, লবণ, চামচ সব ভেতরে। অফিসে খুলুন বা ট্রেনে, খাবার পুরোটাই আছে, কারও কাছে লবণ চাইতে হয় না।

## 17. Kubernetes · কুবারনেটিস

**In simple words:** Kubernetes looks after many containers. You say "keep 3 copies running". If one dies, it starts another by itself.

**Easy example:** A hostel manager told to keep three cooks on duty. If one falls ill, he finds a replacement without asking you.

**Real example:** Kubernetes began at Google. It is often written K8s, because there are 8 letters between K and s.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata: { name: tea-shop }
spec:
  replicas: 3                 # always keep 3 copies
  selector: { matchLabels: { app: tea } }
  template:
    metadata: { labels: { app: tea } }
    spec:
      containers:
        - { name: tea, image: "teashop:1.0" }
```

**সহজ কথায়:** কুবারনেটিস অনেকগুলো কনটেইনার (ডকারের বাক্স) দেখাশোনা করে। আপনি বলেন "সবসময় তিনটা চালু রাখো"। একটা বন্ধ হলে সে নিজেই আরেকটা চালু করে।

**উদাহরণ:** হোস্টেলের ম্যানেজারকে বললেন, "রান্নাঘরে সবসময় তিনজন বাবুর্চি থাকবে।" একজন অসুস্থ হলে ম্যানেজার নিজেই আরেকজন আনেন, আপনাকে ভাবতে হয় না।

## 18. Service Mesh · সার্ভিস মেশ

**In simple words:** Every service gets a small helper that handles its network talk: locking messages, retrying, counting. The service itself only does its own work.

**Easy example:** Every officer gets an assistant who handles all letters: sealing, sending, resending. The officers just do their job.

**Real example:** Istio and Linkerd are well-known service meshes.

```text
[ order ]--[ helper ] ==== locked message ==== [ helper ]--[ payment ]
                \                                /
                 '------ rules and counts ------'
```

**সহজ কথায়:** প্রতিটা সার্ভিসের সঙ্গে একজন ছোট সহকারী থাকে। বার্তা গোপন রাখা, আবার পাঠানো, গোনা, সব সে দেখে। সার্ভিস শুধু নিজের আসল কাজটা করে।

**উদাহরণ:** প্রতিটা অফিসারের একজন করে সহকারী। চিঠি খামে ভরা, পাঠানো, না পৌঁছালে আবার পাঠানো, সব সহকারীর কাজ। অফিসার শুধু বলেন, "চিঠিটা পাঠান।"

## 19. Distributed Tracing · ডিস্ট্রিবিউটেড ট্রেসিং

**In simple words:** One request passes through many services. Give it one tracking number and write down the time at every stop. Then you can see where it got slow.

**Easy example:** A courier parcel. With one tracking number you see: left Dhaka, reached Cumilla, delivered in Chattogram.

**Real example:** Jaeger and Zipkin show these journeys as coloured bars. OpenTelemetry is a common way to collect them.

```python
trace = {"id": "abc-1", "gateway": 5, "order": 20, "payment": 900}   # milliseconds
stops = {k: v for k, v in trace.items() if k != "id"}
print("slowest stop:", max(stops, key=stops.get))
```

```output
slowest stop: payment
```

**সহজ কথায়:** একটা অনুরোধ অনেক সার্ভিস ঘুরে আসে। তাকে একটা নম্বর দিয়ে প্রতিটা জায়গায় সময় লিখে রাখলে বোঝা যায় কোথায় দেরি হলো।

**উদাহরণ:** কুরিয়ারের পার্সেল। একটা নম্বর দিয়েই দেখা যায়: ঢাকা থেকে ছাড়ল সকালে, কুমিল্লায় আটকে ছিল দুই দিন। দেরি কোথায় হয়েছে, এখন পরিষ্কার।

## 20. Logging & Monitoring · লগিং ও মনিটরিং

**In simple words:** Logging writes down what happened. Monitoring watches the numbers all the time and warns you when something looks wrong.

**Easy example:** Logging is the hospital file with notes on each visit. Monitoring is the machine by the bed that beeps.

**Real example:** Prometheus and Grafana are often used for watching numbers. Elasticsearch and Kibana are often used for searching logs.

```python
errors_per_minute = [1, 0, 2, 1, 45]

for minute, errors in enumerate(errors_per_minute):
    if errors > 10:
        print("ALERT at minute", minute, "-", errors, "errors")
```

```output
ALERT at minute 4 - 45 errors
```

**সহজ কথায়:** লগিং মানে যা ঘটছে সব লিখে রাখা। মনিটরিং মানে সারাক্ষণ নজর রাখা, আর গোলমাল দেখলেই সতর্ক করা।

**উদাহরণ:** হাসপাতালে রোগীর ফাইলে লেখা থাকে কবে কী ওষুধ দেওয়া হলো, এটা লগিং। আর বিছানার পাশের যন্ত্র হৃৎস্পন্দন দেখে, গোলমাল হলে শব্দ করে, এটা মনিটরিং।
