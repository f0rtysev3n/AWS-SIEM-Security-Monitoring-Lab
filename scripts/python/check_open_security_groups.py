#!/usr/bin/env python3
"""Audit script: list security group rules open to the world (0.0.0.0/0 or ::/0).

Maps to detection 04 -- run periodically or after any CloudTrail SG-change alert.
Requires: pip install boto3
Usage: python3 check_open_security_groups.py [--region ap-south-1]
"""
import argparse

import boto3


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--region", default="ap-south-1")
    args = p.parse_args()

    ec2 = boto3.client("ec2", region_name=args.region)
    findings = []
    for sg in ec2.describe_security_groups()["SecurityGroups"]:
        for rule in sg.get("IpPermissions", []):
            open_v4 = any(r.get("CidrIp") == "0.0.0.0/0" for r in rule.get("IpRanges", []))
            open_v6 = any(r.get("CidrIpv6") == "::/0" for r in rule.get("Ipv6Ranges", []))
            if open_v4 or open_v6:
                port = rule.get("FromPort", "ALL")
                findings.append((sg["GroupId"], sg["GroupName"], rule.get("IpProtocol", "-1"), port))

    if not findings:
        print("[+] No world-open ingress rules found.")
        return
    print(f"[!] {len(findings)} world-open ingress rule(s):")
    for gid, name, proto, port in findings:
        print(f"    {gid}  {name:<25} proto={proto} port={port}")


if __name__ == "__main__":
    main()
