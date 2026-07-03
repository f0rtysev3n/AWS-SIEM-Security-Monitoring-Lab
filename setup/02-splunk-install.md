# 02 -- Splunk Installation

## Indexer / search head (on `splunk-siem` EC2)
Run `scripts/bash/install_splunk.sh` (or follow manually):
1. Download Splunk Enterprise RPM (free trial -> free license, 500 MB/day).
2. Install, accept license, set admin password.
3. Enable boot-start, open web UI on `http://<ec2-public-ip>:8000`.
4. Enable a receiving input on TCP **9997** (Settings -> Forwarding and receiving).
5. Install the **Splunk Add-on for AWS** (for CloudTrail/CloudWatch ingestion).

## Universal Forwarder (on `target-linux` EC2)
Run `scripts/bash/install_universal_forwarder.sh`:
1. Install the UF RPM.
2. Point output to the indexer: `<splunk-private-ip>:9997`.
3. Add monitors for `/var/log/secure` (Amazon Linux) or `/var/log/auth.log` (Ubuntu) and `/var/log/messages` / `/var/log/syslog`.

## Verify
- On the indexer: `index=* | stats count by host, sourcetype` -- you should see the forwarder host within ~1 minute.
