variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "us-east-1"
}

variable "ecr_repo" {
  description = "Name of the ECR repository to create"
  type        = string
}

variable "image_tag_mutability" {
  description = "The tag mutability setting for the repository. Valid values are MUTABLE or IMMUTABLE"
  type        = string
  default     = "MUTABLE"
}

variable "tags" {
  description = "Repository tags that take precedence over provider defaults"
  type        = map(string)
  default     = {}
}

variable "scan_on_push" {
  description = "Scan each image when it is pushed to the repository"
  type        = bool
  default     = true
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}

variable "lifecycle_policy" {
  description = "ECR lifecycle policy as a JSON string"
  type        = string
  default     = <<EOF
{
    "rules": [
        {
            "rulePriority": 1,
            "description": "Keep last 15 images",
            "selection": {
                "tagStatus": "tagged",
                "tagPrefixList": ["test","dev"],
                "countNumber": 15,
                "countType": "imageCountMoreThan"
            },
            "action": {
                "type": "expire"
            }
        }
    ]
}
EOF
}
