variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "us-east-2"
}

variable "ssm_type" {
  description = "Parameter Store type: String, StringList or SecureString"
  type        = string
  default     = "SecureString"

  validation {
    condition     = contains(["String", "StringList", "SecureString"], var.ssm_type)
    error_message = "The ssm_type must be one of: String, StringList, or SecureString."
  }
}

variable "ssm_description" {
  description = "Human-readable description for the SSM parameter"
  type        = string
  default     = "The parameter description"
}

variable "ssm_key" {
  description = "Parameter Store name or full path"
  type        = string
}

variable "ssm_value" {
  description = "Value to store under ssm_key"
  type        = string
  sensitive   = true
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
