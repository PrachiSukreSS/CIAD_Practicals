# Practical 9: Cloud storage and managed database services

## Aim

Explore object storage and a managed relational database through a cloud
provider. This lab uses AWS S3 and Amazon RDS as examples. It creates real
provider resources, so use an approved student account, check the current
pricing/free-tier terms, and delete resources after the demonstration.

## Requirements

- An AWS account with permission to create S3 buckets and RDS databases.
- A modern browser. The console procedure is the same on Windows and Ubuntu.
- Never make the bucket public or share access keys.

## Procedure (Windows and Ubuntu)

1. Sign in to the AWS Management Console and select the region assigned by
   your instructor.
2. Open **S3 > Create bucket**. Enter a globally unique bucket name, keep
   **Block all public access** enabled, and create the bucket.
3. Open the bucket, select **Upload**, and upload a small text file. Inspect
   its object properties and storage class.
4. Open **RDS > Databases > Create database**. Choose a database engine such as
   MySQL, use the classroom/free-tier template if available, provide a unique
   DB identifier and a strong password, and keep public access disabled.
5. Create the database and wait for its status to become **Available**. Record
   the engine, region, endpoint, port, allocated storage, and network/security
   settings. Do not put the database password in this README or source control.
6. In RDS, inspect the database's connectivity and monitoring tabs. A private
   database is not reachable directly from your laptop; use the approved
   classroom network or a bastion if you need to connect.

The same browser-based steps apply to Windows and Ubuntu. No local program or
cloud CLI is needed to explore the console and settings.

## Cleanup (important)

Delete the RDS database first and select **Do not create a final snapshot**
only if you are certain the lab data is disposable and your instructor permits
it. Then empty and delete the S3 bucket. Confirm the resources are deleted in
the selected region to avoid ongoing charges.

## Optional local storage/database exercise

If no cloud account is available, this local exercise demonstrates file and
database persistence only; it is **not** a managed cloud service:

**Windows PowerShell**

```powershell
py -3 .\storage_demo.py
```

**Ubuntu**

```bash
python3 storage_demo.py
```

The script creates `lab-data/sample.txt` and `lab.db` in this folder. Delete
those two generated items when you no longer need them.
