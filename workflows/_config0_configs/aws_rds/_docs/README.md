# Amazon RDS instance

## Description
The workflow creates an RDS instance and a subnet group using the supplied subnets and security groups. MySQL is the default engine. RDS manages the master password in Secrets Manager. The workflow can display the secret ARN but never the password.

## Variables

### Required variables

| Name | Description | Default |
|------|-------------|---------|
| subnet_ids | Subnet ID list | &nbsp; |
| sg_id | Security group ID | &nbsp; |
| rds_name | RDS instance identifier | &nbsp; |

### Optional variables

| Name | Description | Default |
|------|-------------|---------|
| db_name | Database name. Unset, a name derived from the schedule, the same on every rerun | `None` |
| allocated_storage | Allocated storage in GiB | `30` |
| engine | Database engine | `MySQL` |
| engine_version | Database engine version | `9.7` |
| instance_class | Database instance type | `db.t3.micro` |
| multi_az | Enable multi-AZ deployment | `false` |
| storage_type | Database storage type | `gp2` |
| publicly_accessible | Make database publicly accessible | `false` |
| iam_database_authentication_enabled | Enable IAM database authentication | `false` |
| storage_encrypted | Enable storage encryption | `false` |
| allow_major_version_upgrade | Allow major version upgrades | `true` |
| auto_minor_version_upgrade | Allow minor version upgrades | `true` |
| skip_final_snapshot | Skip final snapshot on deletion | `true` |
| deletion_protection | Refuse deletion of the database | `false` |
| port | Database port | `3306` |
| backup_retention_period | Backup retention period in days | `1` |
| backup_window | Preferred backup window | `10:22-11:22` |
| maintenance_window | Preferred maintenance window | `Mon:00:00-Mon:03:00` |
| rds_master_username | Admin username. Defaults to `DB_MASTER_USERNAME` or a name derived from the schedule, the same on every rerun | `None` |
| aws_default_region | AWS region | `eu-west-1` |
| publish_creds | Select `master_user_secret_arn` for display when publishing is enabled. | `None` |
| publish_to_saas | Omit to publish the normal outputs. Set `true` to include the secret ARN or `false` to hide all outputs from this resource. | `None` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_storage::rds](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_storage/rds/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
