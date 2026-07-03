#!/usr/bin/env python3
"""Offline port-scan detector for exported VPC Flow Logs (space-separated v2 format).

Mirrors detection 06 outside the SIEM -- useful for spot-checks and interviews.
Usage: python3 detect_port_scan_flowlogs.py flowlog_export.txt [--threshold 20]
"""
import argparse
from collections import defaultdict

# default v2 fields: version account-id interface-id srcaddr dstaddr srcport dstport
#                    protocol packets bytes start end action log-status
SRC, DST, DSTPORT, ACTION = 3, 4, 6, 12


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("logfile")
    p.add_argument("--threshold", type=int, default=20,
                   help="distinct rejected ports from one source to flag as a scan")
    args = p.parse_args()

    rejected_ports = defaultdict(set)
    with open(args.logfile) as f:
        for line in f:
            parts = line.split()
            if len(parts) < 14 or parts[ACTION] != "REJECT":
                continue
            rejected_ports[(parts[SRC], parts[DST])].add(parts[DSTPORT])

    scans = {k: v for k, v in rejected_ports.items() if len(v) >= args.threshold}
    if not scans:
        print("[+] No port-scan patterns above threshold.")
        return
    print(f"[!] {len(scans)} likely scan source(s):")
    for (src, dst), ports in sorted(scans.items(), key=lambda kv: -len(kv[1])):
        print(f"    {src} -> {dst}: {len(ports)} distinct rejected ports")


if __name__ == "__main__":
    main()
