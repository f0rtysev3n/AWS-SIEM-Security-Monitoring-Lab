#!/usr/bin/env python3
"""Create an S3 bucket + multi-region CloudTrail trail and start logging.

Requires: pip install boto3 ; AWS credentials configured (aws configure).
Usage: python3 enable_cloudtrail.py --bucket my-siem-lab-trail-bucket --trail siem-lab-trail
"""
import argparse
import json

import boto3


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--bucket", required=True)
    p.add_argument("--trail", default="siem-lab-trail")
    p.add_argument("--region", default="ap-south-1")
    args = p.parse_args()

    s3 = boto3.client("s3", region_name=args.region)
    ct = boto3.client("cloudtrail", region_name=args.region)
    account_id = boto3.client("sts").get_caller_identity()["Account"]

    print(f"[*] Creating bucket {args.bucket}...")
    kwargs = {"Bucket": args.bucket}
    if args.region != "us-east-1":
        kwargs["CreateBucketConfiguration"] = {"LocationConstraint": args.region}
    s3.create_bucket(**kwargs)

    policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Sid": "AWSCloudTrailAclCheck",
                "Effect": "Allow",
                "Principal": {"Service": "cloudtrail.amazonaws.com"},
                "Action": "s3:GetBucketAcl",
                "Resource": f"arn:aws:s3:::{args.bucket}",
            },
            {
                "Sid": "AWSCloudTrailWrite",
                "Effect": "Allow",
                "Principal": {"Service": "cloudtrail.amazonaws.com"},
                "Action": "s3:PutObject",
                "Resource": f"arn:aws:s3:::{args.bucket}/AWSLogs/{account_id}/*",
                "Condition": {"StringEquals": {"s3:x-amz-acl": "bucket-owner-full-control"}},
            },
        ],
    }
    s3.put_bucket_policy(Bucket=args.bucket, Policy=json.dumps(policy))

    print(f"[*] Creating trail {args.trail}...")
    ct.create_trail(
        Name=args.trail,
        S3BucketName=args.bucket,
        IsMultiRegionTrail=True,
        EnableLogFileValidation=True,
    )
    ct.start_logging(Name=args.trail)
    print("[+] CloudTrail is logging. Onboard the bucket into Splunk (setup/03).")


if __name__ == "__main__":
    main()
