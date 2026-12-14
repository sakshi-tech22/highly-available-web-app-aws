# Highly Available Web Application on AWS

A Cloud and DevOps project demonstrating a cloud-ready web application using Python, Flask, Docker, Nginx, Terraform, and AWS infrastructure configuration.

## Project Overview

This project demonstrates application containerization, local load balancing, failover testing, automated testing, CI, and Infrastructure as Code.

**Project status:** Completed. The infrastructure was deployed to AWS with Terraform (Sydney region), tested for load balancing, database connectivity and failover, and then destroyed to avoid ongoing cost. Local Docker testing, automated tests, and CI are also in place.

## Architecture Diagram

AWS architecture defined in Terraform. It was deployed and tested in AWS (ap-southeast-2, Sydney), then destroyed:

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

The endpoint is covered by automated tests with mocked database connections, and it was also tested against a live Amazon RDS database on AWS, where it returned `connected`.

### Secure Database Credentials

- Amazon RDS manages its master password through AWS Secrets Manager.
- An EC2 IAM role is configured with permission to retrieve only the RDS master secret.
- The EC2 startup script retrieves the database credentials securely from Secrets Manager.
- A protected `.env` file is created automatically on the EC2 instance.
- Docker Compose passes the database environment variables to both application containers.
- The `.env` file is excluded from Git using `.gitignore`.

On AWS, the EC2 instances retrieved the credentials from Secrets Manager and connected to the private RDS database successfully.

## AWS Deployment and Testing

The Terraform configuration was applied to an AWS account in the **ap-southeast-2 (Sydney)** region. The AWS account used for this test only allowed access in that region (the other regions tried were denied), so the configuration uses Sydney Availability Zones (`ap-southeast-2a` and `ap-southeast-2b`).

Two EC2 instances (one per Availability Zone) ran behind an Application Load Balancer, each running Nginx and two Flask containers. After testing, all resources were removed with `terraform destroy`, and `terraform state list` returned no resources.

| Test | Result |
|---|---|
| Open the site through the load balancer DNS name | Homepage served |
| `/db-health` through the load balancer | `{"database":"connected"}` (credentials from Secrets Manager, private RDS) |
| Ten requests through the load balancer | Responses from four different containers across both servers |
| Terminate one EC2 instance during requests | One 504 error for about 11 seconds, then all requests succeeded from the remaining server |
| Auto Scaling replacement | A new instance launched automatically and began serving traffic; four containers answered again |

**Observation:** failover was not instant. One request returned `504 Gateway Time-out` before the load balancer stopped sending traffic to the terminated server.

### AWS screenshots

**Homepage through the load balancer**

![AWS homepage](aws-homepage.png)

**Database connected**

![AWS database health](aws-db-health.png)

**Load balancing across four containers**

![AWS load balancing](aws-load-balancing.png)

**Two instances running, one in each Availability Zone**

![AWS instances before failover](aws-instances-before.png)

**Failover: one 504, then requests succeed from the remaining server**

![AWS failover test](aws-failover.png)

**Auto Scaling launched a replacement instance**

![AWS replacement instance](aws-instance-replaced.png)

**Recovery: four containers answering again**

![AWS recovery](aws-recovery.png)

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

**Note:** These results are from the local Docker setup. The AWS results are in the section above.

## Local Screenshots

### Load balancing: two containers taking turns

![Load balancing test](load-balancing.png)

### Failover: app1 stopped, site still healthy

![Failover test](failover.png)

## CI

GitHub Actions runs on pushes and pull requests targeting `main`. It runs the Python tests, builds the Docker image, and validates the Terraform configuration.

AWS deployment is done manually with Terraform and is not automated in CI.

## Infrastructure as Code

Terraform configuration is maintained in the `terraform/` directory.

It defines AWS networking, security, load balancing, compute, database, storage, and monitoring resources.

The configuration passed `terraform validate` and CI checks, was applied to AWS with `terraform apply` (34 planned resources), and was then removed with `terraform destroy`.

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
├── README.md
└── *.png                 (test screenshots used in this README)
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

- Configure HTTPS using AWS Certificate Manager.
- Reduce failover time with tighter load balancer health check settings.
- Use one NAT Gateway per Availability Zone for outbound-access resilience.
- Fetch database credentials at runtime so password rotation does not break running instances.
- Integrate application storage with S3.
- Add CloudWatch alarms and dashboards.
- Automate deployment through the CI pipeline.
- Perform security testing.

## Author

**Sakshi**

GitHub: https://github.com/sakshi-tech22
