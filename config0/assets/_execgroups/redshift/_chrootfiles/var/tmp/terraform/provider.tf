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
  # The redshift module 7.1.1 needs OpenTofu or Terraform >= 1.11
  required_version = ">= 1.11"

  required_providers {
    random = {
      source  = "hashicorp/random"
      version = "~> 3.0"
    }
    aws = {
      source = "hashicorp/aws"
      # The redshift module 7.1.1 needs >= 6.27. No lock file pins the
      # provider, so this stays on 6.x.
      version = "~> 6.27"
    }
  }
}
