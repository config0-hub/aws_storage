# AWS DynamoDB Table Module

This module creates a DynamoDB table with a single string partition key. TTL is enabled on `expire_at`. To expire an item, set that attribute to a Unix timestamp in seconds.

## Usage

```hcl
module "dynamodb_table" {
  source = "./path/to/module"

  dynamodb_name = "my-dynamodb-table"
  hash_key      = "id"
  billing_mode  = "PAY_PER_REQUEST"
  cloud_tags = {
    Environment = "production"
    Owner       = "data-team"
  }
}
```

## Requirements

| Name | Version |
|------|---------|
| OpenTofu or Terraform | `>= 1.1.0` |
| AWS provider | `~> 5.0` |

## Variables

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| dynamodb_name | Name of the DynamoDB table | string | n/a | yes |
| billing_mode | Use `PAY_PER_REQUEST`. This module does not set the read and write capacities required for `PROVISIONED`. | string | `"PAY_PER_REQUEST"` | no |
| hash_key | The attribute to use as the hash (partition) key | string | `"_id"` | no |
| product | Product name tag to apply to the DynamoDB table | string | `"dynamodb"` | no |
| aws_default_region | The AWS region to deploy the DynamoDB table | string | `"eu-west-1"` | no |
| cloud_tags | Default tags for AWS resources that support tagging | map(string) | `{}` | no |

## Outputs

| Name | Description |
|------|-------------|
| billing_mode | The billing mode of the DynamoDB table |
| arn | The ARN of the DynamoDB table |
| hash_key | The hash key of the DynamoDB table |

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
