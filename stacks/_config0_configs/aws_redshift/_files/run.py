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


def _derived(stack, resource_name, key):
    """Hex that stays the same on every run of the schedule."""
    return hashlib.md5(f"{stack.schedule_id}:{resource_name}:{key}".encode()).hexdigest()


def run(stackargs):
    """Declare a Redshift cluster and subnet group with an AWS-managed password."""
    stack = newStack(stackargs)
    stack.archive.run_timeout = 3600

    stack.parse.add_required(key="subnet_ids")

    stack.parse.add_required(key="sg_id",
                             types="str")

    # The access request supplies this identifier as redshift_cluster.
    stack.parse.add_required(key="redshift_name",
                             tags="resource,tf_exec_env,db,tfvar",
                             types="str")

    stack.parse.add_optional(key="db_name",
                             default=None,
                             tags="tfvar,db",
                             types="str")

    stack.parse.add_optional(key="node_type",
                             default="ra3.large",
                             tags="tfvar",
                             types="str")

    stack.parse.add_optional(key="number_of_nodes",
                             default=1,
                             tags="tfvar",
                             types="int")

    stack.parse.add_optional(key="port",
                             default="5439",
                             tags="tfvar",
                             types="int")

    stack.parse.add_optional(key="publicly_accessible",
                             default="false",
                             tags="tfvar",
                             types="bool")

    stack.parse.add_optional(key="encrypted",
                             default="true",
                             tags="tfvar",
                             types="bool")

    stack.parse.add_optional(key="skip_final_snapshot",
                             default="true",
                             tags="tfvar",
                             types="bool")

    stack.parse.add_optional(key="master_username",
                             default=None,
                             tags="tfvar",
                             types="str")

    stack.parse.add_optional(key="aws_default_region",
                             default="eu-west-1",
                             tags="tfvar,db,resource,tf_exec_env",
                             types="str")

    stack.parse.add_optional(key="publish_creds",
                             default=None,
                             types="bool")

    stack.parse.add_optional(key="publish_to_saas",
                             default=None,
                             types="bool")

    stack.add_execgroup("config0-hub:::aws_storage::redshift",
                        "tf_execgroup")
    stack.add_substack("config0-hub:::config0_core::tf_executor")

    stack.init_variables()
    stack.init_execgroups()
    stack.init_substacks()

    stack.set_variable("security_group_ids",
                       stack.to_list(stack.sg_id),
                       tags="tfvar",
                       types="list")

    stack.set_variable("cluster_subnet_name",
                       f"{stack.redshift_name}-subnet",
                       tags="tfvar",
                       types="str")

    stack.set_variable("subnet_ids",
                       stack.to_list(stack.subnet_ids),
                       tags="tfvar",
                       types="list")

    # Prefer the stack argument, then DB_MASTER_USERNAME, then a name derived
    # from the schedule, so a rerun keeps it and Terraform keeps the database.
    # The u prefix guarantees a leading letter.
    if not stack.get_attr("master_username") and stack.inputvars.get("DB_MASTER_USERNAME"):
        stack.set_variable("master_username",
                           stack.inputvars["DB_MASTER_USERNAME"],
                           tags="tfvar",
                           types="str")
    elif not stack.get_attr("master_username"):
        stack.set_variable("master_username",
                           f"u{_derived(stack, stack.redshift_name, 'master_username')[:19]}",
                           tags="tfvar",
                           types="str")

    if not stack.get_attr("db_name"):
        stack.set_variable("db_name",
                           f"d{_derived(stack, stack.redshift_name, 'db_name')[:15]}",
                           tags="tfvar,db",
                           types="str")

    stack.set_variable("timeout", 2700)

    # The Redshift module requires OpenTofu 1.11 or later.
    tf = TFConstructor(
        stack=stack,
        execgroup_name=stack.tf_execgroup.name,
        provider="aws",
        resource_name=stack.redshift_name,
        resource_type="redshift",
        tf_runtime="tofu:1.13.11"
    )

    # Record the cluster identifier alongside db_name for the access request.
    tf.include(values={"redshift_cluster": stack.redshift_name})

    output_keys = [
        "cluster_identifier",
        "arn",
        "endpoint",
        "port",
        "database_name",
        "node_type",
        "number_of_nodes",
        "publicly_accessible",
        "encrypted"
    ]

    # Either flag selects the ARN. tf_executor skips publication when publish_to_saas is false.
    if stack.get_attr("publish_creds") or stack.get_attr("publish_to_saas"):
        output_keys.append("master_user_secret_arn")

    tf.output(keys=output_keys)

    stack.tf_executor.insert(display=True, **tf.get())

    return stack.get_results()
