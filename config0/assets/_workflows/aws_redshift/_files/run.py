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
    """Declare a Redshift cluster and subnet group with an AWS-managed password."""
    wf.run_timeout = 3600

    subnet_ids = wf.required("subnet_ids")

    sg_id = wf.required("sg_id",
                        types="str")

    # The access request supplies this identifier as redshift_cluster.
    redshift_name = wf.required("redshift_name",
                                tags="resource,tf_exec_env,db,tfvar",
                                types="str")

    wf.optional("db_name",
                default=None,
                tags="tfvar,db",
                types="str")

    wf.optional("node_type",
                default="ra3.large",
                tags="tfvar",
                types="str")

    wf.optional("number_of_nodes",
                default=1,
                tags="tfvar",
                types="int")

    wf.optional("port",
                default="5439",
                tags="tfvar",
                types="int")

    wf.optional("publicly_accessible",
                default="false",
                tags="tfvar",
                types="bool")

    wf.optional("encrypted",
                default="true",
                tags="tfvar",
                types="bool")

    wf.optional("skip_final_snapshot",
                default="true",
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

    wf.add_execgroup("config0-hub:::aws_storage::redshift",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    wf.set_variable("security_group_ids",
                    wf.to_list(sg_id),
                    tags="tfvar",
                    types="list")

    wf.set_variable("cluster_subnet_name",
                    f"{redshift_name}-subnet",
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
                        f"u{_derived(wf, redshift_name, 'master_username')[:19]}",
                        tags="tfvar",
                        types="str")

    if not wf.get_attr("db_name"):
        wf.set_variable("db_name",
                        f"d{_derived(wf, redshift_name, 'db_name')[:15]}",
                        tags="tfvar,db",
                        types="str")

    wf.vars.timeout = 2700

    # The Redshift module requires OpenTofu 1.11 or later.
    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=redshift_name,
        resource_type="redshift",
        tf_runtime="tofu:1.13.11"
    )

    # Record the cluster identifier alongside db_name for the access request.
    tf.include(values={"redshift_cluster": redshift_name})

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
    if wf.get_attr("publish_creds") or wf.get_attr("publish_to_saas"):
        output_keys.append("master_user_secret_arn")

    tf.output(keys=output_keys)

    wf.workflows.tf_executor.insert(display=True, **tf.get())
