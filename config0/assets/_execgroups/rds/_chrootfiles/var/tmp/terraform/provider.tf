locals {
  # Sort caller tags before merging the fixed orchestrated_by tag.
  sorted_cloud_tags = [
    for k in sort(keys(var.cloud_tags)) : {
      key   = k
      value = var.cloud_tags[k]
    }
  ]

  all_tags = merge(
    { for item in local.sorted_cloud_tags : item.key => item.value },
    {
      orchestrated_by = "config0"
    }
  )
}

provider "aws" {
  region = var.aws_default_region

  default_tags {
    tags = local.all_tags
  }

  ignore_tags {}
}

terraform {
  # The rds module 7.2.2 needs OpenTofu or Terraform >= 1.11.1
  required_version = ">= 1.11.1"

  required_providers {
    aws = {
      source = "hashicorp/aws"
      # The rds module 7.2.2 needs >= 6.28. No lock file pins the provider,
      # so this stays on 6.x.
      version = "~> 6.28"
    }
  }
}
