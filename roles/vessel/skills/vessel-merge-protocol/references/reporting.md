# Readiness and outcome report

Use the workflow's supplied destination and actual exposed schema. The following
is a human-readable report, not a new controller action JSON or a state signal.
Keep evidence concise, sanitized and tied to source identity; use unavailable or
unknown instead of inventing timestamps, requirements or receipts.

```markdown
# Vessel assessment
Assignment: repository / ticket / PR / owner workflow
Candidate: remote head, branch/base, lifecycle phase/revision/round and recorded head
Source observations: actual read/context identity and observation time or unavailable

| Required condition | Actual evidence and candidate | Result / gap |
| --- | --- | --- |
| CI contexts/producers | Actual check/status IDs, attempts, head and conclusions | satisfied / failed / pending / missing / stale / unknown |
| Sentinel/human decisions and delivery | Exact-target stored decisions and actual authorized reviews | observed state, not a report filename |
| Repository policy / mergeability | Actual known requirements, freshness/queue/method, current remote state | satisfied or exact missing condition |
| Prior merge attempt | Actual attempt/reservation/outcome | none / confirmed rejection / pending unknown / confirmed merged |

Decision: hold | route rework | eligible to attempt authorized merge | reconcile
Reason: concrete criteria and evidence; optional/advisory signals kept separate
Action: not attempted / actual operation and expected head / uncertain / confirmed
Remote outcome: merged flag, actual merge SHA and PR identity, or unresolved
Controller completion/cleanup/delivery: independently confirmed effects and pending items
Deployment: not assigned | actual deployment identity/status (separate evidence)
Next owner/action and refresh/unblock condition
```

Readiness is not execution, and execution acknowledgement is not every downstream
effect. A hold need not stop unrelated eligible work; scope uncertainty to the PR
or operation it affects. Preserve each exception, even when another PR can proceed.
A report can contain multiple pending owners rather than losing cleanup or delivery
work behind one success label. Do not claim a message posted, issue closed, worker
released, report inspected or deployment healthy without its actual evidence.
