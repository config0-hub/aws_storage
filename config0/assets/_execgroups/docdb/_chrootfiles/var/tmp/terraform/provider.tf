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
  required_version = ">= 1.1.0"

  required_providers {
    random = {
      source  = "hashicorp/random"
      version = "~> 3.0"
    }
    aws = {
      source = "hashicorp/aws"
      # aws_docdb_cluster takes manage_master_user_password from 5.98.0; this
      # is the 6.x line the rds execgroup runs. No lock file pins the
      # provider, so this stays on 6.x.
      version = "~> 6.28"
    }
  }
}
