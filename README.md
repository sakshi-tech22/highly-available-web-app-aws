# Highly Available Web Application on AWS

A Cloud and DevOps project demonstrating a cloud-ready web application using Python, Flask, Docker, Nginx, Terraform, and AWS infrastructure configuration.

## Project Overview

This project demonstrates application containerization, local load balancing, failover testing, automated testing, CI, and Infrastructure as Code.

**Project status:** Local application, Docker-based load balancing and failover simulation, automated tests, CI workflow, and Terraform configuration completed. AWS deployment and live infrastructure testing are pending.

## Architecture Diagram

AWS design defined in Terraform (not yet deployed):

```mermaid
flowchart TD
    U[User] -->|HTTP| ALB[Application Load Balancer<br/>public subnets, 2 zones]
    ALB --> ASG[Auto Scaling Group: 2 to 4 EC2 servers<br/>private subnets, 2 zones]
    ASG --> DB[(RDS MySQL Multi-AZ<br/>private subnets)]
    ASG -.->|read password| SM[Secrets Manager]
    ASG -.->|metrics| CW[CloudWatch]
    ASG -.->|outbound internet| NAT[NAT Gateway]
```

Each EC2 server runs Nginx in front of two Flask containers.

## Technology Stack

| Category | Technologies |
|---|---|
| Cloud Platform | AWS |
| Infrastructure as Code | Terraform |
| Application | Python, Flask, Gunicorn |
| Containerization | Docker, Docker Compose |
| Reverse Proxy / Load Balancer | Nginx |
| Networking | AWS VPC, Public and Private Subnets |
| Cloud Load Balancing | Application Load Balancer |
| Compute | EC2, Auto Scaling Group |
| Database | Amazon RDS (MySQL), PyMySQL |
| Storage | Amazon S3 |
| Security | IAM, Security Groups |
| Monitoring | Amazon CloudWatch |
| CI | GitHub Actions |
| Operating System | Amazon Linux, Linux |

## Architecture Components

- **VPC:** Isolated AWS network.
- **Public and Private Subnets:** Separate internet-facing and internal resources across two Availability Zones.
- **Internet Gateway:** Internet connectivity for public resources.
- **NAT Gateway:** Outbound internet access for private subnet resources.
- **Application Load Balancer:** Distributes incoming HTTP traffic across application instances.
- **EC2 Auto Scaling Group:** Configured with a minimum of two instances and CPU-based scaling.
- **Amazon RDS:** Private MySQL database configured for Multi-AZ deployment, encryption, and automated password management through Secrets Manager.
- **Amazon S3:** Encryption, versioning, and public access blocking.
- **IAM:** EC2 management, CloudWatch monitoring, and restricted Secrets Manager access for RDS credentials.
- **CloudWatch:** EC2 system logs and memory and disk monitoring configuration.

## Application Features

- Python Flask web application.
- Gunicorn WSGI server with two worker processes.
- Homepage endpoint (`/`).
- Application health endpoint (`/health`).
- Database health endpoint (`/db-health`).
- MySQL connectivity using PyMySQL.
- Docker-based application containerization.
- Two independent application containers.
- Nginx reverse proxy and load balancing.
- Least-connections load-balancing strategy.
- Dynamic Docker DNS resolution.
- Docker Compose multi-container orchestration.

### Database Health Check

The `/db-health` endpoint checks MySQL connectivity using environment variables:

- `DB_HOST`
- `DB_USER`
- `DB_PASSWORD`
- `DB_NAME`

It returns a successful response when the database connection works and an unavailable response when the connection cannot be established.

The endpoint has been tested locally using mocked database connections. A live Amazon RDS connection is not yet configured.

### Secure Database Credentials

- Amazon RDS manages its master password through AWS Secrets Manager.
- An EC2 IAM role is configured with permission to retrieve only the RDS master secret.
- The EC2 startup script retrieves the database credentials securely from Secrets Manager.
- A protected `.env` file is created automatically on the EC2 instance.
- Docker Compose passes the database environment variables to both application containers.
- The `.env` file is excluded from Git using `.gitignore`.

A live Secrets Manager retrieval and RDS connection have not yet been tested because AWS deployment is pending.

## Local Load Balancing and Failover Testing

Two independent Flask application containers run behind an Nginx reverse proxy.

### Architecture

- `app1` and `app2` run as separate containers.
- Nginx distributes requests using `least_conn`.
- Docker DNS resolution is refreshed every 10 seconds.
- Nginx continues serving requests when one application container is unavailable.

### Tests Performed

| Test | Result |
|---|---|
| Ten sequential health requests across both containers | Passed |
| Twenty concurrent requests across both containers | Passed |
| Stop app1 and send ten requests | All ten succeeded through app2 |
| Restart app1 and send ten requests | Both containers received requests |
| Dynamic DNS configuration validation | Passed |
| Database endpoint without credentials | Correctly returned unavailable |
| Python automated tests | 5 passed |

**Note:** These results demonstrate local Docker-based load balancing and failover. They do not prove deployment-level AWS high availability or multi-Availability Zone resilience.

## Screenshots

### Load balancing: two containers taking turns

![Load balancing test](load-balancing.png)

### Failover: app1 stopped, site still healthy

![Failover test](failover.png)

## CI

GitHub Actions automatically installs dependencies and runs Python tests when changes are pushed to or submitted through pull requests targeting `main`.

AWS deployment automation is not yet configured.

## Infrastructure as Code

Terraform configuration is maintained in the `terraform/` directory.

It defines AWS networking, security, load balancing, compute, database, storage, and monitoring resources.

Terraform formatting and configuration validation have passed locally. AWS deployment has not been performed.

## Run the Application Locally

### Prerequisites

- Python
- Docker Desktop
- Git

### Clone the repository

```bash
git clone https://github.com/sakshi-tech22/highly-available-web-app-aws.git
cd highly-available-web-app-aws
```

### Start the application

```bash
docker compose up -d --build
```

Open:

- Homepage: http://localhost
- Application health: http://localhost/health
- Database health: http://localhost/db-health

The database health endpoint will report unavailable until valid database credentials and a reachable MySQL database are configured.

### Run automated tests

```bash
pip install -r requirements.txt
pytest -v
```

### Stop the application

```bash
docker compose down
```

## Repository Structure

```text
highly-available-web-app-aws/
├── .github/
│   └── workflows/
│       └── tests.yml
├── terraform/
│   ├── main.tf
│   ├── providers.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── .terraform.lock.hcl
├── app.py
├── test_app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── nginx.conf
├── .gitignore
└── README.md
```

## Security Considerations

- Application instances are configured for private subnets.
- Database access is restricted by security groups.
- S3 public access is blocked.
- S3 server-side encryption is configured.
- EC2 management uses an IAM role.
- RDS master password is managed by AWS Secrets Manager.
- EC2 uses an IAM role with restricted access to the RDS secret.
- Database credentials are written to a protected `.env` file during instance initialization.
- Local `.env` files are excluded from Git.
- Database passwords should not be committed to source control.

## Future Improvements

- Deploy and test the infrastructure in AWS.
- Verify AWS load balancing and Auto Scaling.
- Configure secure application-to-RDS connectivity.
- Integrate application storage with S3.
- Configure HTTPS using AWS Certificate Manager.
- Perform infrastructure and security testing.

## Author

**Sakshi**

GitHub: https://github.com/sakshi-tech22
