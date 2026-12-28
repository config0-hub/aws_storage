# Decode the DynamoDB JSON supplied by the workflow before writing the item.
resource "aws_dynamodb_table_item" "default" {
  table_name = var.table_name
  hash_key   = var.hash_key
  item       = base64decode(var.item_hash)
}
