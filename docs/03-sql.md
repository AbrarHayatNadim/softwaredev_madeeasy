# SQL · এসকিউএল

SQL is the language for asking questions to a database. A database is a set of tables, like the ruled pages of a shopkeeper's notebook. All the examples below use one tea shop with two tables: `customers` (1 Karim, Dhaka; 2 Rina, Sylhet; 3 Salma, Dhaka; 4 Jamal, Khulna) and `orders` (Karim: Tea 10, Samosa 20; Rina: Tea 10; Salma: Biryani 150, Tea 10).

এসকিউএল হলো ডেটাবেসকে প্রশ্ন করার ভাষা। ডেটাবেস মানে অনেকগুলো ছক, দোকানির হিসাবের খাতার মতো। নিচের সব উদাহরণ একটা চায়ের দোকানের: একটা খাতায় ক্রেতাদের নাম, আরেকটায় কে কী কিনেছেন।

## 1. SELECT · সিলেক্ট (দেখাও)

**In simple words:** SELECT means "show me". You say which columns you want and from which table.

**Easy example:** "Show me the names in the customer notebook." You don't ask for the addresses.

**Real example:** Every time an app shows a list, such as contacts, products or messages, a SELECT often runs behind it.

```sql
SELECT name FROM customers;
```

```output
Karim
Rina
Salma
Jamal
```

**সহজ কথায়:** SELECT মানে "দেখাও"। কোন খাতা থেকে কোন ঘরটা দেখতে চান, সেটা বলে দেন।

**উদাহরণ:** দোকানের ছেলেকে বললেন, "ক্রেতাদের খাতা থেকে শুধু নামগুলো পড়ে শোনাও।" সে ঠিকানা বাদ দিয়ে শুধু নাম পড়ল।

## 2. WHERE · হোয়্যার (শর্ত)

**In simple words:** WHERE adds a condition. Only the rows that match are shown.

**Easy example:** "Show me customers, but only those from Dhaka."

**Real example:** A shopping app showing only items under 500 taka.

```sql
SELECT name FROM customers WHERE city = 'Dhaka';
```

```output
Karim
Salma
```

**সহজ কথায়:** WHERE মানে শর্ত দেওয়া। যেগুলো শর্তে মেলে, শুধু সেগুলোই দেখাবে।

**উদাহরণ:** "সব ক্রেতা না, শুধু যাঁরা ঢাকার, তাঁদের নাম বলো।" উত্তর এল করিম আর সালমা।

## 3. ORDER BY · অর্ডার বাই (সাজাও)

**In simple words:** ORDER BY sorts the answer. `ASC` is small to big, `DESC` is big to small.

**Easy example:** Arranging children by height for a school photo.

**Real example:** "Sort by price: high to low" in an online shop.

```sql
SELECT item, price FROM orders ORDER BY price DESC LIMIT 2;
```

```output
Biryani | 150
Samosa | 20
```

**সহজ কথায়:** ORDER BY উত্তরটা সাজিয়ে দেয়। ASC মানে ছোট থেকে বড়, DESC মানে বড় থেকে ছোট।

**উদাহরণ:** স্কুলে ছবি তোলার সময় বাচ্চাদের উচ্চতা অনুযায়ী দাঁড় করানো হয়। এখানে সবচেয়ে দামি খাবার আগে: বিরিয়ানি ১৫০, তারপর সমুচা ২০।

## 4. GROUP BY · গ্রুপ বাই (ভাগ করো)

**In simple words:** GROUP BY puts similar rows into piles, then lets you count or add up each pile.

**Easy example:** Sorting coins into piles of 1, 2 and 5 taka, then counting each pile.

**Real example:** A monthly report of sales for each branch.

```sql
SELECT item, COUNT(*) FROM orders GROUP BY item ORDER BY item;
```

```output
Biryani | 1
Samosa | 1
Tea | 3
```

**সহজ কথায়:** একই রকম জিনিস এক এক ভাগে রাখা, তারপর প্রতিটা ভাগের হিসাব করা।

**উদাহরণ:** মাটির ব্যাংক ভেঙে পয়সা আলাদা করলেন: এক টাকার স্তূপ, দুই টাকার স্তূপ, পাঁচ টাকার স্তূপ। তারপর একেকটা গুনলেন। দোকানেও তাই: চা বিক্রি ৩ বার, সমুচা ১ বার।

## 5. HAVING · হ্যাভিং (ভাগের ওপর শর্ত)

**In simple words:** WHERE filters single rows before grouping. HAVING filters the piles after grouping.

**Easy example:** After making the coin piles, you say, "Show only piles with more than one coin."

**Real example:** Finding customers who ordered more than 10 times, to send them a thank-you gift.

```sql
SELECT item, COUNT(*) FROM orders GROUP BY item HAVING COUNT(*) > 1;
```

```output
Tea | 3
```

**সহজ কথায়:** WHERE শর্ত দেয় ভাগ করার আগে, একেকটা সারির ওপর। HAVING শর্ত দেয় ভাগ করার পরে, পুরো ভাগটার ওপর।

**উদাহরণ:** পয়সার স্তূপ বানানোর পর বললেন, "যে স্তূপে একটার বেশি পয়সা, শুধু সেগুলো দেখাও।" দোকানের হিসাবে শুধু চা একবারের বেশি বিক্রি হয়েছে।

## 6. DISTINCT · ডিস্টিংক্ট (একবার করে)

**In simple words:** DISTINCT removes repeats and shows each value once.

**Easy example:** Ten guests came from three villages. "Which villages?" has only three answers.

**Real example:** Filling a drop-down list of cities, with each city shown once.

```sql
SELECT DISTINCT city FROM customers ORDER BY city;
```

```output
Dhaka
Khulna
Sylhet
```

**সহজ কথায়:** একই জিনিস বারবার থাকলেও একবারই দেখাবে।

**উদাহরণ:** দাওয়াতে দশজন এসেছেন তিন গ্রাম থেকে। "কোন কোন গ্রাম থেকে এসেছেন?" জিজ্ঞেস করলে তিনটা নামই বলেন, দশবার বলেন না।

## 7. LIMIT / OFFSET · লিমিট / অফসেট

**In simple words:** LIMIT says how many rows to show. OFFSET says how many to skip first.

**Easy example:** "Skip the first two mangoes and give me the next two."

**Real example:** Page 2 of search results skips the first page's results and shows the next ones.

```sql
SELECT name FROM customers ORDER BY id LIMIT 2 OFFSET 2;
```

```output
Salma
Jamal
```

**সহজ কথায়:** LIMIT মানে কয়টা দেখাবে। OFFSET মানে শুরুর কয়টা বাদ দিয়ে দেখাবে।

**উদাহরণ:** বই পড়ছেন, প্রতি পাতায় দুজনের নাম। দ্বিতীয় পাতা দেখতে চাইলে প্রথম দুজন বাদ, পরের দুজন: সালমা আর জামাল।

## 8. INNER JOIN · ইনার জয়েন

**In simple words:** INNER JOIN puts two tables together and keeps only the rows that match in **both**.

**Easy example:** One list has guests, another has gifts. You read out only the guests who brought a gift.

**Real example:** An order page showing the customer's name (one table) next to what they bought (another table).

```sql
SELECT customers.name, orders.item
FROM customers
INNER JOIN orders ON orders.customer_id = customers.id
ORDER BY orders.id;
```

```output
Karim | Tea
Karim | Samosa
Rina | Tea
Salma | Biryani
Salma | Tea
```

**সহজ কথায়:** দুটো খাতা মিলিয়ে দেখা, আর যাদের নাম দুই খাতাতেই আছে শুধু তাদের রাখা।

**উদাহরণ:** এক খাতায় ক্রেতার নাম, আরেক খাতায় কেনাকাটা। মিলিয়ে দেখলেন কে কী কিনেছেন। জামাল কিছু কেনেননি, তাই তাঁর নাম এলই না।

## 9. LEFT JOIN · লেফট জয়েন

**In simple words:** LEFT JOIN keeps **everyone** from the first table, even if nothing matches in the second. The missing part stays empty (NULL).

**Easy example:** Read out all guests. If someone brought no gift, say "nothing" next to the name.

**Real example:** Finding customers who have never ordered, so you can send them an offer.

```sql
SELECT customers.name, orders.item
FROM customers
LEFT JOIN orders ON orders.customer_id = customers.id
WHERE orders.id IS NULL;
```

```output
Jamal | NULL
```

**সহজ কথায়:** প্রথম খাতার সবাই থাকবে, দ্বিতীয় খাতায় মিল না পেলেও। যেখানে মিল নেই সেখানে ঘর ফাঁকা (NULL)।

**উদাহরণ:** সব ক্রেতার নাম ডাকলেন। জামালের পাশে কেনাকাটার ঘরটা ফাঁকা। বোঝা গেল জামাল এখনো কিছু কেনেননি, তাঁকে একটা ছাড়ের খবর দেওয়া যায়।

## 10. COUNT · SUM · AVG · কাউন্ট, সাম, অ্যাভারেজ

**In simple words:** COUNT tells how many, SUM adds everything, AVG gives the average.

**Easy example:** At the end of the day: how many sales, how much money in total, and how much per sale.

**Real example:** The figures at the top of any sales dashboard.

```sql
SELECT COUNT(*), SUM(price), AVG(price) FROM orders;
```

```output
5 | 200 | 40.0
```

**সহজ কথায়:** COUNT মানে কয়টা, SUM মানে মোট কত, AVG মানে গড়ে কত।

**উদাহরণ:** রাতে দোকান বন্ধের আগে হিসাব: আজ ৫টা বিক্রি, মোট ২০০ টাকা, গড়ে প্রতি বিক্রিতে ৪০ টাকা।

## 11. CASE WHEN · কেস হোয়েন (যদি-তবে)

**In simple words:** CASE WHEN is "if this, then say that" inside a query.

**Easy example:** If the mango is soft, put it in "eat today". Otherwise put it in "eat later".

**Real example:** Showing "Pass" or "Fail" beside each exam mark.

```sql
SELECT item, CASE WHEN price >= 100 THEN 'costly' ELSE 'cheap' END
FROM orders WHERE customer_id = 3 ORDER BY id;
```

```output
Biryani | costly
Tea | cheap
```

**সহজ কথায়:** "যদি এটা হয় তবে ওটা বলো", প্রশ্নের ভেতরেই এই নিয়ম বসানো।

**উদাহরণ:** দাম ১০০ টাকা বা বেশি হলে লেখো "দামি", না হলে লেখো "সস্তা"। বিরিয়ানি দামি, চা সস্তা।

## 12. WITH (CTE) · উইথ (সিটিই)

**In simple words:** WITH lets you do a small step first, give the result a name, and use that name in the main question. CTE means Common Table Expression.

**Easy example:** First make the spice paste and put it in a bowl. Then use the bowl while cooking.

**Real example:** Long reports are written in named steps so that other people can read them.

```sql
WITH spending AS (
  SELECT customer_id, SUM(price) AS total
  FROM orders
  GROUP BY customer_id
)
SELECT customers.name, spending.total
FROM spending
JOIN customers ON customers.id = spending.customer_id
WHERE spending.total > 50;
```

```output
Salma | 160
```

**সহজ কথায়:** আগে ছোট একটা কাজ সেরে ফলটার একটা নাম দেওয়া, তারপর সেই নাম ব্যবহার করে আসল প্রশ্নটা করা।

**উদাহরণ:** আগে মসলা বেটে বাটিতে রাখলেন, পরে রান্নায় দিলেন। এখানেও আগে হিসাব হলো কে মোট কত খরচ করেছেন, তারপর জিজ্ঞেস করা হলো কার খরচ ৫০ টাকার বেশি। উত্তর: সালমা, ১৬০ টাকা।

## 13. ROW_NUMBER() OVER · রো নাম্বার ওভার

**In simple words:** It gives each row a number: 1, 2, 3. With PARTITION BY, the counting starts again for each group.

**Easy example:** Giving 1st, 2nd and 3rd place separately in each class of a school.

**Real example:** Showing only the latest order of every customer: number them by date and keep number 1.

```sql
SELECT customer_id, item,
       ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY price DESC) AS place
FROM orders
ORDER BY customer_id, place;
```

```output
1 | Samosa | 1
1 | Tea | 2
2 | Tea | 1
3 | Biryani | 1
3 | Tea | 2
```

**সহজ কথায়:** প্রতিটা সারিকে ১, ২, ৩ করে নম্বর দেয়। PARTITION BY দিলে প্রতিটা দলে আবার ১ থেকে গোনা শুরু হয়।

**উদাহরণ:** স্কুলে প্রতিটা ক্লাসে আলাদা করে প্রথম, দ্বিতীয়, তৃতীয় হয়। ক্লাস ফাইভেও একজন প্রথম, ক্লাস সিক্সেও একজন প্রথম। এখানে প্রতিটা ক্রেতার সবচেয়ে দামি জিনিসটা ১ নম্বর।

## 14. INSERT INTO · ইনসার্ট ইনটু (যোগ করো)

**In simple words:** INSERT adds a new row to a table.

**Easy example:** Writing a new customer's name on the next empty line of the notebook.

**Real example:** When you press "Sign up", the app inserts a row with your details.

```sql
INSERT INTO customers (id, name, city) VALUES (5, 'Mina', 'Bogura');
SELECT name, city FROM customers WHERE id = 5;
```

```output
Mina | Bogura
```

**সহজ কথায়:** INSERT মানে খাতায় নতুন একটা লাইন যোগ করা।

**উদাহরণ:** দোকানে নতুন ক্রেতা মিনা এলেন, বাড়ি বগুড়া। খাতার পরের ফাঁকা লাইনে তাঁর নাম লিখে রাখলেন।

## 15. UPDATE · আপডেট (বদলাও)

**In simple words:** UPDATE changes data that is already there. Always add WHERE. Without it, **every** row changes.

**Easy example:** Rina moved house, so you cross out her old address and write the new one, only beside Rina's name.

**Real example:** Changing your phone number in an app's settings.

```sql
UPDATE customers SET city = 'Dhaka' WHERE name = 'Rina';
SELECT name, city FROM customers ORDER BY id;
```

```output
Karim | Dhaka
Rina | Dhaka
Salma | Dhaka
Jamal | Khulna
```

**সহজ কথায়:** UPDATE মানে আগের লেখা বদলানো। সঙ্গে WHERE দিতেই হবে, নইলে সবার তথ্য একসঙ্গে বদলে যাবে।

**উদাহরণ:** রিনা সিলেট থেকে ঢাকায় এলেন। খাতায় শুধু রিনার ঠিকানা কেটে নতুনটা লিখলেন। "রিনার" কথাটা না বললে ছেলেটা সবার ঠিকানাই ঢাকা করে দিত!

## 16. DELETE · ডিলিট (মুছে ফেলো)

**In simple words:** DELETE removes rows, but the table itself stays. Again, never forget WHERE.

**Easy example:** Crossing one name off a guest list. The list is still there.

**Real example:** Removing an item from your shopping cart.

```sql
DELETE FROM customers WHERE name = 'Jamal';
SELECT COUNT(*) FROM customers;
```

```output
3
```

**সহজ কথায়:** DELETE খাতা থেকে লাইন মুছে দেয়, কিন্তু খাতাটা থেকে যায়। WHERE ভুলে গেলে সব লাইনই মুছে যাবে।

**উদাহরণ:** দাওয়াতের তালিকা থেকে জামালের নাম কেটে দিলেন, কারণ তিনি আসবেন না। বাকি তিনজনের নাম আগের মতোই রইল।

## 17. CREATE TABLE · ক্রিয়েট টেবিল (ছক বানাও)

**In simple words:** CREATE TABLE makes a new empty table. You name each column and say what kind of data goes in it.

**Easy example:** Ruling a fresh page into columns: name, amount, date.

**Real example:** It is the first thing developers do when they build a new feature that needs to store something.

```sql
CREATE TABLE suppliers (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  phone TEXT
);
INSERT INTO suppliers (name, phone) VALUES ('Tea Garden', '01700');
SELECT * FROM suppliers;
```

```output
1 | Tea Garden | 01700
```

**সহজ কথায়:** CREATE TABLE মানে নতুন একটা ফাঁকা ছক বানানো। কোন ঘরে কী লেখা হবে, সেটাও আগে ঠিক করে দেওয়া।

**উদাহরণ:** নতুন খাতায় স্কেল দিয়ে দাগ টেনে ঘর করলেন: নম্বর, নাম, ফোন। এবার যাঁদের কাছ থেকে চা-পাতা কেনেন, তাঁদের নাম লেখা যাবে।

## 18. ALTER TABLE · অল্টার টেবিল (ছক বদলাও)

**In simple words:** ALTER TABLE changes the shape of a table that already exists, for example by adding a column.

**Easy example:** Drawing one more column in the notebook for "phone number". Old lines have it empty for now.

**Real example:** An app adds "profile picture" years after launch.

```sql
ALTER TABLE customers ADD COLUMN phone TEXT;
SELECT name, phone FROM customers WHERE id = 1;
```

```output
Karim | NULL
```

**সহজ কথায়:** ALTER TABLE পুরোনো ছকের গঠন বদলায়, যেমন নতুন একটা ঘর যোগ করা।

**উদাহরণ:** খাতায় নাম আর শহর ছিল। এখন ফোন নম্বরও লাগবে, তাই পাশে আরেকটা দাগ টেনে নতুন ঘর বানালেন। আগের ক্রেতাদের ফোনের ঘর আপাতত ফাঁকা।

## 19. CREATE INDEX · ক্রিয়েট ইনডেক্স (সূচি বানাও)

**In simple words:** CREATE INDEX builds a quick look-up list for a column, so searching by it becomes fast.

**Easy example:** Sticking alphabet tabs on the side of a thick phone book.

**Real example:** Login pages search by email, so the email column nearly always has an index.

```sql
CREATE INDEX idx_customers_name ON customers (name);
SELECT city FROM customers WHERE name = 'Salma';
```

```output
Dhaka
```

**সহজ কথায়:** একটা ঘরের জন্য আলাদা সূচি বানিয়ে রাখা, যাতে ওই ঘর ধরে খুঁজলে তাড়াতাড়ি পাওয়া যায়।

**উদাহরণ:** মোটা ফোনবইয়ের পাশে ক, খ, গ লেখা ট্যাগ লাগালেন। "সালমা" খুঁজতে সোজা "স" লেখা জায়গায় খুললেন, পুরো বই উল্টাতে হলো না।

## 20. DROP TABLE · ড্রপ টেবিল (ছকই ফেলে দাও)

**In simple words:** DROP TABLE throws away the whole table, both the data and the structure. There is usually no undo, so take a backup first.

**Easy example:** DELETE crosses out lines in the notebook. DROP burns the notebook.

**Real example:** Developers drop old test tables. Dropping the wrong one in a live system is a famous kind of disaster.

```sql
DROP TABLE orders;
SELECT name FROM sqlite_master WHERE type = 'table';
```

```output
customers
```

**সহজ কথায়:** DROP TABLE পুরো ছকটাই ফেলে দেয়, লেখা আর খাতা দুটোই। সাধারণত আর ফেরত আসে না, তাই আগে কপি রাখুন।

**উদাহরণ:** DELETE মানে খাতার লাইন কেটে দেওয়া। DROP মানে খাতাটাই চুলায় দিয়ে দেওয়া!
