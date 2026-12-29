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
    """Declare an RDS instance and subnet group with an AWS-managed password."""
    workflow = newWorkflow(workflowargs)
    workflow.archive.run_timeout = 3600

    workflow.parse.add_required(key="subnet_ids")

    workflow.parse.add_required(key="sg_id",
                                types="str")

    workflow.parse.add_required(key="rds_name",
                                tags="resource,tf_exec_env,db,tfvar",
                                types="str")

    workflow.parse.add_optional(key="db_name",
                                default=None,
                                tags="tfvar,db",
                                types="str")

    workflow.parse.add_optional(key="allocated_storage",
                                default=30,
                                tags="tfvar",
                                types="int")

    workflow.parse.add_optional(key="engine",
                                default="MySQL",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="engine_version",
                                default="9.7",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="instance_class",
                                default="db.t3.micro",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="multi_az",
                                default="false",
                                tags="tfvar",
                                types="bool")

    workflow.parse.add_optional(key="storage_type",
                                default="gp2",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="publicly_accessible",
                                default="false",
                                tags="tfvar",
                                types="bool")

    workflow.parse.add_optional(key="iam_database_authentication_enabled",
                                default="false",
                                tags="tfvar",
                                types="bool")

    workflow.parse.add_optional(key="storage_encrypted",
                                default="false",
                                tags="tfvar",
                                types="bool")

    workflow.parse.add_optional(key="allow_major_version_upgrade",
                                default="true",
                                tags="tfvar",
                                types="bool")

    workflow.parse.add_optional(key="auto_minor_version_upgrade",
                                default="true",
                                tags="tfvar",
                                types="bool")

    workflow.parse.add_optional(key="skip_final_snapshot",
                                default="true",
                                tags="tfvar",
                                types="bool")

    workflow.parse.add_optional(key="deletion_protection",
                                default="false",
                                tags="tfvar",
                                types="bool")

    workflow.parse.add_optional(key="port",
                                default="3306",
                                tags="tfvar",
                                types="int")

    workflow.parse.add_optional(key="backup_retention_period",
                                default="1",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="backup_window",
                                default="10:22-11:22",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="maintenance_window",
                                default="Mon:00:00-Mon:03:00",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="rds_master_username",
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

    workflow.add_execgroup("config0-hub:::aws_storage::rds",
                           "tf_execgroup")
    workflow.add_subworkflow("config0-hub:::config0_core::tf_executor")

    workflow.init_variables()
    workflow.init_execgroups()
    workflow.init_subworkflows()

    workflow.set_variable("security_group_ids",
                          workflow.to_list(workflow.sg_id),
                          tags="tfvar",
                          types="list")

    workflow.set_variable("db_subnet_name",
                          f"{workflow.rds_name}-subnet",
                          tags="tfvar",
                          types="str")

    workflow.set_variable("subnet_ids",
                          workflow.to_list(workflow.subnet_ids),
                          tags="tfvar",
                          types="list")

    # Prefer the workflow argument, then DB_MASTER_USERNAME, then a name derived
    # from the schedule, so a rerun keeps it and Terraform keeps the database.
    # The u prefix guarantees a leading letter. Limit MySQL and MariaDB names to 16 characters.
    if not workflow.get_attr("rds_master_username") and workflow.inputvars.get("DB_MASTER_USERNAME"):
        workflow.set_variable("rds_master_username",
                              workflow.inputvars["DB_MASTER_USERNAME"],
                              tags="tfvar",
                              types="str")
    elif not workflow.get_attr("rds_master_username"):
        workflow.set_variable("rds_master_username",
                              f"u{_derived(workflow, workflow.rds_name, 'rds_master_username')[:15]}",
                              tags="tfvar",
                              types="str")

    if not workflow.get_attr("db_name"):
        workflow.set_variable("db_name",
                              f"d{_derived(workflow, workflow.rds_name, 'db_name')[:15]}",
                              tags="tfvar,db",
                              types="str")

    workflow.set_variable("timeout", 2700)

    # The RDS module requires OpenTofu 1.11.1 or later.
    tf = TFConstructor(
        workflow=workflow,
        execgroup_name=workflow.tf_execgroup.name,
        provider="aws",
        resource_name=workflow.rds_name,
        resource_type="rds",
        tf_runtime="tofu:1.13.11"
    )

    tf.include(maps={"db_id": "arn", "id": "arn"})

    output_keys = [
        "db_subnet_group_name",
        "arn",
        "publicly_accessible",
        "availability_zone",
        "allocated_storage",
        "instance_class",
        "performance_insights_enabled",
        "storage_type",
        "multi_az",
        "engine",
        "engine_version"
    ]

    # Either flag selects the ARN. tf_executor skips publication when publish_to_saas is false.
    if workflow.get_attr("publish_creds") or workflow.get_attr("publish_to_saas"):
        output_keys.append("master_user_secret_arn")

    tf.output(keys=output_keys)

    workflow.tf_executor.insert(display=True, **tf.get())

    return workflow.get_results()
