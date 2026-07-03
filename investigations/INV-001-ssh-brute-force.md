# INV-001 -- SSH Brute Force Followed by Successful Login

| Field | Value |
| --- | --- |
| Alert | Detection 08 (SSH brute force) + Detection 09 (success after failures) |
| Severity | High |
| Source | Linux auth logs (`index=oslogs`) |
| MITRE ATT&CK | T1110.001, T1078 |
| Status | Closed -- True Positive (lab simulation) |

## 1. Alert
Detection 08 fired: 15 failed SSH logins in 10 minutes from a single source IP against `target-linux`, followed by detection 09: an accepted login from the same IP.

## 2. Triage
- Scoped the source IP: single IP, multiple invalid usernames (`baduser1`...`baduser15`) -- classic dictionary pattern, not a user typo.
- Checked VPC Flow Logs for the same IP: prior REJECT burst across ports 1-1000 (port scan -- detection 06 also fired). Recon -> access attempt chain.
- Verified the accepted login: user and key used, session start time, and commands run afterwards.

## 3. Findings
- Failure burst and success came from the same source IP within one hour -- correlated with `streamstats` over auth events.
- Timeline: port scan (T1046) -> SSH brute force (T1110.001) -> valid account login (T1078).

## 4. Verdict
True positive (controlled simulation). In production this pattern = active compromise.

## 5. Response
- Restricted SSH security group ingress to a single admin IP.
- Rotated credentials for the affected account; disabled password auth (`PasswordAuthentication no`), keys only.
- Documented the correlation search as a saved alert.

## 6. Lessons
- Auth-log detections are far stronger when correlated with network telemetry -- flow logs told the recon story that auth logs alone missed.
- Threshold tuning matters: 10 failures / 10 min caught the attack with zero false positives during the lab window.
