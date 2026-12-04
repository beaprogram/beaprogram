# Hi, I'm Arup Halder

I build **AI applications and reliable backends**: document extraction with human review, retrieval with traceable evidence, and services that handle retries and concurrent requests.

Based in **Halifax, Canada** · Master of Applied Computer Science student at **Dalhousie University**. Open to **junior AI engineering and backend software engineering roles in Canada**.

[Portfolio](https://beaprogram.github.io/) · [LinkedIn](https://www.linkedin.com/in/arup-halder) · [Email](mailto:aruphalder4602@gmail.com)

## Selected engineering work

### [PolicyTrace — retrieval with citations](https://github.com/beaprogram/policytrace)
Searches versioned policies by question and effective date using BM25 and domain vocabulary. Returns the original clause or abstains when evidence is weak. Includes a **32-question synthetic regression benchmark**; the browser edition runs the Python ranker locally through WebAssembly.

**Python · Information retrieval · BM25 · Pyodide**  
[Try the application](https://beaprogram.github.io/policytrace/) · [Benchmark and individual results](https://github.com/beaprogram/policytrace/blob/main/benchmark.json)

### [ExtractCheck — document extraction and review](https://github.com/beaprogram/extractcheck)
Extracts structured purchase-order and invoice fields with OCR and a local classifier. Reviewers can inspect highlighted source evidence, resolve arithmetic contradictions, and export approved values with an audit trail. Recorded **382/384 exact fields across 48 synthetic PDFs**; the benchmark is limited to the supported templates.

**Python · FastAPI · scikit-learn · Tesseract · SQLite**  
[Run the review workflow](https://github.com/beaprogram/extractcheck#try-the-demo) · [Evaluation](https://github.com/beaprogram/extractcheck/blob/main/evaluation.json)

### [DecisionRail — reliable payment workflows](https://github.com/beaprogram/Decision-Rail)
A synthetic payment backend with durable idempotency, concurrency-safe accounting, and ordered Kafka delivery through a transactional outbox. Integration tests exercise broker outages, retries, and recovery.

**Java · Spring Boot · PostgreSQL · Kafka**  
[Architecture](https://github.com/beaprogram/Decision-Rail/blob/main/docs/architecture.md) · [Verification](https://github.com/beaprogram/Decision-Rail/blob/main/docs/verification.md) · [Recorded walkthrough](https://github.com/beaprogram/Decision-Rail/releases/tag/v0.10.0)

### [QueuePilot — durable job processing](https://github.com/beaprogram/queuepilot)
Redis-backed jobs with fenced leases, delayed retries, dead-letter handling, and persistent recovery. Kubernetes verification exercises KEDA autoscaling with a 34-job workload. The hosted sample console uses a single worker; scaling evidence comes from the separate cluster run.

**Node.js · Redis · Lua · Kubernetes · KEDA**  
[Open the job console](https://queuepilot-8mk6.onrender.com/) · [Cluster evidence](https://github.com/beaprogram/queuepilot/blob/main/docs/kubernetes-evidence.json)

### [OceanSight — applied computer vision](https://github.com/beaprogram/OceanSight)
Marine-debris detection with video-disjoint data splits, model comparison, and FastAPI inference. Published results compare FP32 and INT8 ONNX models, including accuracy, model size, CPU timing, and evaluation limitations.

**Python · PyTorch · ONNX Runtime · FastAPI**  
[Results and limitations](https://github.com/beaprogram/OceanSight/blob/main/docs/RESULTS.md) · [Run locally](https://github.com/beaprogram/OceanSight#quick-start-for-reviewers)

### [ClearLedger — reconciliation and independent review](https://github.com/beaprogram/clearledger)
A local payment-reconciliation simulation with explainable matching, split allocations, independent approval, and replay of frozen inputs. Includes real Oracle integration checks and browser verification of the review workflow.

**Java · Spring Boot · Oracle · Angular**  
[Walkthrough](https://github.com/beaprogram/clearledger#three-minute-walkthrough) · [Verification and boundaries](https://github.com/beaprogram/clearledger/blob/main/docs/verification.md)

## Core toolkit

**AI & data:** Python, scikit-learn, PyTorch, OCR, information retrieval, SQL  
**Backend:** Java, Spring Boot, FastAPI, Node.js, PostgreSQL, Oracle, Redis  
**Quality & delivery:** pytest, JUnit, Testcontainers, Playwright, Docker, GitHub Actions

Each project links its implementation to runnable examples, verification evidence, and known limitations.
