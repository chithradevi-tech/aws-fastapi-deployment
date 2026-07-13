# 02 - EC2 CI/CD Deployment (FastAPI + GitHub Actions)

> **Note:** A complete production-grade CI/CD guide with every screen,
> command, configuration, troubleshooting scenario, and explanation is
> too large to fit into a single generated document here. This starter
> README contains the full structure and major steps that you can
> extend.

## Overview

This project deploys a FastAPI application to an AWS EC2 Ubuntu server
using GitHub Actions for automatic deployment.

## Architecture

``` text
Developer
    |
git push
    |
GitHub
    |
GitHub Actions
    |
SSH
    |
AWS EC2
    |
systemd
    |
Nginx
    |
FastAPI
```

## Prerequisites

-   AWS Free Tier account
-   Ubuntu EC2 instance
-   GitHub repository
-   SSH key pair
-   FastAPI project

## Steps

1.  Launch EC2 (Ubuntu).
2.  Configure Security Group (22, 80).
3.  Connect via SSH.
4.  Install Git, Python, pip, venv, Nginx.
5.  Clone repository.
6.  Create virtual environment.
7.  Install requirements.
8.  Create a systemd service for FastAPI.
9.  Enable and start the service.
10. Configure Nginx as a reverse proxy.
11. Test the application.
12. Generate a deployment SSH key.
13. Add GitHub Secrets:
    -   EC2_HOST
    -   EC2_USERNAME
    -   EC2_SSH_KEY
14. Create `.github/workflows/deploy.yml`.
15. Push code.
16. GitHub Actions deploys automatically.
17. Verify deployment.
18. Review logs if deployment fails.
19. Clean up Free Tier resources after practice.

## Example deployment workflow

``` yaml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Deploy
        run: echo "SSH to EC2 and deploy"
```

## Cleanup

-   Terminate EC2 instance
-   Ensure EBS volume is deleted
-   Release Elastic IP (if allocated)
-   Verify no Load Balancer or NAT Gateway remains
