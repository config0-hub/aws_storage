resource "aws_docdb_subnet_group" "default" {
  name        = var.db_subnet_name
  subnet_ids  = var.subnet_ids
  description = "Subnet group for DocumentDB cluster ${var.docdb_name}"

  tags = merge(
    var.cloud_tags,
    {
      Name    = var.db_subnet_name
      Product = "docdb"
    },
  )
}

resource "random_id" "final_snapshot" {
  count       = var.skip_final_snapshot ? 0 : 1
  byte_length = 8
}

# The default DocumentDB cluster parameter group enables TLS.
resource "aws_docdb_cluster" "default" {
  cluster_identifier = var.docdb_name

  engine         = "docdb"
  engine_version = var.engine_version
  port           = var.port

  db_subnet_group_name   = aws_docdb_subnet_group.default.name
  vpc_security_group_ids = var.security_group_ids

  master_username = var.master_username

  # DocumentDB manages the password in Secrets Manager and deletes it with
  # the cluster. Keep the default seven-day rotation schedule.
  manage_master_user_password = true

  storage_encrypted = var.storage_encrypted

  skip_final_snapshot       = var.skip_final_snapshot
  final_snapshot_identifier = var.skip_final_snapshot ? null : "${var.docdb_name}-final-${random_id.final_snapshot[0].hex}"
  deletion_protection       = var.deletion_protection

  tags = merge(
    var.cloud_tags,
    {
      Name    = var.docdb_name
      Product = "docdb"
    },
  )
}

resource "aws_docdb_cluster_instance" "default" {
  identifier         = "${var.docdb_name}-1"
  cluster_identifier = aws_docdb_cluster.default.id
  instance_class     = var.instance_class

  tags = merge(
    var.cloud_tags,
    {
      Name    = "${var.docdb_name}-1"
      Product = "docdb"
    },
  )
}
