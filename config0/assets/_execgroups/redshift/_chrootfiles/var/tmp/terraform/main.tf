resource "random_id" "final_snapshot" {
  count       = var.skip_final_snapshot ? 0 : 1
  byte_length = 8
}

# The Redshift cluster and its cluster subnet group, through the community module.
module "redshift" {
  source  = "terraform-aws-modules/redshift/aws"
  version = "7.1.1"

  cluster_identifier = var.redshift_name

  node_type       = var.node_type
  number_of_nodes = var.number_of_nodes
  port            = var.port

  database_name   = var.db_name
  master_username = var.master_username

  # Redshift manages the password in Secrets Manager and deletes it with
  # the cluster. Keep the default 30-day rotation schedule.
  manage_master_password = true

  vpc_security_group_ids = var.security_group_ids

  # From the workflow: the provider's own defaults differ by provider version,
  # and a destroy with skip_final_snapshot false needs a snapshot name.
  publicly_accessible       = var.publicly_accessible
  encrypted                 = var.encrypted
  skip_final_snapshot       = var.skip_final_snapshot
  final_snapshot_identifier = var.skip_final_snapshot ? null : "${var.redshift_name}-final-${random_id.final_snapshot[0].hex}"

  # Use the supplied security groups and the default parameter group.
  # Pass null so AWS chooses the maintenance window.
  create_security_group        = false
  create_parameter_group       = false
  preferred_maintenance_window = null

  create_subnet_group      = true
  subnet_group_name        = var.cluster_subnet_name
  subnet_group_description = "Subnet group for Redshift cluster ${var.redshift_name}"
  subnet_ids               = var.subnet_ids

  tags = merge(
    var.cloud_tags,
    {
      Name    = var.redshift_name
      Product = "redshift"
    },
  )

  # The module tags the subnet group with tags merged with these, so the
  # group keeps its own Name.
  subnet_group_tags = {
    Name = var.cluster_subnet_name
  }
}
