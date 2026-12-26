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


def run(stackargs):
    """Store a value in Parameter Store and publish the parameter key."""
    stack = newStack(stackargs)

    stack.parse.add_required(key="ssm_value",
                             tags="tfvar",
                             types="str")

    stack.parse.add_optional(key="ssm_key",
                             default=None,
                             tags="tfvar",
                             types="str")

    stack.parse.add_optional(key="ssm_type",
                             default="SecureString",
                             tags="tfvar",
                             types="str")

    stack.parse.add_optional(key="ssm_description",
                             tags="tfvar",
                             types="str")

    stack.parse.add_optional(key="aws_default_region",
                             default="eu-west-1",
                             tags="tfvar,db,resource,tf_exec_env",
                             types="str")

    stack.add_execgroup("config0-hub:::aws_storage::ssm_parameter_store",
                        "tf_execgroup")
    stack.add_substack("config0-hub:::config0_core::tf_executor")

    stack.init_variables()
    stack.init_execgroups()
    stack.init_substacks()

    # Unset, the key is derived from the schedule, so a rerun updates the same parameter.
    if not stack.get_attr("ssm_key"):
        stack.set_variable("ssm_key",
                           hashlib.md5(f"{stack.schedule_id}:ssm_key".encode()).hexdigest()[:16],
                           tags="tfvar",
                           types="str")

    tf = TFConstructor(
        stack=stack,
        execgroup_name=stack.tf_execgroup.name,
        provider="aws",
        resource_name=stack.ssm_key,
        resource_type="cloud_parameters"
    )

    tf.include(values={
        "aws_default_region": stack.aws_default_region,
        "ssm_name": stack.ssm_key,
        "ssm_key": stack.ssm_key
    })

    tf.include(maps={"ssm_ref": "name"})
    tf.output(keys=["ssm_key"])

    stack.tf_executor.insert(display=True, **tf.get())

    return stack.get_results()
