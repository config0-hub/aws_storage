# AWS ElastiCache Workflow

## Description
The workflow creates an encrypted ElastiCache replication group with cluster mode off. Supply existing security groups in `sg_id`. The default is Redis OSS 7.1 on one `cache.t4g.micro` node.

The workflow creates a subnet group and a user group named `<cache_name>-users`. The user group starts with a disabled `default` user. Use the resource record's `cache_name`, `cache_type`, `user_group_id` and `engine` in the ElastiCache access request.

## Variables

### Required variables

| Name | Description | Default |
|------|-------------|---------|
| subnet_ids | Subnet ID list | &nbsp; |
| sg_id | Security group ID | &nbsp; |
| cache_name | Replication group ID | &nbsp; |

### Optional variables

| Name | Description | Default |
|------|-------------|---------|
| engine | Cache engine, `redis` or `valkey` | `redis` |
| engine_version | Engine version; IAM authentication needs Redis OSS 7+ or Valkey 7.2+ | `7.1` |
| node_type | Cache node type | `cache.t4g.micro` |
| num_cache_clusters | Number of cache nodes; more than 1 turns on automatic failover | `1` |
| port | Cache port | `6379` |
| aws_default_region | AWS region | `eu-west-1` |

When `engine` is `valkey`, set `engine_version` to 7.2 or later; the default `7.1` is Redis OSS only.

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_storage::elasticache](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_storage/elasticache/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
