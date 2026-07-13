
Here's a complete README you can save as `README.md`. It covers the entire manual EC2 deployment process we followed without skipping the important steps.

# FastAPI Deployment on AWS EC2 (Manual Deployment - No CI/CD)

## Overview

This project demonstrates how to deploy a simple FastAPI application on an AWS EC2 Ubuntu instance using the AWS Free Tier.

**Deployment Type:** Manual (No CI/CD)

**Operating System (Local):** Windows 10/11

**Server OS:** Ubuntu

---

# Architecture

```text
Windows PC
      │
      │ Develop FastAPI
      ▼
GitHub Repository
      │
      ▼
AWS EC2 (Ubuntu)
      │
      ▼
Uvicorn
      │
      ▼
Browser
```

---

# Prerequisites

* AWS Account (Free Tier)
* GitHub Account
* Git Installed
* Python Installed
* VS Code
* Windows Terminal / PowerShell

---

# Project Structure

```text
aws-fastapi-deployment/
└── 01-ec2-manual/
    └── fastapi-ec2-demo/
        ├── app/
        │   └── main.py
        ├── requirements.txt
        ├── .gitignore
        └── README.md
```

---

# Step 1 - Create Project

```bash
mkdir fastapi-ec2-demo
cd fastapi-ec2-demo
```

Open VS Code

```bash
code .
```

---

# Step 2 - Create Virtual Environment

```bash
python -m venv venv
```

Activate

Command Prompt

```bash
venv\Scripts\activate
```

PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

---

# Step 3 - Install FastAPI

```bash
pip install fastapi uvicorn
```

Save dependencies

```bash
pip freeze > requirements.txt
```

---

# Step 4 - Create FastAPI Application

Create folder

```text
app/
```

Create

```text
app/main.py
```

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Hello AWS EC2!"
    }
```

---

# Step 5 - Run Locally

```bash
uvicorn app.main:app --reload
```

Open

```
http://127.0.0.1:8000
```

Swagger

```
http://127.0.0.1:8000/docs
```

---

# Step 6 - Git

Initialize

```bash
git init
```

Create `.gitignore`

```text
venv/
__pycache__/
```

Commit

```bash
git add .
git commit -m "Initial FastAPI app"
```

---

# Step 7 - Push to GitHub

Create repository

```
aws-fastapi-deployment
```

Push

```bash
git remote add origin https://github.com/<username>/aws-fastapi-deployment.git

git branch -M main

git push -u origin main
```

---

# Step 8 - Launch EC2 Instance

AWS Console

```
EC2
```

Click

```
Launch Instance
```

### Name

```
fastapi-demo
```

### AMI

Ubuntu LTS

### Instance Type

Choose a **Free Tier eligible** instance (for example, `t3.micro` if marked as free tier in your account).

---

# Step 9 - Create Key Pair

Click

```
Create new key pair
```

Settings

```
Name : fastapi-ec2-key

Key Type : RSA

Format : .pem
```

Download

```
fastapi-ec2-key.pem
```

Store it safely.

Example

```
C:\Users\<YourName>\Downloads\
```

---

# Step 10 - Create Security Group

Create a new security group.

Inbound Rules

| Type       | Port | Source   |
| ---------- | ---- | -------- |
| SSH        | 22   | My IP    |
| HTTP       | 80   | Anywhere |
| Custom TCP | 8000 | Anywhere |

Outbound Rules

```
Allow All Traffic
```

Launch the EC2 instance.

---

# Step 11 - Connect to EC2 from Windows

Open Windows Terminal or PowerShell.

Example

```powershell
ssh -i "C:\Users\<YourName>\Downloads\fastapi-ec2-key.pem" ubuntu@<EC2_PUBLIC_IP>
```

If prompted

```
Are you sure you want to continue connecting?
```

Type

```
yes
```

Successful login

```text
Welcome to Ubuntu

ubuntu@ip-xxx-xxx-xxx:~$
```

---

# Step 12 - Update Ubuntu

```bash
sudo apt update

sudo apt upgrade -y
```

---

# Step 13 - Install Required Packages

```bash
sudo apt install git python3-pip python3-venv -y
```

Verify

```bash
git --version

python3 --version

pip3 --version
```

---

# Step 14 - Clone Repository

```bash
git clone https://github.com/<username>/aws-fastapi-deployment.git
```

---

# Step 15 - Go to Project

```bash
cd aws-fastapi-deployment

cd 01-ec2-manual

cd fastapi-ec2-demo
```

Verify

```bash
ls
```

---

# Step 16 - Create Virtual Environment on EC2

```bash
python3 -m venv venv
```

Activate

```bash
source venv/bin/activate
```

---

# Step 17 - Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Step 18 - Run FastAPI

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

---

# Step 19 - Test Application

Open browser

```
http://<EC2_PUBLIC_IP>:8000
```

Swagger

```
http://<EC2_PUBLIC_IP>:8000/docs
```

---

# Updating the Application (Manual Deployment)

Whenever code changes are made locally:

### Local Windows

```bash
git add .

git commit -m "Updated API"

git push
```

### EC2

Connect

```bash
ssh -i "C:\Users\<YourName>\Downloads\fastapi-ec2-key.pem" ubuntu@<EC2_PUBLIC_IP>
```

Go to project

```bash
cd aws-fastapi-deployment/01-ec2-manual/fastapi-ec2-demo
```

Activate environment

```bash
source venv/bin/activate
```

Pull latest code

```bash
git pull origin main
```

If `requirements.txt` changed

```bash
pip install -r requirements.txt
```

Restart application

Press

```
Ctrl + C
```

Run again

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

---

# Cleanup (AWS Free Tier)

After practice

Terminate EC2 instance

```
EC2
→ Instances
→ Select Instance
→ Instance State
→ Terminate
```

Verify

* EC2 instance is terminated.
* EBS volume is deleted.
* No Elastic IP is allocated.
* No Load Balancer exists.
* No NAT Gateway exists.

> Note: A terminated EC2 instance may continue to appear in the EC2 console for a while (typically around an hour, sometimes longer). This is normal and does not mean it is still running.

---

# Current Deployment Status

* ✅ Local FastAPI Development
* ✅ Git Version Control
* ✅ GitHub Repository
* ✅ AWS EC2 Deployment
* ✅ Ubuntu Server Setup
* ✅ Manual Deployment

---

<img width="1657" height="853" alt="Image" src="https://github.com/user-attachments/assets/22977a09-3c6f-4d3f-9a58-80e4b5f3a544" />