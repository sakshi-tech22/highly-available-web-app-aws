# Highly Available Web Application on AWS

A Cloud and DevOps project focused on designing and automating the infrastructure for a highly available web application using AWS, Terraform, Docker, and CI/CD.

## Project Overview

This project demonstrates how to build a cloud-ready web application with automated infrastructure provisioning, containerization, load balancing, auto scaling, monitoring, and security configurations.

**Project status:** Local application, automated tests, CI workflow, and Terraform infrastructure configuration completed. AWS deployment and live infrastructure testing are pending.

## Technology Stack

| Category | Technologies |
|---|---|
| Cloud Platform | AWS |
| Infrastructure as Code | Terraform |
| Application | Python, Flask, Gunicorn |
| Containerization | Docker, Docker Compose |
| Web Server / Reverse Proxy | Nginx |
| Networking | AWS VPC, Public and Private Subnets |
| Load Balancing | Application Load Balancer |
| Compute | EC2, Auto Scaling Group |
| Database | Amazon RDS (MySQL) |
| Storage | Amazon S3 |
| Security | IAM, Security Groups |
| Monitoring | Amazon CloudWatch |
| CI/CD | GitHub Actions |
| Operating System | Amazon Linux, Linux |

## Architecture Components

- **VPC:** Provides an isolated AWS network.
- **Public and Private Subnets:** Separate internet-facing and internal resources across two Availability Zones.
- **Internet Gateway:** Provides internet connectivity to public resources.
- **NAT Gateway:** Allows private subnet resources to access the internet for outbound traffic.
- **Application Load Balancer:** Distributes incoming HTTP traffic across application instances.
- **EC2 Auto Scaling Group:** Maintains a minimum of two instances and supports scaling based on CPU utilization.
- **Amazon RDS:** Configured as a private MySQL database.
- **Amazon S3:** Configured with encryption, versioning, and public access blocking.
- **IAM:** Provides permissions for EC2 management and monitoring.
- **CloudWatch:** Configured for EC2 system logs and memory and disk metrics.

## Application Features

- Python Flask web application.
- Gunicorn production WSGI server with two worker processes.
- Health-check endpoint at `/health`.
- Docker-based application containerization.
- Nginx reverse proxy.
- Docker Compose for local multi-container setup.
- Automated application tests using pytest.

## CI/CD

GitHub Actions provides continuous integration (CI) by automatically installing project dependencies and running Python application tests whenever changes are pushed to or submitted through pull requests targeting the `main` branch.

The application deployment to AWS is not yet automated.

## Infrastructure as Code

Terraform configuration is maintained in the `terraform/` directory.

The configuration defines the AWS networking, security, load balancing, compute, database, storage, and monitoring resources.

Terraform formatting and configuration validation have been performed locally.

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

### Run using Docker Compose

```bash
docker compose up -d --build
```

Open the application:

- Homepage: `http://localhost`
- Health check: `http://localhost/health`

### Run automated tests

```bash
pip install -r requirements.txt
pytest -v
```

### Stop the local application

```bash
docker compose down
```

## Repository Structure

```text
highly-available-web-app-aws/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── terraform/
│   ├── main.tf
│   ├── providers.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── .terraform.lock.hcl
│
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

- Application instances are placed in private subnets.
- Database access is restricted to the application security group.
- SSH ingress is not enabled in the web security group.
- S3 public access is blocked.
- S3 server-side encryption is configured.
- EC2 management permissions use an IAM role.
- Database master password management is delegated to AWS Secrets Manager.

## Future Improvements

- Deploy and test the infrastructure in AWS.
- Verify load balancing and automatic scaling.
- Integrate the application with Amazon RDS.
- Integrate application storage with Amazon S3.
- Configure HTTPS using AWS Certificate Manager and a domain.
- Perform infrastructure and security testing.

## Author

**Sakshi**

GitHub: https://github.com/sakshi-tech22
## Local Multi-Instance Load Balancing and Failover Testing

To demonstrate application availability locally, the application was
configured with two independent Docker containers behind an Nginx
reverse proxy.

### Architecture

- Two application instances (`app1` and `app2`) run independently.
- Nginx acts as a reverse proxy and load balancer.
- Nginx uses the `least_conn` load-balancing method.
- Both application instances are accessible through Nginx on port 80.

### Testing Performed

- Verified that requests reached both application instances.
- Sent 20 concurrent requests and observed responses from both instances.
- Stopped `app1` and verified that `app2` continued serving requests.
- Restarted `app1` and verified that both instances served requests again.
- Validated the Docker Compose configuration.
- Confirmed that all Python application tests passed.

**Note:** This is a local Docker-based high-availability simulation.
It does not represent a deployed AWS environment. AWS infrastructure
deployment and real multi-Availability Zone testing remain pending.