output "load_balancer_dns" {
  description = "DNS name of the Application Load Balancer"
  value       = aws_lb.web.dns_name
}

output "s3_bucket_name" {
  description = "Name of the application S3 bucket"
  value       = aws_s3_bucket.app_storage.bucket
}

output "rds_endpoint" {
  description = "Endpoint of the MySQL RDS database"
  value       = aws_db_instance.main.endpoint
}