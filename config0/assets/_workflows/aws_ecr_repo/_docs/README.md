# AWS ECR Repository Workflow

The draft changes to repository reuse and Rerun are pending live validation.
Check that only the owning schedule exports Terraform for the repository.

## Description
The workflow checks Config0 for the repository in the execution account. The Terraform schedule that created the repository keeps its order on Rerun. Other schedules reuse it without a Terraform folder. A repository found only in ECR is recorded without importing it. A missing repository is created through Terraform.

After a failed create, Rerun the owning run_definition to resume its state.
Another run_definition may reuse the repository only after ECR confirms it exists.

If Remove Run Workflow or Resources page Destroy will delete this ECR repository,
stop pushes and copy wanted images elsewhere. Then delete all images and
signatures from the repository being removed, because ECR refuses to delete a
repository that still holds images.

## Variables

### Required variables
| Name | Description | Default |
|------|-------------|---------|
| ecr_repo | Name of the ECR repository | &nbsp; |

### Optional variables
| Name | Description | Default |
|------|-------------|---------|
| aws_default_region | AWS region | `eu-west-1` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_storage::ecr_repo](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_storage/ecr_repo/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
