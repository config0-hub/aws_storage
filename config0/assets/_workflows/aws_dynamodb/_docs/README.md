# AWS DynamoDB Workflow

## Description
The workflow creates a DynamoDB table with a string partition key. DynamoDB uses the `expire_at` attribute for TTL. The run displays the billing mode, table ARN and partition key name.

## Variables

### Required variables

| Name | Description | Default |
|------|-------------|---------|
| dynamodb_name | DynamoDB table name | &nbsp; |

### Optional variables

| Name | Description | Default |
|------|-------------|---------|
| hash_key | String partition key name | `_id` |
| billing_mode | Table billing mode. Use `PAY_PER_REQUEST`. The workflow does not set the read and write capacities required for `PROVISIONED` | `PAY_PER_REQUEST` |
| aws_default_region | AWS region | `eu-west-1` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_storage::dynamodb](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_storage/dynamodb/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
