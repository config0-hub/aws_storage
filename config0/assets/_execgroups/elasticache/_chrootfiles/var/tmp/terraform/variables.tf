variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "us-east-1"
}

variable "cache_name" {
  description = "ElastiCache replication group ID"
  type        = string
  default     = "test-cache"
}

variable "cache_subnet_name" {
  description = "The name of the ElastiCache subnet group"
  type        = string
  default     = "cache_subnet_name"
}

variable "user_group_id" {
  description = "ID of the user group attached to the replication group"
  type        = string
  default     = "test-cache-users"
}

variable "default_user_password" {
  description = "Password of the disabled default user in the user group"
  type        = string
  sensitive   = true
}

variable "engine" {
  description = "The cache engine, redis or valkey"
  type        = string
  default     = "redis"
}

variable "engine_version" {
  description = "The engine version; IAM authentication needs Redis OSS 7 or later, or Valkey 7.2 or later"
  type        = string
  default     = "7.1"
}

variable "node_type" {
  description = "Instance type for each cache node"
  type        = string
  default     = "cache.t4g.micro"
}

variable "num_cache_clusters" {
  description = "The number of cache nodes in the replication group; more than 1 turns on automatic failover"
  type        = number
  default     = 1
}

variable "port" {
  description = "The port on which the cache accepts connections"
  type        = number
  default     = 6379
}

variable "security_group_ids" {
  description = "List of VPC security group IDs to associate with the cache"
  type        = list(string)
}

variable "subnet_ids" {
  description = "List of subnet IDs to include in the cache subnet group"
  type        = list(string)
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
