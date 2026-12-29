# AWS EBS Volume Attachment

## Description
The workflow finds the server by hostname and the EBS volume by name in the selected region. Both must be in the same Availability Zone. The workflow attaches the volume without formatting or mounting it.

## Variables

### Required

| Name | Description | Default |
|------|-------------|---------|
| hostname | Server hostname | &nbsp; |

### Optional

| Name | Description | Default |
|------|-------------|---------|
| volume_name | Storage volume name | `<hostname>-data` |
| device_name | EC2 attachment device name | `/dev/xvdc` |
| aws_default_region | AWS region | `eu-west-1` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_storage::attach_volume_to_ec2](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_storage/attach_volume_to_ec2/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
