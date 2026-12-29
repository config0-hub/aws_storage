# AWS Redshift Cluster Workflow

## Description
The workflow creates a provisioned Redshift cluster and a subnet group using your existing security groups. The default cluster has one encrypted `ra3.large` node and no public access. Redshift manages the master password in Secrets Manager.

Supply `redshift_cluster` and `db_name` from the resource record when requesting Redshift access.

## Variables

### Required variables

| Name | Description | Default |
|------|-------------|---------|
| subnet_ids | Subnet ID list | &nbsp; |
| sg_id | Security group ID | &nbsp; |
| redshift_name | Cluster identifier | &nbsp; |

### Optional variables

| Name | Description | Default |
|------|-------------|---------|
| db_name | Name of the first database. Unset, a name derived from the schedule, the same on every rerun | `None` |
| node_type | Cluster node type | `ra3.large` |
| number_of_nodes | Number of compute nodes; 1 is single-node | `1` |
| port | Cluster port | `5439` |
| publicly_accessible | Make cluster publicly accessible | `false` |
| encrypted | Encrypt the cluster at rest | `true` |
| skip_final_snapshot | Set to `false` to take a final snapshot before deleting the cluster. | `true` |
| master_username | Admin username. Defaults to `DB_MASTER_USERNAME` or a name derived from the schedule, the same on every rerun | `None` |
| aws_default_region | AWS region | `eu-west-1` |
| publish_creds | Select `master_user_secret_arn` for display when publishing is enabled. | `None` |
| publish_to_saas | Omit to publish the normal outputs. Set `true` to include the secret ARN or `false` to hide all outputs from this resource. | `None` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_storage::redshift](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_storage/redshift/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
