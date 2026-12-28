# AWS SSM Parameter Store Workflow

## Description
The workflow writes a parameter to AWS Systems Manager Parameter Store and displays its key. `SecureString` encrypts the value in Parameter Store. It does not hide a value supplied as a plain workflow argument.

## Variables

### Required variables

| Name | Description | Default |
|------|-------------|---------|
| ssm_value | Parameter value to store in SSM | &nbsp; |

### Optional variables

| Name | Description | Default |
|------|-------------|---------|
| ssm_key | Parameter name or full path. Unset, a name derived from the schedule, the same on every rerun | `None` |
| ssm_type | Type of SSM parameter | `SecureString` |
| ssm_description | Parameter description | `The parameter description` |
| aws_default_region | AWS region | `eu-west-1` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_storage::ssm_parameter_store](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_storage/ssm_parameter_store/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
