output "availability_zone" {
  description = "Availability Zone of the EBS volume and any EC2 instance that attaches it"
  value       = var.availability_zone
}

output "arn" {
  description = "The ARN of the created EBS volume"
  value       = aws_ebs_volume.data-vol.arn
}

output "volume_id" {
  description = "EBS volume ID to use for an EC2 attachment"
  value       = aws_ebs_volume.data-vol.id
}
