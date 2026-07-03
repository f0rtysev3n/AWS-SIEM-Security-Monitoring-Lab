# 03 -- Log Onboarding

## Indexes
Create three indexes to keep sources separated:
- `aws` -- CloudTrail
- `network` -- VPC Flow Logs
- `oslogs` -- Linux host logs

## 1. CloudTrail -> Splunk
- Splunk Add-on for AWS -> new input -> **Generic S3** (or SQS-based S3 for production-style setup).
- Bucket: your CloudTrail bucket. Sourcetype: `aws:cloudtrail`. Index: `aws`.

## 2. VPC Flow Logs -> Splunk
- Add-on input -> **CloudWatch Logs**, log group `/siem-lab/vpc-flowlogs`.
- Sourcetype: `aws:cloudwatchlogs:vpcflow`. Index: `network`.

## 3. Linux host logs -> Splunk
- Universal Forwarder `inputs.conf` monitors (done by the install script):
  - `/var/log/secure` or `/var/log/auth.log` -> sourcetype `linux_secure`, index `oslogs`
  - `/var/log/messages` or `/var/log/syslog` -> sourcetype `syslog`, index `oslogs`

## Sanity checks
```
index=aws sourcetype=aws:cloudtrail | head 5
index=network sourcetype=aws:cloudwatchlogs:vpcflow | head 5
index=oslogs | stats count by sourcetype
```

Then load the searches in `detections/spl/` and save each as an **alert** (scheduled, e.g. every 15 min).
