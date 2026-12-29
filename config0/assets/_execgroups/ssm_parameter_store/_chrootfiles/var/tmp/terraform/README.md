# AWS SSM Parameter Module

This module writes one Systems Manager parameter. The default type is `SecureString`. Pass the value through a sensitive input rather than putting it in source code.

## Usage

```hcl
module "ssm_parameter" {
  source = "./path/to/this/module"

  ssm_key         = "/dev/database/mysql/password"
  ssm_value       = var.database_password
  ssm_description = "MySQL database password for dev environment"

  cloud_tags = {
    Environment = "development"
    Project     = "my-project"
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
| aws_default_region | The AWS region where resources will be created | `string` | `"us-east-2"` | no |
| ssm_type | The type of SSM parameter (String, StringList, or SecureString) | `string` | `"SecureString"` | no |
| ssm_description | Human-readable description for the SSM parameter | `string` | `"The parameter description"` | no |
| ssm_key | The name/path of the SSM parameter (e.g., /dev/database/mysql/password) | `string` | n/a | yes |
| ssm_value | The value to be stored in the SSM parameter | `string` | n/a | yes |
| cloud_tags | Default tags for AWS resources that support tagging | `map(string)` | `{}` | no |

## Outputs

This module declares no outputs.

## Parameter values

Terraform marks `ssm_value` as sensitive. Protect access to the state file because it contains the value.

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
