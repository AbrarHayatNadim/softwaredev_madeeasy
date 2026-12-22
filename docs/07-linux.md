# Linux · লিনাক্স

Linux is an operating system, like Windows. It runs most web servers, and Android phones are built on it. You control it by typing short commands. Think of it as a house where you give instructions by note.

লিনাক্স হলো উইন্ডোজের মতোই একটা অপারেটিং সিস্টেম। বেশিরভাগ ওয়েব সার্ভার এতে চলে, অ্যান্ড্রয়েড ফোনও এর ওপর বানানো। এখানে ছোট ছোট কমান্ড লিখে কাজ করাতে হয়, যেন বাড়ির কাজের জন্য চিরকুট লিখে দিচ্ছেন।

## 1. File System Hierarchy · ফাইল সিস্টেমের গঠন

**In simple words:** In Linux everything starts from one place called root, written `/`. All folders branch out from it.

**Easy example:** One house with one main door. Inside, each room has its own purpose: kitchen, bedroom, store.

**Real example:** When a website breaks, engineers often look in `/var/log` first, because the logs are kept there.

```text
/        the main door, everything is inside
/home    people's own rooms (your files)
/etc     settings
/var     things that keep changing, such as logs
/tmp     temporary things
/bin     basic commands
/root    the admin's own room
```

**সহজ কথায়:** লিনাক্সে সবকিছু শুরু হয় এক জায়গা থেকে, যার নাম রুট, লেখা হয় `/`। বাকি সব ফোল্ডার তার ভেতরে।

**উদাহরণ:** একটাই বাড়ি, একটাই সদর দরজা। ভেতরে শোবার ঘর (/home), নিয়মকানুনের আলমারি (/etc), হিসাবের খাতা (/var/log), আর হাবিজাবি রাখার কোণা (/tmp)।

## 2. ls · cd · pwd · এলএস, সিডি, পিডব্লিউডি

**In simple words:** `pwd` tells where you are. `ls` shows what is here. `cd` takes you to another folder.

**Easy example:** "Which room am I in?" "What is in this room?" "Go to the kitchen."

**Real example:** These are the first commands anyone types after logging in to a server.

```bash
mkdir -p house/kitchen && touch house/kitchen/salt house/kitchen/rice
cd house/kitchen
basename "$(pwd)"
ls
```

```output
kitchen
rice
salt
```

**সহজ কথায়:** `pwd` বলে আপনি এখন কোথায়। `ls` দেখায় এখানে কী কী আছে। `cd` দিয়ে অন্য ফোল্ডারে যান।

**উদাহরণ:** "আমি কোন ঘরে?" হলো pwd। "এই ঘরে কী কী আছে?" হলো ls। "রান্নাঘরে চলো" হলো cd। রান্নাঘরে গিয়ে দেখলেন চাল আর লবণ আছে।

## 3. cp · mv · rm · সিপি, এমভি, আরএম

**In simple words:** `cp` makes a copy. `mv` moves or renames. `rm` deletes for good, with no recycle bin, so read twice before pressing Enter.

**Easy example:** Photocopy a paper, put it in another drawer, or burn it.

**Real example:** Before changing a settings file, careful people first run `cp settings.conf settings.conf.bak`.

```bash
echo "fish curry" > recipe.txt
cp recipe.txt copy.txt
mv copy.txt backup.txt
rm recipe.txt
ls
```

```output
backup.txt
```

**সহজ কথায়:** `cp` কপি বানায়। `mv` সরায় বা নাম বদলায়। `rm` চিরতরে মুছে দেয়, ফেরত আনার ঝুড়ি নেই, তাই চাপার আগে দুবার দেখুন।

**উদাহরণ:** রেসিপির কাগজ ফটোকপি করলেন (cp), কপিটা অন্য ড্রয়ারে রাখলেন (mv), পুরোনোটা চুলায় দিলেন (rm)। চুলায় গেলে কিন্তু আর ফেরত আসে না।

## 4. mkdir · touch · এমকেডিআর ও টাচ

**In simple words:** `mkdir` makes a new folder. `touch` makes a new empty file.

**Easy example:** Buying a new drawer, and putting a blank paper in it.

**Real example:** Starting a new project: one folder and a few empty files.

```bash
mkdir -p wedding/guests
touch wedding/guests/list.txt
find wedding | sort
```

```output
wedding
wedding/guests
wedding/guests/list.txt
```

**সহজ কথায়:** `mkdir` নতুন ফোল্ডার বানায়। `touch` নতুন ফাঁকা ফাইল বানায়।

**উদাহরণ:** বিয়ের কাজ শুরু। একটা নতুন ফাইল-ফোল্ডার কিনলেন (mkdir), ভেতরে একটা সাদা কাগজ রাখলেন (touch), পরে তাতে মেহমানের নাম লিখবেন।

## 5. cat · less · head · tail · ফাইল পড়া

**In simple words:** `cat` shows the whole file. `less` lets you scroll page by page. `head` shows the beginning. `tail` shows the end.

**Easy example:** Read the full letter, turn it page by page, read only the first lines, or only the last lines.

**Real example:** `tail -f app.log` keeps showing new log lines as they arrive.

```bash
printf "Mon\nTue\nWed\nThu\nFri\n" > days.txt
head -n 2 days.txt
echo "..."
tail -n 1 days.txt
```

```output
Mon
Tue
...
Fri
```

**সহজ কথায়:** `cat` পুরো ফাইল দেখায়। `less` পাতা উল্টে উল্টে দেখায়। `head` শুধু শুরুটা, `tail` শুধু শেষটা।

**উদাহরণ:** লম্বা চিঠি এল। পুরোটা একটানে পড়লেন (cat), বা পাতা উল্টে পড়লেন (less), বা শুধু "প্রিয় মা" অংশটুকু (head), বা শুধু শেষের "ইতি" অংশটুকু (tail)।

## 6. Permissions (chmod) · পারমিশন

**In simple words:** Every file says who may read (r), write (w) and run (x) it. There are three groups: the owner, the group, and everyone else. `chmod` changes this.

**Easy example:** Your diary: you may read and write, your sister may only read, others may not touch it.

**Real example:** SSH refuses to use your private key if other people are able to read it. The fix is `chmod 600`.

```bash
touch diary.txt
chmod 640 diary.txt
ls -l diary.txt | cut -c1-10
# 6 = read+write (owner), 4 = read (group), 0 = nothing (others)
```

```output
-rw-r-----
```

**সহজ কথায়:** প্রতিটা ফাইলে লেখা থাকে কে পড়তে (r), লিখতে (w) আর চালাতে (x) পারবে। দল তিনটা: মালিক, তাঁর গ্রুপ, আর বাকি সবাই। `chmod` দিয়ে এটা বদলানো যায়।

**উদাহরণ:** আপনার ডায়েরি। আপনি পড়তেও পারেন, লিখতেও পারেন (৬)। বোন শুধু পড়তে পারে (৪)। বাইরের কেউ ছুঁতেও পারে না (০)। একসঙ্গে লিখলে 640।

## 7. Ownership (chown) · মালিকানা

**In simple words:** Every file has an owner and a group. `chown` changes them. Usually only the admin can do it.

**Easy example:** Changing the name on land papers. You cannot just write in a new name; it goes through the office.

**Real example:** A website cannot save uploaded photos because the folder belongs to another user. `chown` fixes it.

```text
sudo chown rina:family photo.jpg

rina     the new owner
family   the new group
sudo     do it as admin
```

**সহজ কথায়:** প্রতিটা ফাইলের একজন মালিক আর একটা গ্রুপ থাকে। `chown` দিয়ে মালিক বদলানো হয়। সাধারণত শুধু অ্যাডমিন এটা পারেন।

**উদাহরণ:** জমির দলিলে নাম বদলানো। নিজে কলম দিয়ে নাম কেটে লিখলে হয় না, ভূমি অফিসে গিয়ে করতে হয়। এখানে ভূমি অফিস হলো `sudo`।

## 8. Users & Groups · ইউজার ও গ্রুপ

**In simple words:** Each person or program gets its own user. A group is a set of users who share the same rights. The user `root` can do anything.

**Easy example:** At school each student has a name, and "Class 5" is a group. Only Class 5 may enter the Class 5 room. The headmaster has every key.

**Real example:** A website's program runs as its own weak user, so if it is hacked the damage stays small.

```text
whoami                          who am I?
id                              my number and my groups
sudo useradd -m rina            add a user called rina
sudo usermod -aG family rina    add rina to the group family
```

**সহজ কথায়:** প্রতিটা মানুষ বা প্রোগ্রামের আলাদা ইউজার থাকে। একই অধিকার যাদের, তাদের নিয়ে গ্রুপ। `root` নামের ইউজার সব করতে পারে।

**উদাহরণ:** স্কুলে প্রতিটা ছাত্রের নাম আছে, আর "ক্লাস ফাইভ" একটা গ্রুপ। ক্লাস ফাইভের ঘরে শুধু ওরাই ঢোকে। হেডমাস্টারের কাছে সব ঘরের চাবি, তিনি হলেন root।

## 9. grep · গ্রেপ (লেখা খোঁজা)

**In simple words:** `grep` searches inside files and shows the lines that contain your word.

**Easy example:** Running a finger down a long guest list to find every "Karim".

**Real example:** `grep "ERROR" app.log` pulls out only the error lines from a huge log.

```bash
printf "Karim rice 60\nRina oil 180\nKarim tea 10\n" > bill.txt
grep "Karim" bill.txt
```

```output
Karim rice 60
Karim tea 10
```

**সহজ কথায়:** `grep` ফাইলের ভেতরে একটা শব্দ খোঁজে, আর যে যে লাইনে শব্দটা আছে সেগুলো দেখায়।

**উদাহরণ:** বাকির খাতায় আঙুল বুলিয়ে দেখলেন কোথায় কোথায় "করিম" লেখা। পেলেন দুই লাইন: চাল ৬০, চা ১০। রিনার লাইনটা বাদ।

## 10. find · ফাইন্ড (ফাইল খোঁজা)

**In simple words:** `find` looks for files by name, size or date, also inside all the inner folders. `grep` searches the words inside files; `find` searches for the files themselves.

**Easy example:** Searching the whole house for the glasses you put down somewhere.

**Real example:** `find / -size +1G` helps when a disk is full and you want the giant files.

```bash
mkdir -p home/bedroom home/kitchen
touch home/kitchen/glasses.txt home/bedroom/book.txt
find home -name "glasses*"
```

```output
home/kitchen/glasses.txt
```

**সহজ কথায়:** `find` নাম, আকার বা তারিখ দিয়ে ফাইল খোঁজে, ভেতরের সব ফোল্ডারসহ। `grep` খোঁজে ফাইলের ভেতরের লেখা, আর `find` খোঁজে ফাইলটাকেই।

**উদাহরণ:** চশমা কোথায় রেখেছেন মনে নেই। ঘরে ঘরে খুঁজে পাওয়া গেল রান্নাঘরে! `find` ঠিক এভাবেই পুরো বাড়ি খুঁজে দেয়।

## 11. Pipes & Redirection · পাইপ ও রিডাইরেকশন

**In simple words:** The pipe `|` gives one command's answer to the next command. `>` saves the answer to a file, replacing what was there. `>>` adds to the end.

**Easy example:** Washing dishes in a line: one washes, one rinses, one dries. Then the plates go into the cupboard (`>`).

**Real example:** Small commands joined by pipes can answer big questions, such as "which visitor came most often?"

```bash
printf "tea\nrice\ntea\noil\ntea\n" > sales.txt
sort sales.txt | uniq -c | sort -rn | head -n 1 | awk '{print $2, $1}' > best.txt
cat best.txt
```

```output
tea 3
```

**সহজ কথায়:** পাইপ `|` এক কমান্ডের ফল পরের কমান্ডের হাতে তুলে দেয়। `>` ফলটা ফাইলে রাখে, আগের লেখা মুছে। `>>` আগের লেখার নিচে যোগ করে।

**উদাহরণ:** দাওয়াত শেষে থালা ধোয়া। একজন মাজে, একজন ধোয়, একজন মোছে, হাতে হাতে এগোয়। এটা পাইপ। শেষে আলমারিতে তুলে রাখা হলো `>`।

## 12. Processes (ps · top) · প্রসেস

**In simple words:** A process is a program that is running now. Each has a number called a PID. `ps` takes a snapshot of them; `top` shows them live.

**Easy example:** A recipe in the book is a program. The curry cooking on the stove is a process. `ps` is a photo of the kitchen, `top` is watching it.

**Real example:** The server is slow. Run `top` and see which program is using all the CPU.

```text
ps aux        photo of everything that is running
top           live view, press q to leave

  PID  USER  %CPU  COMMAND
 4312  rina  97.0  video-maker      <- here is the greedy one
  880  root   0.3  sshd
```

**সহজ কথায়:** যে প্রোগ্রাম এখন চলছে সেটাই প্রসেস। প্রত্যেকের একটা নম্বর আছে, নাম পিআইডি। `ps` একবার ছবি তুলে দেখায়, `top` সরাসরি দেখাতে থাকে।

**উদাহরণ:** বইয়ের রেসিপিটা প্রোগ্রাম, আর চুলায় যে তরকারি ফুটছে সেটা প্রসেস। রান্নাঘরের ছবি তুললে ps, দাঁড়িয়ে দেখতে থাকলে top। দেখলেন কোন হাঁড়ি বেশি গ্যাস খাচ্ছে।

## 13. kill & Signals · কিল ও সিগন্যাল

**In simple words:** `kill` sends a message, called a signal, to a process. The normal one (TERM) asks politely: "please finish and close." The strong one (`kill -9`) stops it at once, and unsaved work is lost.

**Easy example:** First you tell the child, "Finish and come to eat." If he ignores you for long, you switch off the TV.

**Real example:** Pressing Ctrl+C sends a signal too, one called INT.

```bash
sleep 100 &
pid=$!
kill $pid
wait $pid 2>/dev/null || true
kill -0 $pid 2>/dev/null && echo "still running" || echo "stopped"
```

```output
stopped
```

**সহজ কথায়:** `kill` চলন্ত প্রোগ্রামকে একটা সংকেত পাঠায়। সাধারণ সংকেত ভদ্রভাবে বলে, "কাজ গুছিয়ে বন্ধ করো।" `kill -9` সঙ্গে সঙ্গে থামিয়ে দেয়, না রাখা কাজ হারিয়ে যায়।

**উদাহরণ:** ছেলেকে বললেন, "টিভি বন্ধ করে খেতে এসো।" এটা সাধারণ kill। অনেকবার বলেও কাজ না হলে গিয়ে সুইচটাই বন্ধ করে দিলেন, এটা kill -9।

## 14. Package Managers · প্যাকেজ ম্যানেজার

**In simple words:** A package manager installs, updates and removes software with one command, and also brings the other pieces that software needs.

**Easy example:** You tell a trusted grocer, "Everything for biryani." He brings rice, meat and spices together.

**Real example:** Ubuntu and Debian use `apt`, Fedora uses `dnf`, Alpine uses `apk`.

```text
sudo apt update            get the newest price list
sudo apt install nginx     bring nginx and what it needs
sudo apt upgrade           renew everything installed
sudo apt remove nginx      take it away
```

**সহজ কথায়:** প্যাকেজ ম্যানেজার এক কমান্ডেই সফটওয়্যার বসায়, হালনাগাদ করে বা সরায়। সঙ্গে যা যা লাগে তাও নিয়ে আসে।

**উদাহরণ:** বিশ্বস্ত দোকানিকে বললেন, "বিরিয়ানির সব জিনিস দিন।" তিনি চাল, মাংস, মসলা, ঘি সব একসঙ্গে দিলেন। একটা একটা করে মনে করতে হলো না।

## 15. Environment Variables · এনভায়রনমেন্ট ভ্যারিয়েবল

**In simple words:** Small named notes that programs can read while running. They keep settings out of the code.

**Easy example:** A note on the fridge: "Milk is in the lower shelf." Anyone in the kitchen can read it.

**Real example:** The same app uses a test database on your laptop and the real one on the server, just by a different `DATABASE_URL`.

```bash
export SHOP_NAME="Nani Tea Stall"
echo "Welcome to $SHOP_NAME"
```

```output
Welcome to Nani Tea Stall
```

**সহজ কথায়:** এগুলো নাম দেওয়া ছোট ছোট চিরকুট, যা চলন্ত প্রোগ্রাম পড়তে পারে। এতে সেটিং কোডের ভেতরে লিখতে হয় না।

**উদাহরণ:** ফ্রিজের গায়ে চিরকুট: "আজ দুধ নিচের তাকে।" রান্নাঘরে যে আসে সে-ই পড়ে কাজ করে। কাল জায়গা বদলালে শুধু চিরকুটটা বদলালেই হয়।

## 16. Bash Scripting · ব্যাশ স্ক্রিপ্ট

**In simple words:** Write several commands in one file, and run them all together with one word.

**Easy example:** A written morning list: boil water, make tea, wake the children. Anyone can follow it, the same way each day.

**Real example:** A backup script that runs every night, copying important files.

```bash
cat > greet.sh <<'EOF'
#!/bin/bash
for name in Karim Rina Salma; do
  echo "Salam, $name"
done
EOF
chmod +x greet.sh
./greet.sh
```

```output
Salam, Karim
Salam, Rina
Salam, Salma
```

**সহজ কথায়:** অনেকগুলো কমান্ড একটা ফাইলে লিখে রাখা, তারপর একবারেই সব চালানো।

**উদাহরণ:** সকালের কাজের তালিকা: পানি গরম করো, চা বানাও, বাচ্চাদের ডাকো। তালিকা দেখে যে কেউ রোজ একইভাবে করতে পারে। কম্পিউটারের জন্য এমন তালিকাই স্ক্রিপ্ট।

## 17. cron Jobs · ক্রন জব

**In simple words:** `cron` runs a command by itself at a fixed time: every night, every Friday, every 5 minutes.

**Easy example:** An alarm clock for your computer. It doesn't just ring; it does the work.

**Real example:** Nightly backups and monthly reports are often cron jobs.

```text
0 2 * * *  /home/rina/backup.sh       every night at 2:00

minute  hour  day  month  weekday
  0      2     *     *      *          (* means "every")
```

**সহজ কথায়:** ক্রন ঠিক সময়ে নিজে থেকেই একটা কমান্ড চালায়: রোজ রাতে, প্রতি শুক্রবার, বা প্রতি ৫ মিনিটে।

**উদাহরণ:** অ্যালার্ম ঘড়ি শুধু ডাকে, কিন্তু ক্রন কাজটাও করে দেয়। যেমন রোজ রাত ২টায় সবাই ঘুমালে নিজেই জরুরি ফাইলের কপি রেখে দেয়।

## 18. SSH · এসএসএইচ

**In simple words:** SSH lets you control a far-away computer safely by typing. Everything sent between you is locked.

**Easy example:** Phoning home and telling your son, "Switch off the pump." You are far away, but the work gets done there.

**Real example:** Developers log in to cloud servers with SSH. A key pair is safer than a password: you keep the private key, the server gets only the public one.

```text
ssh-keygen -t ed25519              make a key pair, once
ssh rina@203.0.113.7               log in to the far computer
scp photo.jpg rina@203.0.113.7:    copy a file there
exit                               come back
```

**সহজ কথায়:** এসএসএইচ দিয়ে দূরের কম্পিউটার নিরাপদে চালানো যায়, শুধু লিখে লিখে। মাঝপথে কেউ কথাগুলো পড়তে পারে না।

**উদাহরণ:** ঢাকায় বসে গ্রামের বাড়িতে ফোন করে বললেন, "পানির পাম্পটা বন্ধ করো।" কাজ হলো গ্রামে, হুকুম গেল ঢাকা থেকে। আর এই ফোনের কথা বাইরের কেউ শুনতে পায় না।

## 19. curl · ping · netstat · নেটওয়ার্ক দেখার কমান্ড

**In simple words:** `ping` asks "are you there?" and measures the time. `curl` fetches a web page or calls an API. `netstat` shows open connections; newer systems use `ss`.

**Easy example:** Knocking on a door, asking for something at the door, and checking which doors of your own house are open.

**Real example:** The website does not open. First `ping`, then `curl`, then check on the server that something is listening on port 443. A missing ping reply alone proves little, because some servers ignore pings.

```text
ping -c 3 example.com          knock three times
curl -I https://example.com    ask for the headers only
ss -tlnp                       which doors (ports) are open here?
```

**সহজ কথায়:** `ping` জিজ্ঞেস করে, "আছ?" আর সময় মাপে। `curl` ওয়েবপেজ বা এপিআই থেকে উত্তর আনে। `netstat` দেখায় কোন কোন সংযোগ খোলা, নতুন সিস্টেমে এর জায়গায় `ss`।

**উদাহরণ:** কারও দরজায় টোকা দিলেন, এটা ping। দরজায় দাঁড়িয়ে বললেন, "একটু চিনি দিন," এটা curl। আর নিজের বাড়ির কোন কোন দরজা খোলা আছে ঘুরে দেখলেন, এটা netstat।

## 20. systemd & Services · সিস্টেমডি ও সার্ভিস

**In simple words:** A service is a program that runs quietly in the background. `systemd` starts services when the computer turns on and can restart them if they crash. `systemctl` is how you talk to it.

**Easy example:** A house manager who switches on the water pump each morning, and restarts it if it stops.

**Real example:** Most big Linux systems, such as Ubuntu, Debian and Fedora, use systemd.

```text
systemctl status nginx          how is it doing?
sudo systemctl start nginx      start now
sudo systemctl enable nginx     start by itself after every reboot
journalctl -u nginx             read its diary (logs)
```

**সহজ কথায়:** সার্ভিস হলো এমন প্রোগ্রাম যা পেছনে চুপচাপ চলতে থাকে। কম্পিউটার চালু হলে `systemd` এগুলো চালু করে, আর বলে দিলে বন্ধ হয়ে গেলেও আবার চালায়।

**উদাহরণ:** বাড়ির ম্যানেজার রোজ সকালে পানির পাম্প চালু করেন, থেমে গেলে আবার চালান। আপনি শুধু জিজ্ঞেস করেন, "পাম্প চলছে তো?" এটাই `systemctl status`।
