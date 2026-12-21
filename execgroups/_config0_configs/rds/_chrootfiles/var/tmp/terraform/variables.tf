variable "db_name" {
  description = "The name of the database to create when the DB instance is created"
  type        = string
  default     = "test"
}

variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "us-east-1"
}

variable "rds_name" {
  description = "The name of the RDS instance"
  type        = string
  default     = "test-rds"
}

variable "db_subnet_name" {
  description = "The name of the DB subnet group"
  type        = string
  default     = "db_subnet_name"
}

variable "rds_master_username" {
  description = "Username for the master DB user"
  type        = string
  default     = "admin101"
  sensitive   = true
}

variable "security_group_ids" {
  description = "List of VPC security group IDs to associate with the RDS instance"
  type        = list(string)
}

variable "subnet_ids" {
  description = "List of subnet IDs to include in the DB subnet group"
  type        = list(string)
}

variable "allocated_storage" {
  description = "Storage allocated to the DB instance in GiB"
  type        = number
  default     = 10
}

variable "engine" {
  description = "The database engine to use for the RDS instance"
  type        = string
  default     = "mysql"
}

variable "engine_version" {
  description = "The version of the database engine to use"
  type        = string
  default     = "9.7"
}

variable "instance_class" {
  description = "RDS DB instance class"
  type        = string
  default     = "db.t3.micro"
}

variable "multi_az" {
  description = "Specifies if the RDS instance is multi-AZ"
  type        = bool
  default     = false
}

variable "storage_encrypted" {
  description = "Specifies whether the DB instance is encrypted"
  type        = bool
  default     = false
}

variable "port" {
  description = "The port on which the DB accepts connections"
  type        = number
  default     = 3306
}

variable "publicly_accessible" {
  description = "Controls if the instance is publicly accessible"
  type        = bool
  default     = false
}

variable "iam_database_authentication_enabled" {
  description = "Specifies whether IAM database authentication is enabled"
  type        = bool
  default     = false
}

variable "storage_type" {
  description = "Choose a storage type that does not require an explicit IOPS value, such as gp2. This module does not set iops."
  type        = string
  default     = "gp2"
}

variable "skip_final_snapshot" {
  description = "Skip the final snapshot on deletion"
  type        = bool
  default     = true
}

variable "deletion_protection" {
  description = "Whether the DB instance refuses to be deleted"
  type        = bool
  default     = false
}

variable "allow_major_version_upgrade" {
  description = "Indicates that major version upgrades are allowed"
  type        = bool
  default     = true
}

variable "auto_minor_version_upgrade" {
  description = "Indicates that minor engine upgrades will be applied automatically to the DB instance during the maintenance window"
  type        = bool
  default     = true
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}

variable "backup_retention_period" {
  description = "Number of days to retain automated backups"
  type        = number
  default     = 1
}

variable "backup_window" {
  description = "Daily UTC window for automated backups"
  type        = string
  default     = "10:22-11:22"
}

variable "maintenance_window" {
  description = "Weekly UTC window for instance maintenance"
  type        = string
  default     = "Mon:00:00-Mon:03:00"
}
