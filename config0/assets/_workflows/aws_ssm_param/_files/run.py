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

import hashlib

from config0_publisher.terraform import TFConstructor


def run(workflowargs):
    """Store a value in Parameter Store and publish the parameter key."""
    workflow = newWorkflow(workflowargs)

    workflow.parse.add_required(key="ssm_value",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="ssm_key",
                                default=None,
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="ssm_type",
                                default="SecureString",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="ssm_description",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="aws_default_region",
                                default="eu-west-1",
                                tags="tfvar,db,resource,tf_exec_env",
                                types="str")

    workflow.add_execgroup("config0-hub:::aws_storage::ssm_parameter_store",
                           "tf_execgroup")
    workflow.add_subworkflow("config0-hub:::config0_core::tf_executor")

    workflow.init_variables()
    workflow.init_execgroups()
    workflow.init_subworkflows()

    # Unset, the key is derived from the schedule, so a rerun updates the same parameter.
    if not workflow.get_attr("ssm_key"):
        workflow.set_variable("ssm_key",
                              hashlib.md5(f"{workflow.schedule_id}:ssm_key".encode()).hexdigest()[:16],
                              tags="tfvar",
                              types="str")

    tf = TFConstructor(
        workflow=workflow,
        execgroup_name=workflow.tf_execgroup.name,
        provider="aws",
        resource_name=workflow.ssm_key,
        resource_type="cloud_parameters"
    )

    tf.include(values={
        "aws_default_region": workflow.aws_default_region,
        "ssm_name": workflow.ssm_key,
        "ssm_key": workflow.ssm_key
    })

    tf.include(maps={"ssm_ref": "name"})
    tf.output(keys=["ssm_key"])

    workflow.tf_executor.insert(display=True, **tf.get())

    return workflow.get_results()
