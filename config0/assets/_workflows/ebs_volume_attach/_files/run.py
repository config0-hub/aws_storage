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


def _get_instance_id(workflow):
    _lookup = {
        "must_exists": True,
        "must_be_one": True,
        "resource_type": "server",
        "hostname": workflow.hostname,
        "match": {"region": workflow.aws_default_region}
    }

    return list(workflow.get_resource(**_lookup))[0]["instance_id"]


def _get_volume_id(workflow):
    _lookup = {
        "must_exists": True,
        "must_be_one": True,
        "name": workflow.volume_name,
        "resource_type": "ebs_volume",
        "match": {"region": workflow.aws_default_region}
    }

    return list(workflow.get_resource(**_lookup))[0]["volume_id"]


def run(workflowargs):
    """Resolve the EC2 instance and EBS volume before requesting attachment."""
    workflow = newWorkflow(workflowargs)

    workflow.parse.add_required(key="hostname",
                                tags="resource,db",
                                types="str")

    workflow.parse.add_optional(key="volume_name",
                                tags="resource,db",
                                default=None,
                                types="str")

    workflow.parse.add_optional(key="device_name",
                                tags="tfvar,db,resource",
                                default="/dev/xvdc",
                                types="str")

    workflow.parse.add_optional(key="aws_default_region",
                                default="eu-west-1",
                                tags="tfvar,db,resource,tf_exec_env",
                                types="str")

    workflow.add_execgroup("config0-hub:::aws_storage::attach_volume_to_ec2",
                           "tf_execgroup")
    workflow.add_subworkflow("config0-hub:::config0_core::tf_executor")

    workflow.init_variables()
    workflow.init_execgroups()
    workflow.init_subworkflows()

    if not workflow.get_attr("volume_name"):
        workflow.set_variable("volume_name",
                              f"{workflow.hostname}-data",
                              tags="resource")

    workflow.set_variable("instance_id",
                          _get_instance_id(workflow),
                          tags="resource,tfvar")

    workflow.set_variable("volume_id",
                          _get_volume_id(workflow),
                          tags="resource,tfvar")

    tf = TFConstructor(
        workflow=workflow,
        execgroup_name=workflow.tf_execgroup.name,
        provider="aws",
        resource_name=f"attachment_{workflow.volume_name}",
        resource_type="ebs_volume_attach"
    )

    tf.include(values={
        "aws_default_region": workflow.aws_default_region
    })

    workflow.tf_executor.insert(display=True, **tf.get())

    return workflow.get_results()
