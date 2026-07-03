#!/usr/bin/env bash
# Install Splunk Universal Forwarder on the target Linux host and forward auth/syslog.
# Usage: sudo bash install_universal_forwarder.sh <INDEXER_PRIVATE_IP>
set -euo pipefail

INDEXER_IP="${1:?Usage: install_universal_forwarder.sh <INDEXER_PRIVATE_IP>}"
UF_VERSION="9.2.1"  # match your indexer major version

echo "[*] Downloading Universal Forwarder..."
cd /tmp
curl -fLo splunkuf.rpm "https://download.splunk.com/products/universalforwarder/releases/${UF_VERSION}/linux/splunkforwarder-${UF_VERSION}-<BUILD_HASH>-linux-x86_64.rpm"
rpm -ivh splunkuf.rpm

/opt/splunkforwarder/bin/splunk start --accept-license --answer-yes
/opt/splunkforwarder/bin/splunk enable boot-start

echo "[*] Pointing forwarder at indexer ${INDEXER_IP}:9997..."
/opt/splunkforwarder/bin/splunk add forward-server "${INDEXER_IP}:9997" -auth admin:CHANGE_ME

echo "[*] Adding log monitors..."
# Amazon Linux / RHEL auth log; use /var/log/auth.log on Ubuntu/Debian
/opt/splunkforwarder/bin/splunk add monitor /var/log/secure   -index oslogs -sourcetype linux_secure -auth admin:CHANGE_ME || true
/opt/splunkforwarder/bin/splunk add monitor /var/log/auth.log -index oslogs -sourcetype linux_secure -auth admin:CHANGE_ME || true
/opt/splunkforwarder/bin/splunk add monitor /var/log/messages -index oslogs -sourcetype syslog       -auth admin:CHANGE_ME || true
/opt/splunkforwarder/bin/splunk add monitor /var/log/syslog   -index oslogs -sourcetype syslog       -auth admin:CHANGE_ME || true

/opt/splunkforwarder/bin/splunk restart
echo "[+] Done. Verify on the indexer: index=oslogs | stats count by host, sourcetype"
