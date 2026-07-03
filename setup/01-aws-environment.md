# 01 -- AWS Environment Setup

Goal: a small, Free-Tier-friendly lab VPC with logging enabled.

## 1. VPC & networking
- Create a VPC `siem-lab-vpc` (e.g. `10.0.0.0/16`) with one public subnet.
- Internet Gateway + route table for the public subnet.
- Security groups: `sg-splunk` (TCP 8000 web UI + 9997 forwarder input, restricted to YOUR IP), `sg-target` (SSH 22 from your IP only).

## 2. EC2 instances
| Instance | Purpose | Size |
| --- | --- | --- |
| `splunk-siem` | Splunk Enterprise indexer/search head | t3.medium (t2.micro is too small for Splunk) |
| `target-linux` | Log source / attack target | t2.micro |

## 3. CloudTrail
- Create a trail `siem-lab-trail`, all regions, delivering to a dedicated S3 bucket.
- Enable log file validation.
- (Optional) also deliver to CloudWatch Logs.
- Or run `scripts/python/enable_cloudtrail.py`.

## 4. VPC Flow Logs
- On `siem-lab-vpc`: create a Flow Log, filter **ALL**, destination CloudWatch Logs group `/siem-lab/vpc-flowlogs`.
- IAM role with `logs:CreateLogStream` + `logs:PutLogEvents`.

## 5. IAM (least privilege)
- `splunk-ingest-role`: read-only access to the CloudTrail S3 bucket + CloudWatch Logs (used by the Splunk AWS Add-on).
- No long-lived access keys on instances -- use instance profiles.

> Cost note: stop instances when not in use; CloudTrail management events + Flow Logs on a tiny VPC stay within pennies.
