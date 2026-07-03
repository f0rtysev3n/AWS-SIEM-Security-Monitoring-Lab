#!/usr/bin/env bash
# Install Splunk Enterprise on the SIEM EC2 instance (Amazon Linux 2023 / RHEL-family).
# Usage: sudo bash install_splunk.sh
set -euo pipefail

SPLUNK_VERSION="9.2.1"   # check splunk.com/download for the current version + build hash
SPLUNK_RPM_URL="https://download.splunk.com/products/splunk/releases/${SPLUNK_VERSION}/linux/splunk-${SPLUNK_VERSION}-<BUILD_HASH>-linux-x86_64.rpm"

echo "[*] Downloading Splunk Enterprise ${SPLUNK_VERSION}..."
cd /tmp
curl -fLo splunk.rpm "${SPLUNK_RPM_URL}"

echo "[*] Installing..."
rpm -ivh splunk.rpm

echo "[*] First-time start (accepts license, prompts for admin password)..."
/opt/splunk/bin/splunk start --accept-license --answer-yes

echo "[*] Enabling boot-start..."
/opt/splunk/bin/splunk enable boot-start

echo "[*] Opening receiving port 9997 for forwarders..."
/opt/splunk/bin/splunk enable listen 9997 -auth admin:CHANGE_ME

echo "[+] Done. Web UI: http://<this-instance-ip>:8000"
echo "    Next: install the Splunk Add-on for AWS and follow setup/03-log-onboarding.md"
