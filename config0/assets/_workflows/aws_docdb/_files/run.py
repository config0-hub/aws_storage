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
    """Declare a single-instance DocumentDB cluster with an AWS-managed password."""
    wf.run_timeout = 3600

    subnet_ids = wf.required("subnet_ids")

    sg_id = wf.required("sg_id",
                        types="str")

    docdb_name = wf.required("docdb_name",
                             tags="resource,tf_exec_env,db,tfvar",
                             types="str")

    # docdb_access needs the name before DocumentDB creates the database on first write.
    wf.optional("db_name",
                default=None,
                tags="tfvar,db",
                types="str")

    wf.optional("engine_version",
                default="5.0.2",
                tags="tfvar",
                types="str")

    wf.optional("instance_class",
                default="db.t3.medium",
                tags="tfvar",
                types="str")

    wf.optional("port",
                default="27017",
                tags="tfvar",
                types="int")

    wf.optional("storage_encrypted",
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

    wf.optional("master_username",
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

    wf.add_execgroup("config0-hub:::aws_storage::docdb",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    wf.set_variable("security_group_ids",
                    wf.to_list(sg_id),
                    tags="tfvar",
                    types="list")

    wf.set_variable("db_subnet_name",
                    f"{docdb_name}-subnet",
                    tags="tfvar",
                    types="str")

    wf.set_variable("subnet_ids",
                    wf.to_list(subnet_ids),
                    tags="tfvar",
                    types="list")

    # Prefer the workflow argument, then DB_MASTER_USERNAME, then a name derived
    # from the schedule, so a rerun keeps it and Terraform keeps the database.
    # The u prefix guarantees a leading letter.
    if not wf.get_attr("master_username") and wf.inputvars.get("DB_MASTER_USERNAME"):
        wf.set_variable("master_username",
                        wf.inputvars["DB_MASTER_USERNAME"],
                        tags="tfvar",
                        types="str")
    elif not wf.get_attr("master_username"):
        wf.set_variable("master_username",
                        f"u{_derived(wf, docdb_name, 'master_username')[:19]}",
                        tags="tfvar",
                        types="str")

    if not wf.get_attr("db_name"):
        wf.set_variable("db_name",
                        f"d{_derived(wf, docdb_name, 'db_name')[:15]}",
                        tags="tfvar,db",
                        types="str")

    wf.vars.timeout = 2700

    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=docdb_name,
        resource_type="docdb",
        tf_runtime="tofu:1.13.11"
    )

    # The access request supplies db_endpoint, db_port and db_name to docdb_access.
    # The keys below control what the run displays.
    output_keys = [
        "cluster_identifier",
        "arn",
        "endpoint",
        "reader_endpoint",
        "port",
        "master_username",
        "engine_version",
        "instance_class",
        "storage_encrypted"
    ]

    # Either flag selects the ARN. tf_executor skips publication when publish_to_saas is false.
    if wf.get_attr("publish_creds") or wf.get_attr("publish_to_saas"):
        output_keys.append("master_user_secret_arn")

    tf.output(keys=output_keys)

    wf.workflows.tf_executor.insert(display=True, **tf.get())
