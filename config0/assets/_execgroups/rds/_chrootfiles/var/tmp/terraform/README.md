# AWS RDS Module

This execgroup uses `terraform-aws-modules/rds/aws` 7.2.2 to create an RDS instance and a dedicated subnet group. It uses the engine's default parameter and option groups.

RDS manages the master password in Secrets Manager, rotates it every seven days by default and deletes the secret with the instance.

## Usage

```hcl
module "rds" {
  source = "./path/to/module"

  db_name             = "mydb"
  rds_name            = "my-rds-instance"
  db_subnet_name      = "my-rds-instance-subnet"
  rds_master_username = "admin"

  subnet_ids         = ["subnet-1234abcd", "subnet-5678efab"]
  security_group_ids = ["sg-1234abcd"]

  allocated_storage = 20
  engine            = "mysql"
  engine_version    = "9.7"
  instance_class    = "db.t3.small"

  cloud_tags = {
    Environment = "production"
    Owner       = "data-team"
  }
}
```

## Requirements

- OpenTofu or Terraform >= 1.11.1 (the rds module 7.2.2 needs it)
- AWS Provider `~> 6.28`

## Variables

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| db_name | The name of the database to create when the DB instance is created | `string` | `"test"` | no |
| aws_default_region | The AWS region where resources will be created | `string` | `"us-east-1"` | no |
| rds_name | The name of the RDS instance | `string` | `"test-rds"` | no |
| db_subnet_name | The name of the DB subnet group | `string` | `"db_subnet_name"` | no |
| rds_master_username | Username for the master DB user | `string` | `"admin101"` | no |
| security_group_ids | List of VPC security group IDs to associate with the RDS instance | `list(string)` | n/a | yes |
| subnet_ids | List of subnet IDs to include in the DB subnet group | `list(string)` | n/a | yes |
| allocated_storage | Storage in GiB. For MySQL with `gp2`, set at least `20` instead of the module default. | `number` | `10` | no |
| engine | The database engine to use for the RDS instance | `string` | `"mysql"` | no |
| engine_version | The version of the database engine to use | `string` | `"9.7"` | no |
| instance_class | The instance type of the RDS instance | `string` | `"db.t3.micro"` | no |
| multi_az | Specifies if the RDS instance is multi-AZ | `bool` | `false` | no |
| storage_encrypted | Specifies whether the DB instance is encrypted | `bool` | `false` | no |
| port | The port on which the DB accepts connections | `number` | `3306` | no |
| publicly_accessible | Controls if the instance is publicly accessible | `bool` | `false` | no |
| iam_database_authentication_enabled | Specifies whether IAM database authentication is enabled | `bool` | `false` | no |
| storage_type | Choose a storage type that does not require an explicit IOPS value, such as `gp2`. This module does not set `iops`. | `string` | `"gp2"` | no |
| skip_final_snapshot | Skip the final snapshot when deleting the instance | `bool` | `true` | no |
| deletion_protection | Whether the DB instance refuses to be deleted | `bool` | `false` | no |
| allow_major_version_upgrade | Indicates that major version upgrades are allowed | `bool` | `true` | no |
| auto_minor_version_upgrade | Indicates that minor engine upgrades will be applied automatically | `bool` | `true` | no |
| cloud_tags | Default tags for AWS resources that support tagging | `map(string)` | `{}` | no |
| backup_retention_period | Days to retain automated backups | `number` | `1` | no |
| backup_window | Daily UTC backup window | `string` | `"10:22-11:22"` | no |
| maintenance_window | Weekly UTC maintenance window | `string` | `"Mon:00:00-Mon:03:00"` | no |

## Outputs

| Name | Description |
|------|-------------|
| db_subnet_group_name | The name of the DB subnet group |
| arn | The ARN of the RDS instance |
| publicly_accessible | Whether the DB instance is publicly accessible |
| availability_zone | The availability zone of the RDS instance |
| allocated_storage | The amount of allocated storage for the RDS instance |
| instance_class | The instance class of the RDS instance |
| performance_insights_enabled | Always false. This module does not enable Performance Insights. |
| storage_type | The storage type of the RDS instance |
| multi_az | Whether the RDS instance is multi-AZ |
| engine | The database engine of the RDS instance |
| engine_version | The database engine version of the RDS instance |
| endpoint | The connection endpoint of the RDS instance, address:port |
| address | The host name of the RDS instance |
| port | The port the RDS instance listens on |
| master_user_secret_arn | The ARN of the Secrets Manager secret that holds the master user name and password |

## Security Considerations

- By default, the module creates an RDS instance that is not publicly accessible
- Grant access to the secret identified by `master_user_secret_arn` only to callers that need the master credentials.
- Consider enabling storage encryption for production environments
- For critical workloads, enable Multi-AZ deployment for high availability

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
