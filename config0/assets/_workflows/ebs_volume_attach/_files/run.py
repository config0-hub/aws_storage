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


def _get_instance_id(wf):
    _lookup = {
        "must_exists": True,
        "must_be_one": True,
        "resource_type": "server",
        "hostname": wf.vars.hostname,
        "match": {"region": wf.vars.aws_default_region}
    }

    return list(wf.get_resource(**_lookup))[0]["instance_id"]


def _get_volume_id(wf):
    _lookup = {
        "must_exists": True,
        "must_be_one": True,
        "name": wf.vars.volume_name,
        "resource_type": "ebs_volume",
        "match": {"region": wf.vars.aws_default_region}
    }

    return list(wf.get_resource(**_lookup))[0]["volume_id"]


def run(wf):
    """Resolve the EC2 instance and EBS volume before requesting attachment."""
    hostname = wf.required("hostname",
                           tags="resource,db",
                           types="str")

    wf.optional("volume_name",
                tags="resource,db",
                default=None,
                types="str")

    wf.optional("device_name",
                tags="tfvar,db,resource",
                default="/dev/xvdc",
                types="str")

    aws_default_region = wf.optional("aws_default_region",
                                     default="eu-west-1",
                                     tags="tfvar,db,resource,tf_exec_env",
                                     types="str")

    wf.add_execgroup("config0-hub:::aws_storage::attach_volume_to_ec2",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    if not wf.get_attr("volume_name"):
        wf.set_variable("volume_name",
                        f"{hostname}-data",
                        tags="resource")

    wf.set_variable("instance_id",
                    _get_instance_id(wf),
                    tags="resource,tfvar")

    wf.set_variable("volume_id",
                    _get_volume_id(wf),
                    tags="resource,tfvar")

    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=f"attachment_{wf.vars.volume_name}",
        resource_type="ebs_volume_attach"
    )

    tf.include(values={
        "aws_default_region": aws_default_region
    })

    wf.workflows.tf_executor.insert(display=True, **tf.get())
