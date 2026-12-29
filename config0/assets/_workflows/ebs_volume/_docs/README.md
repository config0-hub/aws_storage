# AWS EBS Volume Creation Workflow

## Description
The workflow creates an encrypted Amazon Elastic Block Store volume. Supply `availability_zone` directly or identify a server by `instance_id` or `hostname` to use its zone. The workflow displays `volume_id`.

## Variables

### Required
| Name | Description | Default |
|------|-------------|---------|
| volume_name | Storage volume name | &nbsp; |

### Optional
| Name | Description | Default |
|------|-------------|---------|
| volume_size | Volume size in GiB | `10` |
| availability_zone | AWS availability zone for the EBS volume | `null` |
| hostname | Server hostname | `null` |
| instance_id | EC2 instance ID | `null` |
| aws_default_region | AWS region | `eu-west-1` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_storage::ebs_volume](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_storage/ebs_volume/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
