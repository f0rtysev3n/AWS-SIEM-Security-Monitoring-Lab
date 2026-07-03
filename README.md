# 🛡️ AWS SIEM Security Monitoring Lab

A hands-on, self-built Security Operations lab on AWS: centralized log collection from **3 log sources** into a SIEM, with **10+ alerts investigated** end-to-end using log correlation and threat-detection workflows mapped to **MITRE ATT&CK**.

> **Why I built this:** To gain practical SOC analyst experience -- ingesting real cloud telemetry, writing detections, triaging alerts, and documenting investigations the way a production SOC would.

---

## Architecture

```
 +-------------------------- AWS Account --------------------------+
 |                                                                 |
 |  +------------+   +----------------+   +--------------------+  |
 |  | CloudTrail |   | VPC Flow Logs  |   | EC2 (Linux)        |  |
 |  | API events |   | network traffic|   | auth.log / syslog  |  |
 |  +-----+------+   +-------+--------+   +---------+----------+  |
 |        |                  |                      |             |
 |        v                  v                      v             |
 |  +----------------------------------------------------------+  |
 |  |              S3 / CloudWatch Logs (collection)           |  |
 |  +---------------------------+------------------------------+  |
 |                              v                                 |
 |  +----------------------------------------------------------+  |
 |  |        SIEM -- Splunk on EC2 (indexing + search)         |  |
 |  |   Dashboards . Correlation searches . Alerting           |  |
 |  +----------------------------------------------------------+  |
 |                                                                 |
 +-----------------------------------------------------------------+
```

## Stack

| Layer | Technology |
| --- | --- |
| Cloud | AWS (Free Tier) -- EC2, S3, IAM, VPC, CloudTrail, CloudWatch |
| SIEM | Splunk Enterprise (trial/free) on EC2 |
| Log sources | CloudTrail (API activity), VPC Flow Logs (network), EC2 Linux auth/syslog (host) |
| Frameworks | MITRE ATT&CK for detection mapping |
| Attack simulation | Nmap scans, SSH brute-force attempts, IAM/security-group misconfigurations |

## Repository layout

```
setup/            step-by-step build guides (AWS env, Splunk, log onboarding)
detections/spl/   one SPL correlation search per detection (Splunk)
scripts/bash/     install & attack-simulation shell scripts
scripts/python/   boto3 audit & log-analysis scripts
investigations/   SOC-style triage write-ups for investigated alerts
screenshots/      dashboard & alert evidence
docs/             architecture notes
```

## Log sources & onboarding

1. **CloudTrail** -- API event trail delivered to S3, ingested into Splunk via the AWS Add-on.
2. **VPC Flow Logs** -- accepted/rejected traffic metadata from the lab VPC, delivered to CloudWatch Logs -> Splunk.
3. **EC2 Linux host logs** -- `auth.log` / `secure`, `syslog` forwarded with Splunk Universal Forwarder.

## Detections & investigations (10+ alerts)

| # | Detection | Log source | MITRE ATT&CK |
| --- | --- | --- | --- |
| 1 | Root account console login | CloudTrail | T1078 -- Valid Accounts |
| 2 | Console login failures spike (password spraying) | CloudTrail | T1110 -- Brute Force |
| 3 | IAM policy / user created or modified | CloudTrail | T1098 -- Account Manipulation |
| 4 | Security group opened to 0.0.0.0/0 | CloudTrail | T1562 -- Impair Defenses |
| 5 | CloudTrail logging stopped/deleted | CloudTrail | T1562.008 -- Disable Cloud Logs |
| 6 | Port scan detected (many rejected ports, one source) | VPC Flow Logs | T1046 -- Network Service Discovery |
| 7 | Traffic to known-bad / unusual IPs | VPC Flow Logs | T1071 -- Application Layer Protocol |
| 8 | SSH brute force (repeated failed logins) | Linux auth.log | T1110.001 -- Password Guessing |
| 9 | Successful SSH login after failure burst | Linux auth.log + correlation | T1078 -- Valid Accounts |
| 10 | New user added / sudoers modified on host | Linux syslog | T1136 -- Create Account |
| 11 | S3 bucket policy made public | CloudTrail | T1530 -- Data from Cloud Storage |

Each alert was triaged with a consistent workflow: **detect -> scope (who/what/where) -> correlate across sources -> assess impact -> document verdict & response**. Sample write-ups are in [`/investigations`](./investigations).

## Dashboards

- **Security Overview** -- auth activity, top talkers, alert trend
- **CloudTrail Watchlist** -- IAM changes, root usage, logging tampering
- **Network Monitor** -- rejected traffic heatmap, scan detection

*(Screenshots in [`/screenshots`](./screenshots))*

## Key skills demonstrated

- SIEM deployment & log onboarding (Splunk, Universal Forwarder, AWS Add-on)
- Detection engineering with SPL correlation searches
- Alert triage & incident investigation methodology
- MITRE ATT&CK mapping
- AWS security services: CloudTrail, VPC Flow Logs, IAM, S3, CloudWatch
- Cost-conscious cloud architecture (built entirely on Free Tier)

## Roadmap

- [ ] Add GuardDuty findings as a 4th log source
- [ ] Automate response with Lambda (auto-revoke open security groups)
- [ ] Rebuild detections in Microsoft Sentinel (KQL) for cross-SIEM depth

## Author

**Kashaf Ali** -- Network & Security Engineer | SOC L1 | CEH (Practical), AWS Certified

[LinkedIn](https://www.linkedin.com/in/47kashaf/) . [Portfolio](https://f0rtysev3n.github.io/portfolio/) . [GitHub](https://github.com/f0rtysev3n)
