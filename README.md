# Software Development, Made Easy · সফটওয়্যার শেখা, সহজ করে

160 software and maths topics explained so simply that your grandmother could follow. Each topic has a simple explanation, an everyday example, a real software example and a short code sample in English, then an explanation and an example in Bangla.

১৬০টি বিষয়, এমন সহজ করে লেখা যে নানি-দাদিও বুঝবেন। প্রতিটা বিষয়ে আছে সহজ ব্যাখ্যা আর রোজকার জীবনের উদাহরণ।

**Read it on the website:** https://abrarhayatnadim.github.io/research/software-made-easy/

## [1. Data Structures & Algorithms · ডেটা স্ট্রাকচার ও অ্যালগরিদম](docs/01-dsa.md)

Arrays, Strings, Hashing, Two Pointers, Sliding Window, Binary Search, Recursion, Backtracking, Linked Lists, Stacks & Queues, Heaps / Priority Queue, Binary Trees, Binary Search Trees, Tries, Graphs: BFS & DFS, Topological Sort, Dijkstra's Shortest Path, Union-Find, Dynamic Programming, Greedy

## [2. System Design · সিস্টেম ডিজাইন](docs/02-system-design.md)

Vertical vs Horizontal Scaling, Load Balancing, Caching, CDN, Database Sharding, Replication, CAP Theorem, Consistency Models, Consistent Hashing, Message Queues, Rate Limiting, API Gateway, Monolith vs Microservices, SQL vs NoSQL, Indexing, Forward & Reverse Proxy, Heartbeats & Health Checks, Idempotency, Bloom Filters, Distributed Transactions

## [3. SQL · এসকিউএল](docs/03-sql.md)

SELECT, WHERE, ORDER BY, GROUP BY, HAVING, DISTINCT, LIMIT / OFFSET, INNER JOIN, LEFT JOIN, COUNT · SUM · AVG, CASE WHEN, WITH (CTE), ROW_NUMBER() OVER, INSERT INTO, UPDATE, DELETE, CREATE TABLE, ALTER TABLE, CREATE INDEX, DROP TABLE

## [4. APIs · এপিআই](docs/04-apis.md)

What is an API, REST, HTTP Methods, Status Codes, Request & Response, Headers, JSON, Endpoints & Resources, Query & Path Params, API Keys, OAuth 2.0 & JWT, Rate Limiting, Pagination, Versioning, Idempotency, CORS, GraphQL, gRPC, Webhooks, OpenAPI Docs

## [5. Microservices · মাইক্রোসার্ভিস](docs/05-microservices.md)

Monolith vs Microservices, Service Boundaries (DDD), API Gateway, Service Discovery, Sync vs Async Communication, REST vs gRPC, Kafka & RabbitMQ, Event-Driven Architecture, Database per Service, Saga Pattern, CQRS, Event Sourcing, Circuit Breaker, Retries & Timeouts, Load Balancing, Docker, Kubernetes, Service Mesh, Distributed Tracing, Logging & Monitoring

## [6. Computer Networks · কম্পিউটার নেটওয়ার্ক](docs/06-computer-networks.md)

OSI Model, TCP/IP Model, IP Addressing, Subnetting & CIDR, MAC Address & ARP, DNS, DHCP, TCP vs UDP, 3-Way Handshake, Ports & Sockets, HTTP & HTTPS, TLS / SSL, NAT, Routing, Switches vs Routers, Firewalls, Proxies & VPN, Load Balancers, Latency, Bandwidth & Throughput

## [7. Linux · লিনাক্স](docs/07-linux.md)

File System Hierarchy, ls · cd · pwd, cp · mv · rm, mkdir · touch, cat · less · head · tail, Permissions (chmod), Ownership (chown), Users & Groups, grep, find, Pipes & Redirection, Processes (ps · top), kill & Signals, Package Managers, Environment Variables, Bash Scripting, cron Jobs, SSH, curl · ping · netstat, systemd & Services

## [8. Math for Machine Learning · মেশিন লার্নিংয়ের গণিত](docs/08-math-for-ml.md)

Vectors, Dot Product, Matrix Multiplication, Norms, Eigenvectors, SVD, Derivatives, Gradients, Chain Rule, Gradient Descent, Convexity, Probability Distributions, Expected Value, Variance, Central Limit Theorem, Bayes' Theorem, Maximum Likelihood, Softmax, Cross Entropy, KL Divergence

## For editing

The text lives in `docs/`. Python 3.10+ is enough; nothing to install.

```bash
python3 tools/check.py        # runs every Python, SQL and shell example and compares the output
python3 tools/build_site.py ../abrarhayatnadim.github.io/research/software-made-easy   # rebuilds the web pages
```

The animated stories are in `tools/scenes/`, one file per chapter (chapters 2 to 8; chapter 1 has none), and `tools/anim.js` plays them. A chapter with a scene file gets its animations at the next build.

The topic lists of chapters 1 to 7 follow a roadmap video by CodeCraft Pro, and chapter 8 follows the video "20 Math Concepts You Need for ML". The explanations and examples were written for this project.
