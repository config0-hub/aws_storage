# AWS EBS Volume Attachment Module

This module attaches an existing EBS volume to an EC2 instance in the same Availability Zone. It does not format or mount the volume.

## Usage

```hcl
module "ebs_attachment" {
  source = "./path/to/module"

  volume_id   = "vol-0123456789abcdef0"
  instance_id = "i-0123456789abcdef0"
  device_name = "/dev/xvdc"
}
```

## Requirements

| Name | Version |
|------|---------|
| OpenTofu or Terraform | `>= 1.1.0` |
| AWS provider | `~> 5.0` |

## Resources

| Name | Type |
|------|------|
| [aws_volume_attachment.data-vol-attachment](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/volume_attachment) | resource |

## Inputs

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| volume_id | ID of the EBS volume to attach to the instance | `string` | n/a | yes |
| instance_id | ID of the instance to attach the volume to | `string` | n/a | yes |
| device_name | Device name to expose to the instance | `string` | `/dev/xvdc` | no |
| aws_default_region | Region of the instance and volume | `string` | `"us-west-1"` | no |
| cloud_tags | Default tags for AWS resources that support tagging | `map(string)` | `{}` | no |

## Note

Unmount the volume before destroying the attachment. The module sets `force_detach = true`, so detaching a mounted volume can corrupt data.

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
