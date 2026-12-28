# DynamoDB Item

## Description
The workflow writes one item to an existing DynamoDB table. Encode the item as DynamoDB JSON, including the partition key, then base64-encode that JSON as `item_hash`.

## Variables

### Required
| Name | Description | Default |
|------|-------------|---------|
| table_name | DynamoDB table name | &nbsp; |
| item_hash | Base64-encoded DynamoDB JSON item | &nbsp; |

### Optional
| Name | Description | Default |
|------|-------------|---------|
| hash_key | Primary key name for the DynamoDB table | `_id` |
| aws_default_region | AWS region | `eu-west-1` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_storage::dynamodb_item](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_storage/dynamodb_item/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
