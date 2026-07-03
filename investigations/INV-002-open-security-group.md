# INV-002 -- Security Group Opened to 0.0.0.0/0

| Field | Value |
| --- | --- |
| Alert | Detection 04 (SG opened to world) |
| Severity | Medium |
| Source | CloudTrail (`index=aws`) |
| MITRE ATT&CK | T1562 |
| Status | Closed -- True Positive (misconfiguration) |

## 1. Alert
Detection 04 fired on an `AuthorizeSecurityGroupIngress` event adding `0.0.0.0/0` on port 22 to `sg-target`.

## 2. Triage
- Identified the actor from `userIdentity.arn` and the source IP of the API call -- matched the lab admin IAM user.
- Checked follow-on activity: VPC Flow Logs showed external ACCEPT traffic on port 22 from unknown IPs within 30 minutes of the change.
- Cross-checked auth logs on the instance for login attempts from those IPs.

## 3. Findings
- Rule was added manually during testing and forgotten -- a realistic "temporary change becomes permanent" scenario.
- Internet-wide SSH exposure began attracting scanner traffic in under 30 minutes.

## 4. Verdict
True positive misconfiguration; no successful unauthorized access (verified via auth logs).

## 5. Response
- Reverted the rule; re-scoped SSH to admin IP only.
- Ran `scripts/python/check_open_security_groups.py` across the account to confirm no other world-open rules.
- Roadmap item: Lambda auto-remediation to revoke world-open rules on detection.

## 6. Lessons
- CloudTrail change-detection + flow-log validation is a fast, reliable pair: one shows *what changed*, the other shows *what it exposed*.
