# Detections

One file per detection, written in **SPL (Splunk Search Processing Language)** under `spl/`.

Each file has a comment header: what it detects, log source, MITRE ATT&CK mapping, and alert trigger condition. Load a search in Splunk, verify results, then **Save As -> Alert** (scheduled, e.g. every 15 minutes).

| File | Detection | ATT&CK |
| --- | --- | --- |
| 01-root-console-login.spl | Root console login | T1078 |
| 02-console-login-failures-spike.spl | Password spraying | T1110 |
| 03-iam-changes.spl | IAM manipulation | T1098 |
| 04-security-group-open-world.spl | SG open to world | T1562 |
| 05-cloudtrail-tampering.spl | Logging disabled | T1562.008 |
| 06-port-scan-flowlogs.spl | Port scan | T1046 |
| 07-suspicious-destinations.spl | Known-bad IP traffic | T1071 |
| 08-ssh-brute-force.spl | SSH brute force | T1110.001 |
| 09-success-after-failures.spl | Login after failure burst | T1078 |
| 10-new-user-or-sudoers.spl | New user / sudoers change | T1136 |
| 11-s3-bucket-made-public.spl | S3 made public | T1530 |
