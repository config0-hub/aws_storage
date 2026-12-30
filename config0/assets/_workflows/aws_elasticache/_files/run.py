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
    """Declare an ElastiCache replication group and its access control group."""
    wf.run_timeout = 3600

    subnet_ids = wf.required("subnet_ids")

    sg_id = wf.required("sg_id",
                        types="str")

    # elasticache_access uses cache_name as the replication group ID.
    cache_name = wf.required("cache_name",
                             tags="resource,tf_exec_env,db,tfvar",
                             types="str")

    wf.optional("engine",
                default="redis",
                tags="tfvar,db",
                types="str",
                choices=["redis", "valkey"])

    wf.optional("engine_version",
                default="7.1",
                tags="tfvar",
                types="str")

    wf.optional("node_type",
                default="cache.t4g.micro",
                tags="tfvar",
                types="str")

    wf.optional("num_cache_clusters",
                default=1,
                tags="tfvar",
                types="int")

    wf.optional("port",
                default="6379",
                tags="tfvar",
                types="int")

    wf.optional("aws_default_region",
                default="eu-west-1",
                tags="tfvar,db,resource,tf_exec_env",
                types="str")

    wf.add_execgroup("config0-hub:::aws_storage::elasticache",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    wf.set_variable("security_group_ids",
                    wf.to_list(sg_id),
                    tags="tfvar",
                    types="list")

    wf.set_variable("subnet_ids",
                    wf.to_list(subnet_ids),
                    tags="tfvar",
                    types="list")

    wf.set_variable("cache_subnet_name",
                    f"{cache_name}-subnet",
                    tags="tfvar",
                    types="str")

    wf.set_variable("user_group_id",
                    f"{cache_name}-users",
                    tags="tfvar",
                    types="str")

    # Even the disabled default user needs a password of 16 to 128 characters.
    wf.set_variable("default_user_password",
                    wf.random_id(size=32),
                    tags="tfvar",
                    types="str")

    wf.vars.timeout = 2700

    # The access request supplies cache_name, cache_type, user_group_id and engine to elasticache_access.
    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=cache_name,
        resource_type="elasticache"
    )

    output_keys = [
        "cache_name",
        "cache_type",
        "user_group_id",
        "engine",
        "engine_version",
        "arn",
        "primary_endpoint_address",
        "port",
        "node_type"
    ]

    tf.output(keys=output_keys)

    wf.workflows.tf_executor.insert(display=True, **tf.get())
