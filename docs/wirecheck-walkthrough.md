# WireCheck walkthrough

This page shows what the [WireCheck](https://github.com/beaprogram/wirecheck-qa) demo does, for when the free server is asleep or offline. The [test report](https://beaprogram.github.io/wirecheck-qa/) is hosted separately and stays available.

To try it yourself, open the [live demo](https://wirecheck.onrender.com/login) and use a [demo account](https://github.com/beaprogram/wirecheck-qa#wirecheck). The first visit can take about 90 seconds. All money, names and accounts are synthetic.

## One large transfer, three roles

| Step | Who | What happens | Status |
| --- | --- | --- | --- |
| 1 | `maker` | Creates a wire of 10,000.01 CAD | Pending approval, because it is over 10,000 |
| 2 | `maker` | Cannot approve it | Only a checker who did not create it can |
| 3 | `checker` | Approves it. The money is reserved | Approved |
| 4 | `checker` | Releases it. The payment message is created | Released |
| 5 | `compliance` | Sends the simulated network answer through the API | Settled, or rejected with the money returned |

A wire that matches the watchlist stops on hold until `compliance` clears or rejects it. Every change is added to the activity list on the wire's page.

```mermaid
stateDiagram-v2
    [*] --> Received
    Received --> Validated
    Validated --> PendingApproval: over 10,000.00
    Validated --> Approved: 10,000.00 or less
    PendingApproval --> Approved: checker approves
    PendingApproval --> Rejected: checker rejects
    Approved --> Released: checker releases
    Released --> Settled: network accepts
    Released --> Rejected: network rejects
    Settled --> Returned: full return
```

## What the tests showed

I planted a race condition in a copy, where two releases can overwrite the same balance.

| Test | Result |
| --- | --- |
| Service tests | 76 of 76 passed |
| API tests | 37 of 37 passed |
| Cucumber scenarios | 31 of 31 passed |
| Load test, 1 minute | Passed |
| Load test, 5 minutes | 1 error in 5,020 requests |
| Many payers on one account, 1 minute | **475 failed requests** and a wrong balance |

The last test exists because the others miss this fault. The [full record](https://github.com/beaprogram/wirecheck-qa/blob/main/docs/evidence/phase7-performance-check.md) has the commands and the environment.
