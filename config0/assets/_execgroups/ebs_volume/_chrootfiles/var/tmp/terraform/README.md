# AWS EBS Volume Terraform Module

This module creates an encrypted EBS volume. Choose the same Availability Zone as the EC2 instance that will use it. Attach the volume separately.

## Usage

```hcl
module "ebs_volume" {
  source = "./path/to/module"

  aws_default_region = "ap-southeast-1"
  availability_zone  = "ap-southeast-1a"
  volume_size        = 20
  volume_name        = "data-storage"
  volume_type        = "gp3"

  cloud_tags = {
    Environment = "Production"
    Team        = "DevOps"
  }
}
```

## Requirements

| Name | Version |
|------|---------|
| OpenTofu or Terraform | `>= 1.1.0` |
| AWS provider | `~> 5.0` |

## Inputs

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| aws_default_region | The AWS region where resources will be created (e.g., ap-southeast-1) | `string` | n/a | yes |
| availability_zone | The availability zone where the EBS volume will be created | `string` | n/a | yes |
| volume_size | The size of the EBS volume in GiB | `number` | `10` | no |
| volume_name | The name to assign to the EBS volume | `string` | `"data"` | no |
| volume_type | EBS volume type, such as `gp2` or `gp3`. This module does not set the IOPS required to create `io1` or `io2` volumes. | `string` | `"gp2"` | no |
| cloud_tags | Default tags for AWS resources that support tagging | `map(string)` | `{}` | no |

## Outputs

| Name | Description |
|------|-------------|
| availability_zone | The availability zone where the EBS volume is created |
| arn | The ARN of the created EBS volume |
| volume_id | The ID of the created EBS volume |

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
