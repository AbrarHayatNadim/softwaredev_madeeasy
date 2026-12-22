# Computer Networks · কম্পিউটার নেটওয়ার্ক

A network is computers joined together so they can send messages. The easiest way to understand it is the post office: addresses, envelopes, sorting centres and postmen.

নেটওয়ার্ক মানে অনেক কম্পিউটার জোড়া লাগানো, যাতে একে অন্যকে খবর পাঠাতে পারে। সবচেয়ে সহজে বোঝা যায় ডাকঘরের সঙ্গে মিলিয়ে: ঠিকানা, খাম, ডাকঘর আর ডাকপিয়ন।

## 1. OSI Model · ওএসআই মডেল

**In simple words:** The OSI model explains network communication as 7 layers. Each layer does one small job and passes the message to the next.

**Easy example:** Sending a gift abroad. One person writes the note, another wraps it, another writes the address, another drives the van. At the other end it all happens in reverse.

**Real example:** Engineers say "it's a layer 1 problem" when a cable is unplugged, and "layer 7" when the app itself is wrong.

```text
7 Application    what you see: web, email
6 Presentation   format, encryption
5 Session        keeping the conversation open
4 Transport      TCP, UDP: whole delivery
3 Network        IP: finding the route
2 Data Link      MAC: next device on the same network
1 Physical       cable, radio waves
```

**সহজ কথায়:** ওএসআই মডেল নেটওয়ার্কের কাজকে ৭টা স্তরে ভাগ করে বোঝায়। প্রতিটা স্তর ছোট একটা কাজ করে পরের স্তরকে দেয়।

**উদাহরণ:** বিদেশে ছেলের কাছে আচার পাঠাবেন। কেউ বয়ামে ভরল, কেউ মোড়াল, কেউ ঠিকানা লিখল, কেউ গাড়িতে তুলল। ওপারে উল্টো ক্রমে খুলে ছেলে আচার পেল।

## 2. TCP/IP Model · টিসিপি/আইপি মডেল

**In simple words:** This is the simpler model that the real internet is built on. It has 4 layers instead of 7.

**Easy example:** OSI is the full cookbook with 7 chapters. TCP/IP is the short recipe that people really cook from.

**Real example:** When you open a website: HTTP writes the message, TCP makes sure it arrives, IP finds the way, and Wi-Fi carries it.

```text
Application   HTTP, DNS, email     the letter
Transport     TCP, UDP             registered or ordinary post
Internet      IP                   the address and the route
Link          Wi-Fi, Ethernet      the van and the road
```

**সহজ কথায়:** আসল ইন্টারনেট এই সহজ মডেলেই চলে। এখানে ৭টার বদলে ৪টা স্তর।

**উদাহরণ:** চিঠি পাঠানোর চার ধাপ ভাবুন: চিঠি লেখা, রেজিস্ট্রি করা, ঠিকানা দেখে পথ ঠিক করা, আর গাড়িতে করে নেওয়া। ইন্টারনেটেও ঠিক এই চারটা কাজ।

## 3. IP Addressing · আইপি অ্যাড্রেস

**In simple words:** An IP address is the number that shows where a device is on a network, so data knows where to go.

**Easy example:** A house address. Without it the postman cannot find you.

**Real example:** IPv4 looks like `192.168.0.10`. Those are running short, so there is also the much longer IPv6.

```python
import ipaddress

for text in ["192.168.0.10", "8.8.8.8"]:
    ip = ipaddress.ip_address(text)
    print(text, "home/office only" if ip.is_private else "public internet")
```

```output
192.168.0.10 home/office only
8.8.8.8 public internet
```

**সহজ কথায়:** আইপি অ্যাড্রেস হলো নেটওয়ার্কে একটা যন্ত্রের ঠিকানা, সংখ্যায় লেখা। এটা দেখেই তথ্য ঠিক জায়গায় পৌঁছায়।

**উদাহরণ:** বাড়ির ঠিকানা: "১২ নম্বর বাড়ি, ৫ নম্বর রোড, ধানমন্ডি।" এটা না থাকলে ডাকপিয়ন চিঠি দিতে পারতেন না। আপনার ফোনেরও এমন একটা ঠিকানা আছে।

## 4. Subnetting & CIDR · সাবনেটিং ও সিআইডিআর

**In simple words:** Subnetting cuts a big network into small ones. The `/24` at the end (CIDR) says how much of the address is the "street" part. A bigger number means a smaller street.

**Easy example:** A big village split into neighbourhoods, so news for one does not disturb the others.

**Real example:** An office puts guests' Wi-Fi in one subnet and the accounts department in another.

```python
import ipaddress

street = ipaddress.ip_network("192.168.1.0/24")
print("addresses in /24:", street.num_addresses)
print("addresses in /26:", ipaddress.ip_network("192.168.1.0/26").num_addresses)
print(ipaddress.ip_address("192.168.1.77") in street)
```

```output
addresses in /24: 256
addresses in /26: 64
True
```

**সহজ কথায়:** সাবনেটিং মানে বড় নেটওয়ার্ককে ছোট ছোট পাড়ায় ভাগ করা। শেষের /24 বলে দেয় ঠিকানার কতটুকু "পাড়ার নাম"। সংখ্যা যত বড়, পাড়া তত ছোট।

**উদাহরণ:** বড় গ্রামকে ভাগ করলেন উত্তরপাড়া আর দক্ষিণপাড়ায়। উত্তরপাড়ার ঘোষণা দক্ষিণপাড়ায় গিয়ে কারও ঘুম ভাঙায় না। /24 পাড়ায় ২৫৬টা ঠিকানা, /26 পাড়ায় ৬৪টা।

## 5. MAC Address & ARP · ম্যাক অ্যাড্রেস ও এআরপি

**In simple words:** A MAC address is an identity number of a device's network card. ARP is asking on the local network, "Who has this IP? Tell me your MAC."

**Easy example:** IP is your seat number in class, which can change. MAC is your name. ARP is the teacher asking, "Who is sitting in seat 12?"

**Real example:** Many phones now show a random MAC address to each Wi-Fi network, to protect your privacy.

```text
Laptop shouts:    Who has 192.168.0.1? Tell 192.168.0.10
Router replies:   Me! My MAC is a4:2b:b0:11:22:33
Laptop:           Thanks, I will remember that.
```

**সহজ কথায়:** ম্যাক অ্যাড্রেস হলো যন্ত্রের নেটওয়ার্ক কার্ডের পরিচয় নম্বর। এআরপি হলো ঘরের নেটওয়ার্কে ডাক দেওয়া, "এই আইপি কার? তোমার ম্যাক নম্বর বলো।"

**উদাহরণ:** ক্লাসে সিট নম্বর হলো আইপি, কাল বদলাতে পারে। নাম হলো ম্যাক। স্যার জিজ্ঞেস করলেন, "১২ নম্বর সিটে কে?" একজন দাঁড়িয়ে বলল, "আমি রিনা।" এই প্রশ্ন-উত্তরটাই এআরপি।

## 6. DNS · ডিএনএস

**In simple words:** DNS turns a website name into its IP address. People remember names; computers need numbers.

**Easy example:** The contacts list in your phone. You tap "Rina" and the phone dials her number.

**Real example:** Each time you open a site, a DNS lookup may happen first. `8.8.8.8` is a free DNS server run by Google.

```python
dns = {"teashop.example": "203.0.113.7"}      # pretend phone book

def open_site(name):
    return "going to " + dns.get(name, "nowhere: name not found")

print(open_site("teashop.example"))
print(open_site("teashoop.example"))
```

```output
going to 203.0.113.7
going to nowhere: name not found
```

**সহজ কথায়:** ডিএনএস ওয়েবসাইটের নামকে আইপি নম্বরে বদলে দেয়। মানুষ মনে রাখে নাম, কম্পিউটারের লাগে নম্বর।

**উদাহরণ:** ফোনের কন্টাক্ট লিস্ট। আপনি চাপেন "রিনা", ফোন নিজেই তার নম্বরে কল দেয়। নম্বরটা আপনার মুখস্থ থাকার দরকার নেই।

## 7. DHCP · ডিএইচসিপি

**In simple words:** DHCP automatically gives an IP address to each device that joins the network, and lends it for a limited time.

**Easy example:** A hotel reception gives you a free room number when you arrive. After you leave, another guest gets it.

**Real example:** You join a café's Wi-Fi and it just works. DHCP gave your phone its address.

```text
Phone:   Hello, any address for me?          (Discover)
Router:  You can have 192.168.0.23           (Offer)
Phone:   Yes please, I take that one         (Request)
Router:  Done, it is yours for 24 hours      (Acknowledge)
```

**সহজ কথায়:** নেটওয়ার্কে নতুন কেউ এলে ডিএইচসিপি নিজে থেকেই তাকে একটা আইপি ঠিকানা দেয়, তবে কিছু সময়ের জন্য।

**উদাহরণ:** হোটেলে গেলে রিসেপশন বলে, "আপনার রুম ২০৩।" আপনি চলে গেলে ওই রুম অন্য অতিথি পান। বাসার ওয়াইফাইও মেহমানের ফোনকে এভাবেই ঠিকানা দেয়।

## 8. TCP vs UDP · টিসিপি বনাম ইউডিপি

**In simple words:** TCP checks that everything arrives, in order, and sends lost parts again. UDP just sends and doesn't check, so it has less delay.

**Easy example:** TCP is registered post with a signature. UDP is throwing newspapers onto balconies from a bicycle.

**Real example:** File downloads and email use TCP. Live calls and many online games use UDP, because a late word is worse than a lost one.

```text
             TCP                     UDP
Checks       yes, sends again        no
Order kept   yes                     no
Used for     files, email, payments  video calls, games, DNS lookups
```

**সহজ কথায়:** টিসিপি নিশ্চিত করে সব ঠিকমতো, ঠিক ক্রমে পৌঁছেছে, হারালে আবার পাঠায়। ইউডিপি শুধু পাঠিয়ে দেয়, খোঁজ নেয় না, তাই দেরি কম।

**উদাহরণ:** রেজিস্ট্রি চিঠিতে সই নিয়ে তবে দেয়, এটা টিসিপি। হকার সাইকেল থেকে বারান্দায় পত্রিকা ছুড়ে চলে যান, ঠিক পড়ল কি না দেখেন না, এটা ইউডিপি। ভিডিও কলে একটু কথা কাটলেও চলে, তাই সেখানে ইউডিপি।

## 9. 3-Way Handshake · থ্রি-ওয়ে হ্যান্ডশেক

**In simple words:** Before TCP sends data, both sides check that they can hear each other. It takes three short messages: SYN, SYN-ACK, ACK.

**Easy example:** On the phone: "Hello, can you hear me?" "Yes, can you hear me?" "Yes." Then the real talk begins.

**Real example:** This happens before a normal HTTPS page starts loading. It is one reason why far-away servers feel slow to start.

```text
You     -- SYN ------>  Server    Can you hear me?
You     <-- SYN-ACK --  Server    Yes. Can you hear me?
You     -- ACK ------>  Server    Yes. Let's start.
```

**সহজ কথায়:** টিসিপিতে তথ্য পাঠানোর আগে দুই পক্ষ তিনটা ছোট কথায় দেখে নেয়, একে অন্যকে শুনতে পাচ্ছে কি না।

**উদাহরণ:** ফোনে বলেন, "হ্যালো, শুনতে পাচ্ছ?" ওপাশ থেকে, "পাচ্ছি, তুমি পাচ্ছ?" আপনি, "হ্যাঁ, পাচ্ছি।" এই তিন কথার পর আসল গল্প শুরু।

## 10. Ports & Sockets · পোর্ট ও সকেট

**In simple words:** The IP address finds the computer. The port number finds the right program inside it. An IP and a port together make one end of a connection, and the program holds that end through a socket.

**Easy example:** The IP is the building's address. The port is the flat number.

**Real example:** HTTPS normally uses port 443, HTTP port 80 and SSH port 22.

```python
import socket

server = socket.create_server(("127.0.0.1", 0))      # 0 = any free port
client = socket.create_connection(server.getsockname())
connection, _ = server.accept()
client.sendall(b"one tea please")
print(connection.recv(100).decode())
for s in (client, connection, server):
    s.close()
```

```output
one tea please
```

**সহজ কথায়:** আইপি দিয়ে কম্পিউটারটা পাওয়া যায়, পোর্ট নম্বর দিয়ে পাওয়া যায় ভেতরের ঠিক প্রোগ্রামটা। আইপি আর পোর্ট মিলে সংযোগের এক মাথা, আর প্রোগ্রাম সেই মাথাটা ধরে রাখে সকেট দিয়ে।

**উদাহরণ:** আইপি হলো দালানের ঠিকানা, পোর্ট হলো ফ্ল্যাট নম্বর। শুধু দালানে পৌঁছালে হবে না, ৪৪৩ নম্বর ফ্ল্যাটে গেলে তবেই নিরাপদ ওয়েবসাইটের লোকটাকে পাবেন।

## 11. HTTP & HTTPS · এইচটিটিপি ও এইচটিটিপিএস

**In simple words:** HTTP is the language browsers and websites speak. HTTPS is the same, but locked, so people in between cannot read or change it.

**Easy example:** HTTP is a postcard that every postman can read. HTTPS is a sealed envelope.

**Real example:** Look for `https://` before entering a password. But remember: a cheating website can have HTTPS too, so check the name as well.

```text
HTTP    password=1234        anyone on the way can read it
HTTPS   x8#kQ2!vLp9          on the way it is only nonsense
```

**সহজ কথায়:** ব্রাউজার আর ওয়েবসাইট যে ভাষায় কথা বলে সেটা এইচটিটিপি। এইচটিটিপিএস একই ভাষা, তবে তালা দেওয়া, মাঝপথে কেউ পড়তে বা বদলাতে পারে না।

**উদাহরণ:** খোলা পোস্টকার্ড ডাকপিয়নও পড়তে পারেন, এটা এইচটিটিপি। মুখ আঁটা খাম এইচটিটিপিএস। তবে ঠগও খামে চিঠি পাঠাতে পারে, তাই প্রেরকের নামটাও দেখে নেবেন।

## 12. TLS / SSL · টিএলএস / এসএসএল

**In simple words:** TLS is the lock inside HTTPS. It checks that the website is really the owner of that name, and then agrees on a secret key. SSL is the old name; the old SSL versions are no longer safe.

**Easy example:** First you check the bank officer's ID card. Then the two of you agree on a secret code and speak only in it.

**Real example:** Let's Encrypt gives websites free TLS certificates.

```text
1. Browser:  Hello, show me your ID.
2. Website:  Here is my certificate, signed by a trusted authority.
3. Both:     Now we make a shared secret key.
4. Both:     Everything from here is locked.
```

**সহজ কথায়:** এইচটিটিপিএসের ভেতরের তালাটাই টিএলএস। আগে দেখে ওয়েবসাইটটা সত্যিই ওই নামের মালিক কি না, তারপর দুজনে একটা গোপন চাবি ঠিক করে। এসএসএল এর পুরোনো নাম, এখন আর নিরাপদ নয়।

**উদাহরণ:** ব্যাংকের লোক বাড়িতে এলেন। আগে তাঁর পরিচয়পত্র দেখলেন। তারপর দুজনে একটা সংকেত ঠিক করলেন, যা অন্য কেউ বুঝবে না। এবার নিশ্চিন্তে কথা।

## 13. NAT · ন্যাট

**In simple words:** All the devices at home share one public address. The router remembers who asked for what and gives each answer to the right device.

**Easy example:** An office has one phone number. The operator knows who inside made each call, and passes the reply to that person.

**Real example:** Your phone, TV and laptop all look like one address to the outside world.

```python
table = {}

def go_out(device, port):
    outside = 40000 + len(table)
    table[outside] = (device, port)
    return outside

phone = go_out("phone 192.168.0.23", 5000)
tv = go_out("tv 192.168.0.40", 5000)
print("reply on", tv, "goes to", table[tv][0])
```

```output
reply on 40001 goes to tv 192.168.0.40
```

**সহজ কথায়:** বাসার সব যন্ত্র বাইরের দুনিয়ায় একটাই ঠিকানা ব্যবহার করে। রাউটার মনে রাখে কে কী চেয়েছিল, আর উত্তর এলে ঠিক তাকেই দেয়।

**উদাহরণ:** পুরো বাড়ির একটাই ঠিকানা, ডাকপিয়ন চিঠি দেন দারোয়ানের হাতে। দারোয়ান জানেন কোনটা দোতলার, কোনটা তিনতলার। তিনিই ঘরে ঘরে পৌঁছে দেন। দারোয়ান এখানে রাউটার।

## 14. Routing · রাউটিং

**In simple words:** Routing is choosing the path for data from one network to another. Each router knows only the next good step, not the whole trip.

**Easy example:** Asking the way in a new town. Each person says, "Go to that corner and ask again."

**Real example:** If an undersea cable is cut, routers can send traffic another way. The internet gets slower but often keeps working.

```text
Your phone -> home router -> internet provider -> big exchange -> website
On Linux, see each step with:   traceroute example.com
```

**সহজ কথায়:** তথ্য কোন পথে যাবে তা ঠিক করাই রাউটিং। প্রতিটা রাউটার পুরো পথ জানে না, শুধু জানে এরপর কার কাছে পাঠাতে হবে।

**উদাহরণ:** অচেনা শহরে রাস্তা জিজ্ঞেস করলেন। একজন বললেন, "ওই মোড়ে গিয়ে আবার জিজ্ঞেস করুন।" এভাবে মোড়ে মোড়ে জিজ্ঞেস করেই পৌঁছে গেলেন।

## 15. Switches vs Routers · সুইচ বনাম রাউটার

**In simple words:** A switch joins devices **inside** one network. A router joins **different** networks, such as your home and the internet.

**Easy example:** The switch is the corridor joining rooms in your house. The router is the front gate to the road.

**Real example:** The "Wi-Fi router" at home is usually several things in one box: router, switch and Wi-Fi antenna.

```text
             Switch               Router
Joins        devices              networks
Looks at     MAC address          IP address
At home      TV <-> computer      home <-> internet
```

**সহজ কথায়:** সুইচ এক নেটওয়ার্কের ভেতরের যন্ত্রগুলো জোড়ে। রাউটার জোড়ে আলাদা আলাদা নেটওয়ার্ক, যেমন বাসা আর ইন্টারনেট।

**উদাহরণ:** সুইচ হলো বাড়ির ভেতরের বারান্দা, এক ঘর থেকে আরেক ঘরে যাওয়া যায়। রাউটার হলো সদর দরজা, ওটা দিয়ে বাইরের রাস্তায় যেতে হয়।

## 16. Firewalls · ফায়ারওয়াল

**In simple words:** A firewall checks traffic coming in and going out, and follows a list of rules: let this through, stop that.

**Easy example:** A building guard with a list. Residents may enter. Unknown people may not.

**Real example:** Windows, macOS and Linux all have a firewall built in or available. Companies put stronger ones at the edge of their network.

```python
allowed_ports = {443, 22}

for port in [443, 3389]:
    print(port, "allow" if port in allowed_ports else "block")
```

```output
443 allow
3389 block
```

**সহজ কথায়:** ফায়ারওয়াল ঢোকা আর বের হওয়া সব তথ্য দেখে, আর নিয়মের তালিকা মেনে কাউকে ছাড়ে, কাউকে আটকায়।

**উদাহরণ:** দালানের দারোয়ানের হাতে তালিকা। বাসিন্দারা ঢুকবেন, অচেনা লোক ঢুকবে না। তালিকায় নাম না থাকলে গেট খোলে না।

## 17. Proxies & VPN · প্রক্সি ও ভিপিএন

**In simple words:** A proxy goes and fetches things for you. A VPN builds a locked tunnel from your device to a VPN server, and your traffic goes through it.

**Easy example:** A proxy is asking a neighbour to buy something for you. A VPN is travelling through a private covered tunnel, so people on the road cannot see you.

**Real example:** People working from home use a company VPN to reach office systems. Note that the VPN company itself can see where your traffic goes, so choose one you trust.

```text
Proxy:  you ------> [ proxy ] ------> website
VPN:    you ==locked tunnel==> [ VPN server ] ------> website or office
```

**সহজ কথায়:** প্রক্সি আপনার হয়ে গিয়ে জিনিস এনে দেয়। ভিপিএন আপনার যন্ত্র থেকে ভিপিএন সার্ভার পর্যন্ত একটা তালা দেওয়া সুড়ঙ্গ বানায়, সব তথ্য তার ভেতর দিয়ে যায়।

**উদাহরণ:** পাশের বাসার ছেলেকে দিয়ে দোকান থেকে জিনিস আনালেন, এটা প্রক্সি। আর ঢাকা সুড়ঙ্গ দিয়ে নিজে হেঁটে গেলেন, রাস্তার কেউ দেখল না, এটা ভিপিএন। তবে সুড়ঙ্গের মালিক কিন্তু দেখেন, তাই বিশ্বস্ত ভিপিএন বাছুন।

## 18. Load Balancers · নেটওয়ার্কে লোড ব্যালেন্সার

**In simple words:** In networking, a layer 4 load balancer shares connections by looking only at address and port. A layer 7 one reads the request itself, so it can choose by page.

**Easy example:** L4 is a guard who only counts people and sends them to doors. L7 asks "What do you need?" and sends you to the right desk.

**Real example:** On Amazon's cloud, the Network Load Balancer works at layer 4 and the Application Load Balancer at layer 7.

```python
def layer7(path):
    return "video servers" if path.startswith("/video") else "normal servers"

print(layer7("/video/cat"))
print(layer7("/home"))
```

```output
video servers
normal servers
```

**সহজ কথায়:** লেয়ার ৪ ব্যালেন্সার শুধু ঠিকানা আর পোর্ট দেখে কাজ ভাগ করে। লেয়ার ৭ ব্যালেন্সার অনুরোধটা পড়ে দেখে, তারপর ঠিক জায়গায় পাঠায়।

**উদাহরণ:** এক দারোয়ান শুধু মাথা গুনে লোক ভাগ করেন, এটা লেয়ার ৪। আরেকজন জিজ্ঞেস করেন, "কী কাজে এসেছেন?" টাকা তুলতে হলে এক কাউন্টার, অ্যাকাউন্ট খুলতে হলে আরেক কাউন্টার, এটা লেয়ার ৭।

## 19. Latency · ল্যাটেন্সি

**In simple words:** Latency is the waiting time before an answer comes back. It is measured in milliseconds; smaller is better.

**Easy example:** You call "Mother!" from the next room and she answers at once. Call from across the river and the answer takes longer.

**Real example:** On an overseas video call, two people often start talking at the same moment. That is latency.

```python
distance_km = 13000              # roughly Dhaka to New York
speed_in_cable = 200000          # km per second, light in glass fibre
round_trip = 2 * distance_km / speed_in_cable * 1000
print(round(round_trip), "ms at the very least")
```

```output
130 ms at the very least
```

**সহজ কথায়:** কিছু চাওয়ার পর উত্তর আসতে যে সময় লাগে, সেটাই ল্যাটেন্সি। যত কম, তত ভালো।

**উদাহরণ:** পাশের ঘর থেকে "মা!" ডাকলে সঙ্গে সঙ্গে সাড়া পান। নদীর ওপার থেকে ডাকলে সাড়া আসতে দেরি। বিদেশে ভিডিও কলে দুজন একসঙ্গে কথা বলে ফেলেন এই দেরির কারণেই।

## 20. Bandwidth & Throughput · ব্যান্ডউইথ ও থ্রুপুট

**In simple words:** Bandwidth is the most data that **can** pass each second. Throughput is how much **really** passes. Throughput is usually lower.

**Easy example:** An 8-lane road (bandwidth) can still have a traffic jam. The number of cars really getting through is the throughput.

**Real example:** Your plan says 100 Mbps, but the speed test shows 70. Also, 8 bits make 1 byte, so 100 Mbps is at most 12.5 megabytes a second.

```python
file_megabytes = 700
for name, mbps in [("bandwidth", 100), ("throughput", 70)]:
    print(name, round(file_megabytes * 8 / mbps), "seconds")
```

```output
bandwidth 56 seconds
throughput 80 seconds
```

**সহজ কথায়:** ব্যান্ডউইথ মানে সেকেন্ডে সবচেয়ে বেশি কতটা তথ্য যেতে পারে। থ্রুপুট মানে আসলে কতটা যাচ্ছে। সাধারণত থ্রুপুট কম হয়।

**উদাহরণ:** রাস্তা আট লেনের, এটা ব্যান্ডউইথ। কিন্তু জ্যামের কারণে গাড়ি যাচ্ছে অল্প, এটা থ্রুপুট। প্যাকেজ ১০০ এমবিপিএস হলেও পরীক্ষা করলে ৭০ দেখায়, কারণটা এখানেই।
