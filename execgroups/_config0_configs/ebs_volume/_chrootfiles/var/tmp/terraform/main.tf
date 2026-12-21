resource "aws_ebs_volume" "data-vol" {
  availability_zone = var.availability_zone
  type              = var.volume_type
  size              = var.volume_size
  encrypted         = true

  tags = merge(
    var.cloud_tags,
    {
      Name    = var.volume_name
      Product = "ebs"
    },
  )
}
