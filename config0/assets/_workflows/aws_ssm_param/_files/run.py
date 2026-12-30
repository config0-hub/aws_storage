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


def run(wf):
    """Store a value in Parameter Store and publish the parameter key."""
    wf.required("ssm_value",
                tags="tfvar",
                types="str")

    wf.optional("ssm_key",
                default=None,
                tags="tfvar",
                types="str")

    wf.optional("ssm_type",
                default="SecureString",
                tags="tfvar",
                types="str")

    wf.optional("ssm_description",
                tags="tfvar",
                types="str")

    aws_default_region = wf.optional("aws_default_region",
                                     default="eu-west-1",
                                     tags="tfvar,db,resource,tf_exec_env",
                                     types="str")

    wf.add_execgroup("config0-hub:::aws_storage::ssm_parameter_store",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    # Unset, the key is derived from the schedule, so a rerun updates the same parameter.
    if not wf.get_attr("ssm_key"):
        wf.set_variable("ssm_key",
                        hashlib.md5(f"{wf.schedule_id}:ssm_key".encode()).hexdigest()[:16],
                        tags="tfvar",
                        types="str")

    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=wf.vars.ssm_key,
        resource_type="cloud_parameters"
    )

    tf.include(values={
        "aws_default_region": aws_default_region,
        "ssm_name": wf.vars.ssm_key,
        "ssm_key": wf.vars.ssm_key
    })

    tf.include(maps={"ssm_ref": "name"})
    tf.output(keys=["ssm_key"])

    wf.workflows.tf_executor.insert(display=True, **tf.get())
