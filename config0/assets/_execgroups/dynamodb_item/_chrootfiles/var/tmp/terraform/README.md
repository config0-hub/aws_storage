# DynamoDB table item

This module writes one item to an existing DynamoDB table. `item_hash` is base64-encoded DynamoDB JSON, not a digest. Include the partition key in the item and set `hash_key` to its attribute name.

## Requirements

- OpenTofu or Terraform `>= 1.1.0`
- AWS provider `~> 5.0`

## Usage

```hcl
module "codebuild_settings" {
  source = "./path/to/module"

  table_name = "codebuild-ci-settings"
  hash_key   = "_id"
  item_hash  = base64encode(jsonencode({ _id = { S = "build-123" } }))
}
```

## Variables

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| aws_default_region | Default AWS region for resources | string | `"eu-west-1"` | no |
| item_hash | Base64 encoded JSON string representing the DynamoDB item to store | string | Sample CodeBuild item in `variables.tf` | no |
| table_name | Name of the DynamoDB table where item will be stored | string | `"codebuild-ci-settings"` | no |
| hash_key | Name of the hash key for the DynamoDB table | string | `"_id"` | no |
| cloud_tags | Default tags for AWS resources that support tagging | map(string) | `{}` | no |

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
