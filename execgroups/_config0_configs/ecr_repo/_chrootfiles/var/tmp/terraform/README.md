# AWS ECR Repository Terraform Module

This module creates an ECR repository with AES256 encryption and a lifecycle policy. New image tags are mutable by default, and ECR scans images on push unless you disable `scan_on_push`.

## Usage

```hcl
module "ecr" {
  source = "./path/to/module"

  ecr_repo             = "my-application"
  image_tag_mutability = "IMMUTABLE"
  scan_on_push         = true

  tags = {
    Environment = "production"
    Team        = "platform"
  }
}
```

## Inputs

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| aws_default_region | The AWS region where resources will be created | `string` | `"us-east-1"` | no |
| ecr_repo | Name of the ECR repository to create | `string` | n/a | yes |
| image_tag_mutability | The tag mutability setting for the repository. Valid values are MUTABLE or IMMUTABLE | `string` | `"MUTABLE"` | no |
| tags | A map of tags to assign to the ECR repository | `map(string)` | `{}` | no |
| scan_on_push | Indicates whether images are scanned after being pushed to the repository | `bool` | `true` | no |
| cloud_tags | Default tags for AWS resources that support tagging | `map(string)` | `{}` | no |
| lifecycle_policy | JSON formatted ECR lifecycle policy to apply to the repository | `string` | See `variables.tf` | no |

## Outputs

| Name | Description |
|------|-------------|
| registry_id | The registry ID where the repository was created |
| repository_url | The URL of the repository |
| repository_uri | Alias for `repository_url` |
| arn | Full ARN of the repository |

## Default Lifecycle Policy

The default rule selects images with tags matching both the `test` and `dev` prefixes. ECR expires the oldest matching images when more than 15 match.

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
