# AWS S3 Bucket Creation

## Description
The workflow creates an S3 bucket with AES256 server-side encryption. If you enable lifecycle rules, set at least one expiration period in days. The run displays the bucket ARN.

## Variables

### Required variables

| Name | Description | Default |
|------|-------------|---------|
| bucket | S3 bucket name | &nbsp; |

### Optional variables

| Name | Description | Default |
|------|-------------|---------|
| acl | Bucket ACL | `private` |
| versioning | Enables versioning for the S3 bucket | `None` |
| force_destroy | Delete bucket contents on destroy | `None` |
| enable_lifecycle | Enables lifecycle rules for the bucket | `None` |
| noncurrent_version_expiration | Days to keep noncurrent versions | `None` |
| expire_days | Days until object expiration | &nbsp; |
| aws_default_region | AWS region | `eu-west-1` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_storage::buckets](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_storage/buckets/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
