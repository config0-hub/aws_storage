variable "db_name" {
  description = "The database a grant targets; DocumentDB creates it on first write. Output only."
  type        = string
  default     = "app"
}

variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "us-east-1"
}

variable "docdb_name" {
  description = "DocumentDB cluster identifier"
  type        = string
  default     = "test-docdb"
}

variable "db_subnet_name" {
  description = "The name of the DocumentDB subnet group"
  type        = string
  default     = "db_subnet_name"
}

# not sensitive: the cluster's master_username is an output
variable "master_username" {
  description = "Username for the master DB user"
  type        = string
}

variable "security_group_ids" {
  description = "List of VPC security group IDs to associate with the DocumentDB cluster"
  type        = list(string)
}

variable "subnet_ids" {
  description = "List of subnet IDs to include in the DocumentDB subnet group"
  type        = list(string)
}

variable "engine_version" {
  description = "The DocumentDB engine version; IAM authentication needs 5.0"
  type        = string
  default     = "5.0.2"
}

variable "instance_class" {
  description = "Instance class for the single DocumentDB instance"
  type        = string
  default     = "db.t3.medium"
}

variable "port" {
  description = "The port on which the cluster accepts connections"
  type        = number
  default     = 27017
}

variable "storage_encrypted" {
  description = "Specifies whether the cluster is encrypted at rest"
  type        = bool
  default     = true
}

variable "skip_final_snapshot" {
  description = "Set to false to take a final snapshot before deleting the cluster."
  type        = bool
  default     = true
}

variable "deletion_protection" {
  description = "Whether the DocumentDB cluster refuses to be deleted"
  type        = bool
  default     = false
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
