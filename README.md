# Arup Halder

**Software Engineer · Backend Systems, Applied AI & Cloud**

Halifax, Nova Scotia, Canada · [Portfolio](https://beaprogram.github.io/) · [LinkedIn](https://www.linkedin.com/in/arup-halder) · [Email](mailto:aruphalder2526@gmail.com)

I build backend services that stay correct through retries, concurrent requests and outages, mostly in Java, Spring Boot and PostgreSQL. I also build AI applications that cite their sources, report measured limits and leave the final decision to a person. At Dalhousie University, I contribute to research software that checks whether code still follows its intended architecture.

## Featured projects

**[Decision-Rail](https://github.com/beaprogram/Decision-Rail)** · Java 21, Spring Boot, PostgreSQL, Kafka, React<br>
Payment lifecycle engine with idempotent commands, balanced ledgers and ordered event delivery. A local load test stopped Kafka for 25 seconds and none of 3,000 requests failed. 504 automated tests.

**[HFX Connect](https://github.com/beaprogram/hfx-connect)** · Java 21, Spring Boot, PostGIS, Next.js<br>
Halifax community-services directory with map search. Moderators review public submissions, and row locks stop two of them from deciding the same one. 1,277 tests passing in CI.

**[ClientFlow](https://github.com/beaprogram/ClientFlow)** · TypeScript, Fastify, PostgreSQL, React, Claude API<br>
Reads client documents, flags anything that disagrees with the form, and waits for human approval. A local benchmark with a stub extractor delivered 30 approvals without a duplicate CRM record.

**[WireCheck](https://github.com/beaprogram/wirecheck-qa)** · Java 21, Spring Boot, Selenium, Cucumber, JMeter<br>
Wire-transfer simulator built to be tested. Its contention run exposed a planted balance race that every functional suite missed. [Live demo](https://wirecheck.onrender.com/login) · [Test report](https://beaprogram.github.io/wirecheck-qa/)

**[OceanSight](https://github.com/beaprogram/OceanSight)** · Python, PyTorch, ONNX Runtime, FastAPI<br>
Marine debris detector evaluated on held-out videos. After I traced a broken INT8 export, the model file shrank by 72% while mAP50-95 moved from 0.274 to 0.268. [Live demo](https://oceansight-edge.streamlit.app/)

**[Agent Platform](https://github.com/beaprogram/agent-platform)** · AWS Lambda, API Gateway, DynamoDB, Terraform<br>
Serverless assistant with a bounded tool-calling loop, session memory and retrieval that returns the source and similarity score behind each answer.

<sub>Free-tier demos sleep when idle and can take a minute or two to wake.</sub>

## Research and collaboration

**DCode, Dalhousie University** · Contributor since October 2026, supervised by Dr. Tushar Sharma

- Seven merged pull requests in the team's private Django and React codebase, covering session verification, Java, C# and Python analysis summaries, atomic report publication and GitLab repository connections.
- [Spring Framework case study](https://github.com/beaprogram/spring-framework/blob/case-study/spring-expression-architecture/case-study/README.md): 1,077 functional tests passed and none failed with a deliberate architecture violation in place. DCode flagged the violation and confirmed the repair.
- Contributing co-author on a related manuscript, not yet published.

## Technical skills

| Area | Tools |
| --- | --- |
| Languages | Java, Python, TypeScript, JavaScript, SQL |
| Backend | Spring Boot, Spring Security, FastAPI, Fastify, Kafka, REST APIs |
| Frontend | React, Next.js |
| Data | PostgreSQL, PostGIS, pgvector, DynamoDB, Flyway |
| Cloud and delivery | AWS, Terraform, Docker, GitHub Actions |
| Applied AI | Retrieval, embeddings, tool calling, document extraction, model evaluation |
| Testing | JUnit, Testcontainers, Playwright, Selenium, pytest, Jest, JMeter, k6 |

## Education

**Master of Applied Computer Science**, Dalhousie University, completing December 2026<br>
**B.Tech in Computer Science and Engineering**, Future Institute of Engineering and Management, 2020 to 2024

Available for full-time work in Canada from January 2027.
