# Arup Halder

**Backend and applied AI engineer. Java, Spring Boot, Python, FastAPI, PostgreSQL.**

I build backends that keep data correct when requests repeat or a dependency fails, and AI features with measured results. I completed a Master of Applied Computer Science at Dalhousie University in Halifax in December 2026 and am open to software engineering roles in Canada.

[Portfolio](https://beaprogram.github.io/) · [LinkedIn](https://www.linkedin.com/in/arup-halder) · [aruphalder2526@gmail.com](mailto:aruphalder2526@gmail.com)

## Projects

### [DecisionRail](https://github.com/beaprogram/Decision-Rail)

*Java, Spring Boot, PostgreSQL, Kafka*

- No failed requests out of 3,000 in a local load test that stopped Kafka for 25 seconds. Waiting events arrived within 22 seconds of its return.
- A payment, its ledger entries and its outgoing event are saved in one transaction. Consumers ignore repeats. All money is synthetic.

[Demo video](https://github.com/beaprogram/Decision-Rail/releases/download/v0.10.0/visitor-walkthrough.webm) · [Run it in Codespaces](https://codespaces.new/beaprogram/Decision-Rail?quickstart=1) · [Failure cases](https://github.com/beaprogram/Decision-Rail/blob/main/docs/architecture.md) · [Load tests](https://github.com/beaprogram/Decision-Rail/blob/main/docs/performance.md)

### [OceanSight](https://github.com/beaprogram/OceanSight)

*Python, PyTorch, ONNX Runtime*

- Repaired a compressed marine debris detector that found nothing. It is now 72% smaller, and mAP50-95 goes from 0.274 to 0.268.
- Runs on a CPU. It still misses debris, so a person reviews the results.

[Live demo](https://oceansight-edge.streamlit.app/) · [Results and limits](https://github.com/beaprogram/OceanSight/blob/main/docs/RESULTS.md)

### [Homebase](https://github.com/beaprogram/Homebase)

*Java, Spring Boot, Python, FastAPI, pgvector, React*

- Raised Recall@3 from 0.56 to 0.93 on 32 held-out questions by applying price, type and area filters in SQL before the vector search.
- Tested on 20 synthetic listings. The language model's answers are not scored yet.

[Live demo](https://homebase-frontend-54zw.onrender.com/) (search only) · [Evaluation](https://github.com/beaprogram/Homebase/blob/main/ai-service/eval/README.md)

### [WireCheck](https://github.com/beaprogram/wirecheck-qa)

*Java, Spring Boot, Selenium, JMeter*

- A wire-transfer simulator. A race condition I planted passed every functional suite, then failed 475 requests in a one-minute contention run.

[Live demo](https://wirecheck.onrender.com/login) · [Demo sign-in](https://github.com/beaprogram/wirecheck-qa#wirecheck) · [Walkthrough without the demo](docs/wirecheck-walkthrough.md) · [Test report](https://beaprogram.github.io/wirecheck-qa/) · [Evidence](https://github.com/beaprogram/wirecheck-qa/blob/main/docs/evidence/phase7-performance-check.md)

### [HFX Connect](https://github.com/beaprogram/hfx-connect)

*Java, Spring Boot, PostGIS, Next.js*

- Halifax community services with indexed distance search. Row locks stop two moderators from deciding the same report.

[Design decisions](https://github.com/beaprogram/hfx-connect/tree/main/docs/decisions)

### [Agent Platform](https://github.com/beaprogram/agent-platform)

*Python, AWS Lambda, DynamoDB, Terraform*

- Cloud coursework. An assistant uses three tools in at most five steps and shows its sources.

[Architecture](https://github.com/beaprogram/agent-platform#architecture)

Free demos sleep when idle. The first visit can take a few minutes.

## Research and open source

- **DCode, Dalhousie University.** Checks whether code follows its intended architecture. In a [Spring Framework case study](https://github.com/beaprogram/spring-framework/blob/case-study/spring-expression-architecture/case-study/README.md), it reported a design violation that all 1,077 functional tests missed. Seven of my pull requests are merged in the private repository.
- **BlueSeer ERP.** An [open refactoring pull request](https://github.com/blueseerERP/blueseer/pull/177) to a Java system.
- **Spring for Apache Kafka.** An [open pull request (#5156)](https://github.com/spring-projects/spring-kafka/pull/5156), developed with Claude.

I use AI coding tools, and many of my commits carry an AI co-author credit.
