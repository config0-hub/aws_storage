output "billing_mode" {
  description = "DynamoDB billing mode for read and write requests"
  value       = aws_dynamodb_table.default.billing_mode
}

output "arn" {
  description = "The ARN of the DynamoDB table"
  value       = aws_dynamodb_table.default.arn
}

output "hash_key" {
  description = "Name of the string partition key"
  value       = aws_dynamodb_table.default.hash_key
}
