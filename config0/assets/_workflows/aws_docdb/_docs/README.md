# AWS DocumentDB Workflow

## Description
The workflow creates one DocumentDB instance in a cluster with a dedicated subnet group. Supply existing security groups in `sg_id`. Storage encryption is on by default, and the default parameter group enables TLS.

DocumentDB manages the master password in Secrets Manager. Supply `db_endpoint`, `db_port` and `db_name` in the DocumentDB access request. The SaaS API looks up `master_user_secret_arn` on the matching DocumentDB resource record and passes it to `docdb_access`. The run displays `master_username` but never the password.

## Variables

### Required variables

| Name | Description | Default |
|------|-------------|---------|
| subnet_ids | Subnet ID list | &nbsp; |
| sg_id | Security group ID | &nbsp; |
| docdb_name | Cluster identifier | &nbsp; |

### Optional variables

| Name | Description | Default |
|------|-------------|---------|
| db_name | Database a grant targets. Unset, a name derived from the schedule, the same on every rerun | `None` |
| engine_version | DocumentDB engine version; IAM authentication needs 5.0 | `5.0.2` |
| instance_class | Cluster instance type | `db.t3.medium` |
| port | Cluster port | `27017` |
| storage_encrypted | Enable storage encryption | `true` |
| skip_final_snapshot | Set to `false` to take a final snapshot before deleting the cluster. | `true` |
| deletion_protection | Refuse to delete the cluster | `false` |
| master_username | Admin username. Defaults to `DB_MASTER_USERNAME` or a name derived from the schedule, the same on every rerun | `None` |
| aws_default_region | AWS region | `eu-west-1` |
| publish_creds | Select `master_user_secret_arn` for display when publishing is enabled. | `None` |
| publish_to_saas | Omit to publish the normal outputs. Set `true` to include the secret ARN or `false` to hide all outputs from this resource. | `None` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_storage::docdb](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_storage/docdb/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
