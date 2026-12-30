"""
# Copyright (C) 2025 Gary Leong <gary@config0.com>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

from config0_publisher.terraform import TFConstructor


def run(wf):
    """Pass a base64-encoded item to the execgroup, which decodes it before writing to DynamoDB."""
    table_name = wf.required("table_name",
                             tags="tfvar,db",
                             types="str")

    wf.required("item_hash",
                tags="tfvar",
                types="str")

    wf.optional("hash_key",
                default="_id",
                tags="tfvar",
                types="str")

    aws_default_region = wf.optional("aws_default_region",
                                     default="eu-west-1",
                                     tags="tfvar,db,resource,tf_exec_env",
                                     types="str")

    wf.add_execgroup("config0-hub:::aws_storage::dynamodb_item",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=f"{table_name}-{wf.schedule_id}",
        resource_type="db_item"
    )

    tf.include(values={
        "aws_default_region": aws_default_region
    })

    wf.workflows.tf_executor.insert(display=True, **tf.get())
