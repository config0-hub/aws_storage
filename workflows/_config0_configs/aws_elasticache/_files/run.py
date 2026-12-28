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


def run(workflowargs):
    """Declare an ElastiCache replication group and its access control group."""
    workflow = newWorkflow(workflowargs)
    workflow.archive.run_timeout = 3600

    workflow.parse.add_required(key="subnet_ids")

    workflow.parse.add_required(key="sg_id",
                                types="str")

    # elasticache_access uses cache_name as the replication group ID.
    workflow.parse.add_required(key="cache_name",
                                tags="resource,tf_exec_env,db,tfvar",
                                types="str")

    workflow.parse.add_optional(key="engine",
                                default="redis",
                                tags="tfvar,db",
                                types="str",
                                choices=["redis", "valkey"])

    workflow.parse.add_optional(key="engine_version",
                                default="7.1",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="node_type",
                                default="cache.t4g.micro",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="num_cache_clusters",
                                default=1,
                                tags="tfvar",
                                types="int")

    workflow.parse.add_optional(key="port",
                                default="6379",
                                tags="tfvar",
                                types="int")

    workflow.parse.add_optional(key="aws_default_region",
                                default="eu-west-1",
                                tags="tfvar,db,resource,tf_exec_env",
                                types="str")

    workflow.add_execgroup("config0-hub:::aws_storage::elasticache",
                           "tf_execgroup")
    workflow.add_subworkflow("config0-hub:::config0_core::tf_executor")

    workflow.init_variables()
    workflow.init_execgroups()
    workflow.init_subworkflows()

    workflow.set_variable("security_group_ids",
                          workflow.to_list(workflow.sg_id),
                          tags="tfvar",
                          types="list")

    workflow.set_variable("subnet_ids",
                          workflow.to_list(workflow.subnet_ids),
                          tags="tfvar",
                          types="list")

    workflow.set_variable("cache_subnet_name",
                          f"{workflow.cache_name}-subnet",
                          tags="tfvar",
                          types="str")

    workflow.set_variable("user_group_id",
                          f"{workflow.cache_name}-users",
                          tags="tfvar",
                          types="str")

    # Even the disabled default user needs a password of 16 to 128 characters.
    workflow.set_variable("default_user_password",
                          workflow.random_id(size=32),
                          tags="tfvar",
                          types="str")

    workflow.set_variable("timeout", 2700)

    # The access request supplies cache_name, cache_type, user_group_id and engine to elasticache_access.
    tf = TFConstructor(
        workflow=workflow,
        execgroup_name=workflow.tf_execgroup.name,
        provider="aws",
        resource_name=workflow.cache_name,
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

    workflow.tf_executor.insert(display=True, **tf.get())

    return workflow.get_results()
