variable "product" {
  description = "Product name tag to apply to the DynamoDB table"
  type        = string
  default     = "dynamodb"
}

variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "eu-west-1"
}

variable "dynamodb_name" {
  description = "Name of the DynamoDB table"
  type        = string
}

variable "billing_mode" {
  description = "DynamoDB billing mode for read and write requests"
  type        = string
  default     = "PAY_PER_REQUEST"
}

variable "hash_key" {
  description = "Name of the string partition key"
  type        = string
  default     = "_id"
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
