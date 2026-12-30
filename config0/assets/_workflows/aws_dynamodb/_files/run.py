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


def run(wf):
    """Declare a DynamoDB table with a string partition key and expire_at TTL."""
    dynamodb_name = wf.required("dynamodb_name",
                                tags="resource,tf_exec_env,db,tfvar",
                                types="str")

    wf.optional("hash_key",
                default="_id",
                tags="resource,db,tfvar",
                types="str")

    wf.optional("billing_mode",
                default="PAY_PER_REQUEST",
                tags="resource,db,tfvar",
                types="str")

    aws_default_region = wf.optional("aws_default_region",
                                     default="eu-west-1",
                                     tags="tfvar,db,resource,tf_exec_env",
                                     types="str")

    wf.add_execgroup("config0-hub:::aws_storage::dynamodb",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=dynamodb_name,
        resource_type="aws_dynamodb"
    )

    tf.include(values={
        "aws_default_region": aws_default_region,
        "dynamodb_table": dynamodb_name
    })

    tf.include(maps={"id": "arn"})

    tf.output(keys=["billing_mode",
                    "arn",
                    "hash_key"])

    wf.workflows.tf_executor.insert(display=True, **tf.get())
