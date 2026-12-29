"""
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

from config0_publisher.terraform import TFConstructor


def run(workflowargs):
    """Declare a DynamoDB table with a string partition key and expire_at TTL."""
    workflow = newWorkflow(workflowargs)

    workflow.parse.add_required(key="dynamodb_name",
                                tags="resource,tf_exec_env,db,tfvar",
                                types="str")

    workflow.parse.add_optional(key="hash_key",
                                default="_id",
                                tags="resource,db,tfvar",
                                types="str")

    workflow.parse.add_optional(key="billing_mode",
                                default="PAY_PER_REQUEST",
                                tags="resource,db,tfvar",
                                types="str")

    workflow.parse.add_optional(key="aws_default_region",
                                default="eu-west-1",
                                tags="tfvar,db,resource,tf_exec_env",
                                types="str")

    workflow.add_execgroup("config0-hub:::aws_storage::dynamodb",
                           "tf_execgroup")
    workflow.add_subworkflow("config0-hub:::config0_core::tf_executor")

    workflow.init_variables()
    workflow.init_execgroups()
    workflow.init_subworkflows()

    tf = TFConstructor(
        workflow=workflow,
        execgroup_name=workflow.tf_execgroup.name,
        provider="aws",
        resource_name=workflow.dynamodb_name,
        resource_type="aws_dynamodb"
    )

    tf.include(values={
        "aws_default_region": workflow.aws_default_region,
        "dynamodb_table": workflow.dynamodb_name
    })

    tf.include(maps={"id": "arn"})

    tf.output(keys=["billing_mode",
                    "arn",
                    "hash_key"])

    workflow.tf_executor.insert(display=True, **tf.get())

    return workflow.get_results()
