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


def _derived(wf, resource_name, key):
    """Hex that stays the same on every run of the schedule."""
    return hashlib.md5(f"{wf.schedule_id}:{resource_name}:{key}".encode()).hexdigest()


def run(wf):
    """Declare an RDS instance and subnet group with an AWS-managed password."""
    wf.run_timeout = 3600

    subnet_ids = wf.required("subnet_ids")

    sg_id = wf.required("sg_id",
                        types="str")

    rds_name = wf.required("rds_name",
                           tags="resource,tf_exec_env,db,tfvar",
                           types="str")

    wf.optional("db_name",
                default=None,
                tags="tfvar,db",
                types="str")

    wf.optional("allocated_storage",
                default=30,
                tags="tfvar",
                types="int")

    wf.optional("engine",
                default="MySQL",
                tags="tfvar",
                types="str")

    wf.optional("engine_version",
                default="9.7",
                tags="tfvar",
                types="str")

    wf.optional("instance_class",
                default="db.t3.micro",
                tags="tfvar",
                types="str")

    wf.optional("multi_az",
                default="false",
                tags="tfvar",
                types="bool")

    wf.optional("storage_type",
                default="gp2",
                tags="tfvar",
                types="str")

    wf.optional("publicly_accessible",
                default="false",
                tags="tfvar",
                types="bool")

    wf.optional("iam_database_authentication_enabled",
                default="false",
                tags="tfvar",
                types="bool")

    wf.optional("storage_encrypted",
                default="false",
                tags="tfvar",
                types="bool")

    wf.optional("allow_major_version_upgrade",
                default="true",
                tags="tfvar",
                types="bool")

    wf.optional("auto_minor_version_upgrade",
                default="true",
                tags="tfvar",
                types="bool")

    wf.optional("skip_final_snapshot",
                default="true",
                tags="tfvar",
                types="bool")

    wf.optional("deletion_protection",
                default="false",
                tags="tfvar",
                types="bool")

    wf.optional("port",
                default="3306",
                tags="tfvar",
                types="int")

    wf.optional("backup_retention_period",
                default="1",
                tags="tfvar",
                types="str")

    wf.optional("backup_window",
                default="10:22-11:22",
                tags="tfvar",
                types="str")

    wf.optional("maintenance_window",
                default="Mon:00:00-Mon:03:00",
                tags="tfvar",
                types="str")

    wf.optional("rds_master_username",
                default=None,
                tags="tfvar",
                types="str")

    wf.optional("aws_default_region",
                default="eu-west-1",
                tags="tfvar,db,resource,tf_exec_env",
                types="str")

    wf.optional("publish_creds",
                default=None,
                types="bool")

    wf.optional("publish_to_saas",
                default=None,
                types="bool")

    wf.add_execgroup("config0-hub:::aws_storage::rds",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    wf.set_variable("security_group_ids",
                    wf.to_list(sg_id),
                    tags="tfvar",
                    types="list")

    wf.set_variable("db_subnet_name",
                    f"{rds_name}-subnet",
                    tags="tfvar",
                    types="str")

    wf.set_variable("subnet_ids",
                    wf.to_list(subnet_ids),
                    tags="tfvar",
                    types="list")

    # Prefer the workflow argument, then DB_MASTER_USERNAME, then a name derived
    # from the schedule, so a rerun keeps it and Terraform keeps the database.
    # The u prefix guarantees a leading letter. Limit MySQL and MariaDB names to 16 characters.
    if not wf.get_attr("rds_master_username") and wf.inputvars.get("DB_MASTER_USERNAME"):
        wf.set_variable("rds_master_username",
                        wf.inputvars["DB_MASTER_USERNAME"],
                        tags="tfvar",
                        types="str")
    elif not wf.get_attr("rds_master_username"):
        wf.set_variable("rds_master_username",
                        f"u{_derived(wf, rds_name, 'rds_master_username')[:15]}",
                        tags="tfvar",
                        types="str")

    if not wf.get_attr("db_name"):
        wf.set_variable("db_name",
                        f"d{_derived(wf, rds_name, 'db_name')[:15]}",
                        tags="tfvar,db",
                        types="str")

    wf.vars.timeout = 2700

    # The RDS module requires OpenTofu 1.11.1 or later.
    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=rds_name,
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
    if wf.get_attr("publish_creds") or wf.get_attr("publish_to_saas"):
        output_keys.append("master_user_secret_arn")

    tf.output(keys=output_keys)

    wf.workflows.tf_executor.insert(display=True, **tf.get())
