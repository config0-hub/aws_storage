variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "us-west-1"
}

variable "volume_id" {
  description = "ID of the EBS volume to attach to the instance"
  type        = string
}

variable "device_name" {
  description = "Device name requested in the EC2 volume attachment"
  type        = string
  default     = "/dev/xvdc"
}

variable "instance_id" {
  description = "ID of the EC2 instance in the same Availability Zone as the volume"
  type        = string
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
