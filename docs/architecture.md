# Architecture Notes

## Data flow
1. **CloudTrail** writes API events to S3 (multi-region trail, log validation on).
2. **VPC Flow Logs** stream to CloudWatch Logs group `/siem-lab/vpc-flowlogs`.
3. **EC2 Linux host** forwards auth/syslog via Splunk Universal Forwarder (TCP 9997).
4. **Splunk on EC2** ingests all three (AWS Add-on for 1-2, UF for 3) into `aws`, `network`, `oslogs` indexes.
5. Saved searches in `detections/spl/` run on schedules and raise alerts.

## Design decisions
- **Separate indexes per source** -- clean RBAC, retention, and faster searches.
- **Instance profiles over access keys** -- no long-lived credentials on disk.
- **Free-tier discipline** -- t3.medium for Splunk only; everything else micro; stop instances when idle.

## Known limitations
- Single-instance Splunk (no clustering) -- acceptable for a lab.
- Threat-intel lookup (detection 07) is a static CSV, not a live feed.
