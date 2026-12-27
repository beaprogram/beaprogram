# Arup Halder

**Backend and applied AI engineer. Java, Spring Boot, Python, FastAPI, PostgreSQL.**

I build services that keep their data correct when requests repeat, collide or lose a dependency. When I add AI, I measure it and publish what it gets wrong. I study for a Master of Applied Computer Science at Dalhousie University in Halifax, Nova Scotia, and I am open to software engineering roles in Canada.

[Portfolio](https://beaprogram.github.io/) · [LinkedIn](https://www.linkedin.com/in/arup-halder)

## Projects

### [DecisionRail](https://github.com/beaprogram/Decision-Rail)

*Java, Spring Boot, PostgreSQL, Kafka*

- A payment backend for synthetic money. The payment, its ledger entries and an outbox row are saved in one PostgreSQL transaction. A worker sends the outbox row to Kafka until Kafka confirms it, and consumers ignore repeats.
- In a local load test, Kafka was stopped for 25 seconds. None of 3,000 requests failed, and the waiting events were delivered within 22 seconds of its return. This was one machine, not production traffic.

[Demo video](https://github.com/beaprogram/Decision-Rail/releases/download/v0.10.0/visitor-walkthrough.webm) · [Failure cases](https://github.com/beaprogram/Decision-Rail/blob/main/docs/architecture.md) · [Load tests](https://github.com/beaprogram/Decision-Rail/blob/main/docs/performance.md)

### [OceanSight](https://github.com/beaprogram/OceanSight)

*Python, PyTorch, ONNX Runtime*

- Finds marine debris in underwater images, on a CPU.
- My first compressed model found nothing. I traced it to box positions and confidence scores sharing one rounding step. The fixed model is 72% smaller, and its detection score (mAP50-95) goes from 0.274 to 0.268.
- That score is modest. The model misses debris, so a person has to review its results.

[Live demo](https://oceansight-edge.streamlit.app/) · [Results and limits](https://github.com/beaprogram/OceanSight/blob/main/docs/RESULTS.md)

### [Homebase](https://github.com/beaprogram/Homebase)

*Java, Spring Boot, Python, FastAPI, PostgreSQL, pgvector, React*

- Housing search that answers questions from its listings. It reads price, type, bedrooms and area from a question, filters in SQL and ranks the rest by meaning.
- On 32 held-out questions, that raised Recall@3 from 0.56 to 0.93. The data is 20 synthetic listings, and the language model's answers are not scored yet.

[Live demo](https://homebase-frontend-54zw.onrender.com/) (search only, AI answers run locally) · [Evaluation](https://github.com/beaprogram/Homebase/blob/main/ai-service/eval/README.md)

### [WireCheck](https://github.com/beaprogram/wirecheck-qa)

*Java, Spring Boot, Selenium, JMeter*

- A wire-transfer simulator for testing the tests. I planted a race condition in a copy. Every functional suite passed, and a one-minute contention run failed 475 requests.

[Live demo](https://wirecheck.onrender.com/login) · [Test report](https://beaprogram.github.io/wirecheck-qa/) · [Evidence](https://github.com/beaprogram/wirecheck-qa/blob/main/docs/evidence/phase7-performance-check.md)

### [HFX Connect](https://github.com/beaprogram/hfx-connect)

*Java, Spring Boot, PostgreSQL with PostGIS, Next.js*

- Halifax community services with indexed distance search. Moderation takes a row lock first, so two moderators cannot decide the same report.

[Design decisions](https://github.com/beaprogram/hfx-connect/tree/main/docs/decisions)

### [Agent Platform](https://github.com/beaprogram/agent-platform)

*Python, AWS Lambda, API Gateway, DynamoDB, Terraform*

- Cloud architecture coursework. The assistant picks from three tools in at most five steps and returns the passages it used.

[Architecture](https://github.com/beaprogram/agent-platform#architecture)

Free demos sleep when idle, so the first visit can take a few minutes.

## Research and open source

- **DCode, Dalhousie University.** A research tool that checks whether code still follows its intended architecture. In a [Spring Framework case study](https://github.com/beaprogram/spring-framework/blob/case-study/spring-expression-architecture/case-study/README.md), a deliberate design violation passed all 1,077 functional tests that ran, and DCode reported it. I have seven merged pull requests in the team's private repository.
- **BlueSeer ERP.** An [open refactoring pull request](https://github.com/blueseerERP/blueseer/pull/177) to an open-source Java system.

I use AI coding tools, and many of my commits carry an AI co-author credit.
