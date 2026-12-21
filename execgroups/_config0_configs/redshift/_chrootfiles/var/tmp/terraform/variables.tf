variable "db_name" {
  description = "Name of the initial database"
  type        = string
  default     = "dev"
}

variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "us-east-1"
}

variable "redshift_name" {
  description = "Redshift cluster identifier"
  type        = string
  default     = "test-redshift"
}

variable "cluster_subnet_name" {
  description = "The name of the Redshift cluster subnet group"
  type        = string
  default     = "cluster_subnet_name"
}

variable "master_username" {
  description = "Username for the master DB user"
  type        = string
  sensitive   = true
}

variable "security_group_ids" {
  description = "List of VPC security group IDs to associate with the Redshift cluster"
  type        = list(string)
}

variable "subnet_ids" {
  description = "List of subnet IDs to include in the cluster subnet group"
  type        = list(string)
}

variable "node_type" {
  description = "The node type of the Redshift cluster"
  type        = string
  default     = "ra3.large"
}

variable "number_of_nodes" {
  description = "Number of compute nodes, excluding any separate leader node"
  type        = number
  default     = 1
}

variable "port" {
  description = "The port on which the cluster accepts connections"
  type        = number
  default     = 5439
}

variable "publicly_accessible" {
  description = "Controls if the cluster is publicly accessible"
  type        = bool
  default     = false
}

variable "encrypted" {
  description = "Specifies whether the cluster is encrypted at rest"
  type        = bool
  default     = true
}

variable "skip_final_snapshot" {
  description = "Set to false to take a final snapshot before deleting the cluster."
  type        = bool
  default     = true
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
