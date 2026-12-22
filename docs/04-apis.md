# APIs · এপিআই

An API is how one program asks another program for something. This chapter follows one small tea shop app, from its first request to its full documentation.

এপিআই হলো এক প্রোগ্রামের আরেক প্রোগ্রামের কাছে কিছু চাওয়ার নিয়ম। এই অধ্যায়ে একটা চায়ের দোকানের অ্যাপ ধরে সব বোঝানো হয়েছে।

## 1. What is an API · এপিআই কী

**In simple words:** API means Application Programming Interface. It is a fixed way for one program to ask another for something, without knowing how the work is done inside.

**Easy example:** A waiter. You read the menu and order. He goes to the kitchen and returns with food. You never enter the kitchen.

**Real example:** A weather app on your phone does not own satellites. It asks a weather company's API and shows you the answer.

```text
your app  -- "weather in Dhaka?" -->  weather API
your app  <-- "31 degrees, rain" --   weather API
```

**সহজ কথায়:** এপিআই হলো এক প্রোগ্রামের আরেক প্রোগ্রামের কাছে কিছু চাওয়ার বাঁধা নিয়ম। ভেতরে কাজটা কীভাবে হয়, তা জানার দরকার পড়ে না।

**উদাহরণ:** হোটেলের ওয়েটার। মেনু দেখে তাঁকে বললেন, "এক প্লেট খিচুড়ি।" তিনি রান্নাঘর থেকে এনে দিলেন। আপনি রান্নাঘরে ঢোকেনইনি। এই ওয়েটারই এপিআই।

## 2. REST · রেস্ট

**In simple words:** REST is a popular style for making web APIs. Every thing has its own address, and you use a few standard actions on it: read, add, change, remove. The server does not remember your last request, so each request carries everything needed.

**Easy example:** A library where every book has a shelf number, and there are only a few actions: read, add, replace, remove.

**Real example:** GitHub offers a REST API, so other programs can read projects and create issues.

```http
GET    /teas        show all teas
GET    /teas/5      show tea number 5
POST   /teas        add a new tea
DELETE /teas/5      remove tea number 5
```

**সহজ কথায়:** রেস্ট হলো ওয়েব এপিআই বানানোর একটা জনপ্রিয় ধরন। প্রতিটা জিনিসের একটা ঠিকানা থাকে, আর কাজ মাত্র কয়েকটা: দেখা, যোগ করা, বদলানো, মোছা। সার্ভার আগের কথা মনে রাখে না, তাই প্রতিবার পুরো কথাটা বলতে হয়।

**উদাহরণ:** লাইব্রেরিতে প্রতিটা বইয়ের তাক নম্বর আছে। আপনি বলেন, "৫ নম্বর বইটা দেখান" বা "৫ নম্বর বইটা সরান।" নম্বর আর কাজ, এই দুটো বললেই হয়।

## 3. HTTP Methods · এইচটিটিপি মেথড

**In simple words:** The method is the verb of a request. GET reads, POST adds, PUT replaces, PATCH changes a part, DELETE removes.

**Easy example:** With a notebook you can read a page, write a new page, rewrite a page, fix one word, or tear it out.

**Real example:** Opening a post sends GET. Writing a comment usually sends POST.

```http
GET    /orders/7     read order 7
POST   /orders       create a new order
PUT    /orders/7     replace the whole order 7
PATCH  /orders/7     change only one part, such as the quantity
DELETE /orders/7     cancel order 7
```

**সহজ কথায়:** মেথড বলে দেয় কী কাজ করতে চান। GET মানে দেখা, POST মানে নতুন যোগ, PUT মানে পুরোটা বদল, PATCH মানে একটু অংশ বদল, DELETE মানে মোছা।

**উদাহরণ:** খাতার সঙ্গে মেলান। পাতা পড়া GET, নতুন পাতা লেখা POST, পুরো পাতা নতুন করে লেখা PUT, একটা বানান ঠিক করা PATCH, আর পাতা ছিঁড়ে ফেলা DELETE।

## 4. Status Codes · স্ট্যাটাস কোড

**In simple words:** A three-digit number that tells how the request went. 2xx is success, 3xx is "look elsewhere", 4xx is your mistake, 5xx is the server's problem.

**Easy example:** You ask a shopkeeper for sugar. "Here you go" is 200. "We don't have it" is 404. "The shop is on fire" is 500.

**Real example:** The "404 Not Found" page you see after opening an old link.

```text
200 OK             here it is
201 Created        your new thing is made
301 Moved          it lives at a new address now
400 Bad Request    I don't understand you
401 Unauthorized   first tell me who you are
403 Forbidden      I know you, but you are not allowed
404 Not Found      there is no such thing
500 Server Error   something broke on my side
```

**সহজ কথায়:** তিন অঙ্কের একটা নম্বর, যেটা বলে কাজটা হলো কি না। ২ দিয়ে শুরু মানে হয়েছে, ৩ মানে অন্য ঠিকানায় দেখো, ৪ মানে আপনার দিকে ভুল, ৫ মানে সার্ভারের দিকে সমস্যা।

**উদাহরণ:** দোকানে চিনি চাইলেন। "এই নিন" হলো ২০০। "চিনি নেই" হলো ৪০৪। "আপনাকে বাকি দেব না" হলো ৪০৩। আর "দোকানেই আগুন লেগেছে" হলো ৫০০।

## 5. Request & Response · রিকোয়েস্ট ও রেসপন্স

**In simple words:** The request is what you ask. The response is what you get back. Every web conversation is this pair.

**Easy example:** You send a letter with a question. A letter with the answer comes back.

**Real example:** Opening one web page can cause dozens of these pairs: the text, each picture and each style file.

```http
REQUEST                         RESPONSE
GET /teas/5 HTTP/1.1            HTTP/1.1 200 OK
Host: teashop.example           Content-Type: application/json

                                {"id": 5, "name": "Milk tea"}
```

**সহজ কথায়:** রিকোয়েস্ট মানে আপনি যা চাইলেন। রেসপন্স মানে যা ফেরত এল। ইন্টারনেটের কথাবার্তা এই চাওয়া আর পাওয়া দিয়েই চলে।

**উদাহরণ:** ভাইকে চিঠি লিখলেন, "ধান কেমন হলো?" কদিন পর উত্তর এল, "ভালো হয়েছে।" আপনার চিঠি রিকোয়েস্ট, ভাইয়ের চিঠি রেসপন্স।

## 6. Headers · হেডার

**In simple words:** Headers are small notes attached to a request or response. They describe it: which format, which language, who is asking.

**Easy example:** The outside of an envelope: sender, "urgent", "fragile". The letter itself is inside.

**Real example:** Your browser sends `Accept-Language`, so a website can answer in the language you prefer.

```http
Content-Type: application/json      the body is JSON
Authorization: Bearer <token>       this is who I am
Accept-Language: bn                 please answer in Bangla
```

**সহজ কথায়:** হেডার হলো রিকোয়েস্ট বা রেসপন্সের গায়ে লাগানো ছোট ছোট নোট: কোন ভাষা, কোন ধরন, কে পাঠাল।

**উদাহরণ:** চিঠির খামের ওপরের লেখা: প্রেরক, প্রাপক, "জরুরি"। আসল কথা খামের ভেতরে, আর খামের গায়ের লেখাগুলো হলো হেডার।

## 7. JSON · জেসন

**In simple words:** JSON is a simple way to write data as name-and-value pairs. People can read it and so can nearly every programming language.

**Easy example:** A filled form: Name: Karim, Age: 60, Likes: tea, paan.

**Real example:** Most web APIs send their answers as JSON.

```python
import json

text = '{"name": "Karim", "age": 60, "likes": ["tea", "paan"]}'
person = json.loads(text)
print(person["name"])
print(person["likes"][0])
```

```output
Karim
tea
```

**সহজ কথায়:** জেসন হলো তথ্য লেখার সহজ নিয়ম: বাঁয়ে ঘরের নাম, ডানে তার মান। মানুষও পড়তে পারে, কম্পিউটারও পারে।

**উদাহরণ:** পূরণ করা ফরম। নাম: করিম। বয়স: ৬০। পছন্দ: চা, পান। এটাই একটু ব্র্যাকেট আর কমা দিয়ে লিখলে জেসন।

## 8. Endpoints & Resources · এন্ডপয়েন্ট ও রিসোর্স

**In simple words:** A resource is a thing, such as a tea or an order. An endpoint is the address where you can reach it.

**Easy example:** The fish seller is the resource. "Stall 14, New Market" is the endpoint.

**Real example:** Good APIs use nouns in addresses, such as `/orders/7`, and leave the action to the method.

```http
https://teashop.example/customers/3/orders

teashop.example    the shop
/customers/3       customer number 3
/orders            all orders of that customer
```

**সহজ কথায়:** রিসোর্স মানে জিনিসটা, যেমন চা বা অর্ডার। এন্ডপয়েন্ট মানে জিনিসটা যে ঠিকানায় পাওয়া যায়।

**উদাহরণ:** মাছ হলো রিসোর্স। "নিউ মার্কেট, ১৪ নম্বর দোকান" হলো এন্ডপয়েন্ট। ঠিকানা ঠিক থাকলে জিনিস মিলবেই।

## 9. Query & Path Params · কোয়েরি ও পাথ প্যারামিটার

**In simple words:** A path parameter picks **which one**: `/teas/5`. A query parameter comes after `?` and says **how you want it**: sorted, filtered, limited.

**Easy example:** "Take me to house 5" is a path. "And show me only the rooms with a balcony" is a query.

**Real example:** Look at the address bar after a search. You will often see something like `?q=mango`.

```python
from urllib.parse import urlparse, parse_qs

url = urlparse("https://teashop.example/teas/5?size=large&sugar=no")
print("path :", url.path)
print("query:", parse_qs(url.query))
```

```output
path : /teas/5
query: {'size': ['large'], 'sugar': ['no']}
```

**সহজ কথায়:** পাথ প্যারামিটার বলে কোনটা চাই। কোয়েরি প্যারামিটার আসে `?` চিহ্নের পরে, আর বলে কেমন করে চাই।

**উদাহরণ:** "৫ নম্বর চা দিন" হলো পাথ। "বড় কাপে, চিনি ছাড়া" হলো কোয়েরি। কোন চা সেটা আগে, কেমন চা সেটা পরে।

## 10. API Keys · এপিআই কি

**In simple words:** A long secret code that tells an API which app is calling. Keep it private. Anyone who has it can pretend to be you.

**Easy example:** A library card number. The library knows whose account it is and how many books were taken.

**Real example:** Map and payment companies give each developer a key, then count usage and send the bill by key.

```python
import os
os.environ["TEA_API_KEY"] = "demo-123"       # normally set outside the code

key = os.environ["TEA_API_KEY"]              # read it, never write it in code
print("key loaded:", key[:4] + "****")
```

```output
key loaded: demo****
```

**সহজ কথায়:** এপিআই কি হলো লম্বা একটা গোপন কোড, যেটা দেখে বোঝা যায় কোন অ্যাপ চাইছে। এটা গোপন রাখতে হয়, অন্যের হাতে গেলে সে আপনার নামে কাজ চালাবে।

**উদাহরণ:** লাইব্রেরির কার্ড নম্বর। নম্বর দেখেই বোঝা যায় কে বই নিচ্ছেন, কয়টা নিয়েছেন। কার্ড অন্যকে দিলে সে বই নেবে, আর জরিমানা আসবে আপনার নামে।

## 11. OAuth 2.0 & JWT · ওঅথ ২.০ ও জেডব্লিউটি

**In simple words:** OAuth lets an app use a part of your account **without** getting your password. A JWT is a signed pass that is often used for this. Anyone can read a JWT, but nobody can change it without breaking the signature.

**Easy example:** A visitor pass at an office. The guard checks your ID once and gives you a stamped pass for the 3rd floor, valid today only.

**Real example:** "Continue with Google" on a website uses OAuth together with a layer called OpenID Connect.

```python
import base64, hashlib, hmac

secret = b"shop-secret"
note = base64.urlsafe_b64encode(b'{"user": "Rina"}')

def stamp(message):
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

seal = stamp(note)
fake = base64.urlsafe_b64encode(b'{"user": "Boss"}')
print("real pass:", hmac.compare_digest(seal, stamp(note)))
print("fake pass:", hmac.compare_digest(seal, stamp(fake)))
```

```output
real pass: True
fake pass: False
```

**সহজ কথায়:** ওঅথ দিয়ে কোনো অ্যাপ আপনার অ্যাকাউন্টের একটা অংশ ব্যবহার করতে পারে, কিন্তু পাসওয়ার্ড জানতে পারে না। জেডব্লিউটি হলো সিল মারা পাস। লেখা সবাই পড়তে পারে, কিন্তু বদলাতে গেলে সিল মেলে না।

**উদাহরণ:** অফিসের গেটে পরিচয়পত্র দেখালেন। দারোয়ান সিল মেরে পাস দিলেন: "শুধু তিন তলা, শুধু আজ।" ভেতরে সবাই পাস দেখেই ঢুকতে দেন, বারবার পরিচয়পত্র দেখাতে হয় না।

## 12. Rate Limiting · এপিআই রেট লিমিটিং

**In simple words:** The API tells each user how many calls are allowed per minute or day. Go over it and you get status `429 Too Many Requests`.

**Easy example:** A doctor sees 30 patients a day. Number 31 is asked to come tomorrow.

**Real example:** Many APIs also tell you how long to wait, in a header called `Retry-After`.

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 60

{"error": "Too many requests. Try again after 60 seconds."}
```

**সহজ কথায়:** এপিআই বলে দেয় প্রতি মিনিটে বা দিনে কতবার ডাকা যাবে। বেশি হলে ৪২৯ নম্বর আসে, মানে "একটু থামুন"।

**উদাহরণ:** ডাক্তার দিনে ৩০ জন রোগী দেখেন। ৩১ নম্বর রোগীকে বলা হয়, "কাল আসুন।" এতে সবাই ভালো সেবা পান, ডাক্তারও হাঁপিয়ে ওঠেন না।

## 13. Pagination · পেজিনেশন

**In simple words:** Don't send a million rows at once. Send them page by page.

**Easy example:** Serving rice at a feast: one spoon at a time, not the whole pot on one plate.

**Real example:** Scrolling a news feed. More posts load only when you get near the bottom.

```python
teas = ["black", "milk", "green", "lemon", "masala"]

def page(number, size=2):
    start = (number - 1) * size
    return teas[start:start + size]

print(page(1))
print(page(2))
print(page(3))
```

```output
['black', 'milk']
['green', 'lemon']
['masala']
```

**সহজ কথায়:** সব তথ্য একসঙ্গে না পাঠিয়ে পাতায় পাতায় ভাগ করে পাঠানো।

**উদাহরণ:** দাওয়াতে পুরো হাঁড়ির ভাত এক পাতে ঢেলে দেয় না। এক চামচ দেয়, শেষ হলে আবার দেয়। ফেসবুকেও তাই, নিচে নামলে আরও পোস্ট আসে।

## 14. Versioning · ভার্সনিং

**In simple words:** When you change an API in a way that breaks old apps, give the new one a new version and keep the old one alive for a while.

**Easy example:** A new edition of a school book comes out. Students with last year's book can still finish the year.

**Real example:** Many APIs put the version in the address, such as `/v1/` and `/v2/`.

```http
GET /v1/teas/5   ->  {"name": "Milk tea"}
GET /v2/teas/5   ->  {"name": {"en": "Milk tea", "bn": "দুধ চা"}}
```

**সহজ কথায়:** এপিআইতে বড় বদল এলে নতুনটার নতুন নম্বর দিন, আর পুরোনোটা কিছুদিন চালু রাখুন, যাতে পুরোনো অ্যাপ হঠাৎ অচল না হয়।

**উদাহরণ:** স্কুলে নতুন সংস্করণের বই এল। যাদের কাছে গত বছরের বই, তারা সেটা দিয়েই বছর শেষ করতে পারে। নতুনরা পড়ে নতুন বই।

## 15. Idempotency · এপিআই আইডেমপোটেন্সি

**In simple words:** If the same request arrives twice, the result should be the same as once. GET, PUT and DELETE are meant to work like this. POST is not, so for payments we add a special key.

**Easy example:** Saying "set the fan to speed 3" twice is harmless. Saying "make it one faster" twice is not.

**Real example:** Stripe, a payment company, accepts an `Idempotency-Key` header so a repeated request does not charge twice.

```http
POST /payments
Idempotency-Key: order-77-payment

First time   ->  201 Created, 200 taka taken
Second time  ->  same answer again, no new money taken
```

**সহজ কথায়:** একই অনুরোধ দুবার এলেও ফল যেন একবারের মতোই থাকে। GET, PUT, DELETE এভাবেই চলার কথা। POST-এ এটা নিজে থেকে হয় না, তাই টাকা-পয়সার কাজে আলাদা একটা চাবি (কি) দেওয়া হয়।

**উদাহরণ:** "ফ্যান তিন নম্বরে দাও" দুবার বললেও ফ্যান তিনেই থাকে। কিন্তু "এক ঘর বাড়াও" দুবার বললে দুই ঘর বেড়ে যায়। প্রথমটা নিরাপদ, দ্বিতীয়টা নয়।

## 16. CORS · কর্স

**In simple words:** CORS is a browser rule. A page from one site cannot read answers from another site unless that other site says "this one is allowed". It protects the user, and only browsers enforce it.

**Easy example:** Your neighbour's child wants sweets from your fridge. The guard at your door asks you first, "Is he on the list?"

**Real example:** Developers often meet this when the website is on `shop.example` and its API is on `api.example`.

```http
Browser asks:   Origin: https://shop.example
API answers:    Access-Control-Allow-Origin: https://shop.example
Browser:        allowed, the page may read the answer
```

**সহজ কথায়:** কর্স হলো ব্রাউজারের একটা নিয়ম। এক সাইটের পাতা অন্য সাইটের উত্তর পড়তে পারবে না, যদি না অন্য সাইটটা বলে, "একে দেওয়া যাবে।"

**উদাহরণ:** পাশের বাড়ির ছেলে আপনার ফ্রিজের মিষ্টি চায়। দারোয়ান আগে আপনার কাছে জানতে চান, "ওর নাম কি তালিকায় আছে?" আপনি হ্যাঁ বললে তবেই সে পায়।

## 17. GraphQL · গ্রাফকিউএল

**In simple words:** With GraphQL the app writes exactly which pieces of data it wants, and gets just those in one answer.

**Easy example:** REST is a fixed lunch plate. GraphQL is a buffet: only rice and fish, please, no vegetables.

**Real example:** GraphQL was created at Facebook. GitHub offers a GraphQL API too.

```graphql
query {
  customer(id: 3) {
    name
    orders { item }
  }
}
# answer: only the name and the items, nothing extra
```

**সহজ কথায়:** গ্রাফকিউএলে অ্যাপ নিজেই লিখে দেয় ঠিক কোন কোন তথ্য চাই, আর শুধু সেগুলোই আসে।

**উদাহরণ:** রেস্ট হলো হোটেলের বাঁধা থালি, যা আছে সব আসবে। গ্রাফকিউএল হলো বুফে: "আমাকে শুধু ভাত আর মাছ দিন, সবজি লাগবে না।"

## 18. gRPC · জিআরপিসি

**In simple words:** gRPC lets one program call a function in another program over the network, as if it were nearby. It sends compact binary data, not text, so it is fast.

**Easy example:** Two old friends who talk in short code words. Outsiders don't understand, but they are very quick.

**Real example:** gRPC came from Google and is mostly used between servers inside a company, less often directly from web browsers.

```protobuf
service TeaShop {
  rpc GetTea (TeaRequest) returns (Tea);
}
message TeaRequest { int32 id = 1; }
message Tea        { string name = 1; int32 price = 2; }
```

**সহজ কথায়:** জিআরপিসি দিয়ে এক প্রোগ্রাম দূরের আরেক প্রোগ্রামের কাজ এমনভাবে ডাকে, যেন পাশেই আছে। লেখার বদলে ছোট সাংকেতিক তথ্য যায়, তাই খুব দ্রুত।

**উদাহরণ:** দুই পুরোনো রাঁধুনি রান্নাঘরে ইশারায় কথা বলেন। একজন এক আঙুল তোলেন, অন্যজন বোঝেন "এক চামচ লবণ"। বাইরের কেউ বোঝে না, কিন্তু কাজ চলে খুব দ্রুত।

## 19. Webhooks · ওয়েবহুক

**In simple words:** Don't keep asking "is it ready?" Leave your address, and the other side will call you when something happens.

**Easy example:** You leave your phone number at the tailor's. He calls when the dress is ready.

**Real example:** A payment company calls the shop's website the moment a payment succeeds.

```http
POST https://teashop.example/payment-done

{"event": "payment.success", "order": 77, "amount": 200}
```

**সহজ কথায়:** বারবার "হয়েছে?" জিজ্ঞেস না করে নিজের ঠিকানা দিয়ে আসা। কিছু ঘটলে ওরাই জানাবে।

**উদাহরণ:** দর্জির দোকানে ফোন নম্বর দিয়ে এলেন। জামা হয়ে গেলে দর্জি নিজেই ফোন করলেন। রোজ দোকানে গিয়ে খোঁজ নিতে হলো না।

## 20. OpenAPI Docs · ওপেনএপিআই ডকস

**In simple words:** OpenAPI is a standard way to describe an API: which addresses exist, what to send and what comes back. Tools turn it into a readable page and even test buttons.

**Easy example:** A restaurant menu with every dish, its price and what is in it. You don't have to ask the cook.

**Real example:** Swagger UI reads an OpenAPI file and shows a page where you can try each request.

```yaml
openapi: 3.0.3
info: { title: Tea Shop, version: "1.0" }
paths:
  /teas/{id}:
    get:
      summary: Show one tea
      parameters:
        - { name: id, in: path, required: true, schema: { type: integer } }
      responses:
        "200": { description: The tea }
        "404": { description: No such tea }
```

**সহজ কথায়:** ওপেনএপিআই হলো এপিআইয়ের বিবরণ লেখার বাঁধা নিয়ম: কোন ঠিকানা আছে, কী পাঠাতে হবে, কী ফেরত আসবে।

**উদাহরণ:** হোটেলের মেনু কার্ড। কী কী খাবার আছে, দাম কত, ভেতরে কী আছে, সব লেখা। বাবুর্চিকে ডেকে জিজ্ঞেস করতে হয় না।
