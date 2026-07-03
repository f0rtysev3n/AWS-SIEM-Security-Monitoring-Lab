#!/usr/bin/env bash
# Generate benign "attack" telemetry to test detections.
# ONLY run against YOUR OWN lab instance. Never point this at systems you do not own.
# Usage: bash simulate_attacks.sh <TARGET_IP>
set -euo pipefail

TARGET="${1:?Usage: simulate_attacks.sh <TARGET_IP>}"

echo "[*] 1/3 Port scan (triggers detection 06 via VPC Flow Log REJECTs)..."
nmap -Pn -p 1-1000 "${TARGET}" || true

echo "[*] 2/3 SSH brute-force noise (triggers detections 08/09)..."
for i in $(seq 1 15); do
  ssh -o StrictHostKeyChecking=no -o ConnectTimeout=3 -o PasswordAuthentication=yes \
      -o PreferredAuthentications=password "baduser${i}@${TARGET}" exit 2>/dev/null || true
done

echo "[*] 3/3 Host account-change noise (run ON the target, triggers detection 10):"
echo "    sudo useradd tempuser-lab && sudo userdel -r tempuser-lab"

echo "[+] Done. Check Splunk alerts in ~5-15 minutes depending on schedules."
