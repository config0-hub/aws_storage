variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
}

variable "availability_zone" {
  description = "Availability Zone of the EBS volume and any EC2 instance that attaches it"
  type        = string
}

variable "volume_size" {
  description = "The size of the EBS volume in GiB"
  type        = number
  default     = 10
}

variable "volume_name" {
  description = "Name tag for the encrypted EBS volume"
  type        = string
  default     = "data"
}

variable "volume_type" {
  description = "EBS volume type, such as gp2 or gp3. This module does not set the IOPS required to create io1 or io2 volumes."
  type        = string
  default     = "gp2"
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
