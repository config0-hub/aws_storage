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


def _derived(workflow, resource_name, key):
    """Hex that stays the same on every run of the schedule."""
    return hashlib.md5(f"{workflow.schedule_id}:{resource_name}:{key}".encode()).hexdigest()


def run(workflowargs):
    """Declare a Redshift cluster and subnet group with an AWS-managed password."""
    workflow = newWorkflow(workflowargs)
    workflow.archive.run_timeout = 3600

    workflow.parse.add_required(key="subnet_ids")

    workflow.parse.add_required(key="sg_id",
                                types="str")

    # The access request supplies this identifier as redshift_cluster.
    workflow.parse.add_required(key="redshift_name",
                                tags="resource,tf_exec_env,db,tfvar",
                                types="str")

    workflow.parse.add_optional(key="db_name",
                                default=None,
                                tags="tfvar,db",
                                types="str")

    workflow.parse.add_optional(key="node_type",
                                default="ra3.large",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="number_of_nodes",
                                default=1,
                                tags="tfvar",
                                types="int")

    workflow.parse.add_optional(key="port",
                                default="5439",
                                tags="tfvar",
                                types="int")

    workflow.parse.add_optional(key="publicly_accessible",
                                default="false",
                                tags="tfvar",
                                types="bool")

    workflow.parse.add_optional(key="encrypted",
                                default="true",
                                tags="tfvar",
                                types="bool")

    workflow.parse.add_optional(key="skip_final_snapshot",
                                default="true",
                                tags="tfvar",
                                types="bool")

    workflow.parse.add_optional(key="master_username",
                                default=None,
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="aws_default_region",
                                default="eu-west-1",
                                tags="tfvar,db,resource,tf_exec_env",
                                types="str")

    workflow.parse.add_optional(key="publish_creds",
                                default=None,
                                types="bool")

    workflow.parse.add_optional(key="publish_to_saas",
                                default=None,
                                types="bool")

    workflow.add_execgroup("config0-hub:::aws_storage::redshift",
                           "tf_execgroup")
    workflow.add_subworkflow("config0-hub:::config0_core::tf_executor")

    workflow.init_variables()
    workflow.init_execgroups()
    workflow.init_subworkflows()

    workflow.set_variable("security_group_ids",
                          workflow.to_list(workflow.sg_id),
                          tags="tfvar",
                          types="list")

    workflow.set_variable("cluster_subnet_name",
                          f"{workflow.redshift_name}-subnet",
                          tags="tfvar",
                          types="str")

    workflow.set_variable("subnet_ids",
                          workflow.to_list(workflow.subnet_ids),
                          tags="tfvar",
                          types="list")

    # Prefer the workflow argument, then DB_MASTER_USERNAME, then a name derived
    # from the schedule, so a rerun keeps it and Terraform keeps the database.
    # The u prefix guarantees a leading letter.
    if not workflow.get_attr("master_username") and workflow.inputvars.get("DB_MASTER_USERNAME"):
        workflow.set_variable("master_username",
                              workflow.inputvars["DB_MASTER_USERNAME"],
                              tags="tfvar",
                              types="str")
    elif not workflow.get_attr("master_username"):
        workflow.set_variable("master_username",
                              f"u{_derived(workflow, workflow.redshift_name, 'master_username')[:19]}",
                              tags="tfvar",
                              types="str")

    if not workflow.get_attr("db_name"):
        workflow.set_variable("db_name",
                              f"d{_derived(workflow, workflow.redshift_name, 'db_name')[:15]}",
                              tags="tfvar,db",
                              types="str")

    workflow.set_variable("timeout", 2700)

    # The Redshift module requires OpenTofu 1.11 or later.
    tf = TFConstructor(
        workflow=workflow,
        execgroup_name=workflow.tf_execgroup.name,
        provider="aws",
        resource_name=workflow.redshift_name,
        resource_type="redshift",
        tf_runtime="tofu:1.13.11"
    )

    # Record the cluster identifier alongside db_name for the access request.
    tf.include(values={"redshift_cluster": workflow.redshift_name})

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
    if workflow.get_attr("publish_creds") or workflow.get_attr("publish_to_saas"):
        output_keys.append("master_user_secret_arn")

    tf.output(keys=output_keys)

    workflow.tf_executor.insert(display=True, **tf.get())

    return workflow.get_results()
