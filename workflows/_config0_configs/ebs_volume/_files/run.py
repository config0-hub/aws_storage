"""
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

from config0_publisher.terraform import TFConstructor


def _determine_avail_zone(workflow):
    """Use the target server's zone unless the caller supplied one."""

    if workflow.get_attr("availability_zone"):
        return

    # Prefer the instance ID over the hostname when looking up the server zone.
    _lookup = {"must_be_one": True,
               "resource_type": "server"}
    match = {}

    if workflow.get_attr("aws_default_region"):
        match["region"] = workflow.aws_default_region

    if workflow.get_attr("instance_id"):
        match["instance_id"] = workflow.instance_id
    elif workflow.get_attr("hostname"):
        _lookup["hostname"] = workflow.hostname
    else:
        raise Exception("need to provide availability_zone/hostname/instance_id")

    if match:
        _lookup["match"] = match

    server_info = list(workflow.get_resource(**_lookup))[0]

    workflow.set_variable("availability_zone",
                          server_info["availability_zone"],
                          tags="tfvar",
                          types="str")

    return


def run(workflowargs):
    """Declare an encrypted EBS volume in the supplied or inferred zone."""
    workflow = newWorkflow(workflowargs)

    workflow.parse.add_required(key="volume_name",
                                tags="tfvar,db",
                                types="str")

    workflow.parse.add_required(key="volume_size",
                                default=10,
                                tags="tfvar,db",
                                types="int")

    workflow.parse.add_optional(key="availability_zone",
                                default="null",
                                tags="tfvar,db",
                                types="str")

    workflow.parse.add_optional(key="hostname",
                                default="null",
                                types="str")

    workflow.parse.add_optional(key="instance_id",
                                default="null",
                                types="str")

    workflow.parse.add_optional(key="aws_default_region",
                                default="eu-west-1",
                                tags="tfvar,db,resource,tf_exec_env",
                                types="str")

    workflow.add_execgroup("config0-hub:::aws_storage::ebs_volume",
                           "tf_execgroup")
    workflow.add_subworkflow("config0-hub:::config0_core::tf_executor")

    workflow.init_variables()
    workflow.init_execgroups()
    workflow.init_subworkflows()

    _determine_avail_zone(workflow)

    if not workflow.get_attr("availability_zone"):
        workflow.logger.error(f"availability zone: {workflow.availability_zone}")
        raise Exception("cannot determine availability zone")

    tf = TFConstructor(
        workflow=workflow,
        execgroup_name=workflow.tf_execgroup.name,
        provider="aws",
        resource_name=workflow.volume_name,
        resource_type="ebs_volume"
    )

    tf.include(values={
        "aws_default_region": workflow.aws_default_region
    })

    tf.output(keys=["volume_id"])

    workflow.tf_executor.insert(display=True, **tf.get())

    return workflow.get_results()
