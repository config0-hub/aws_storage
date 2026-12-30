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


def _determine_avail_zone(wf):
    """Use the target server's zone unless the caller supplied one."""

    if wf.get_attr("availability_zone"):
        return

    # Prefer the instance ID over the hostname when looking up the server zone.
    _lookup = {"must_be_one": True,
               "resource_type": "server"}
    match = {}

    if wf.get_attr("aws_default_region"):
        match["region"] = wf.vars.aws_default_region

    if wf.get_attr("instance_id"):
        match["instance_id"] = wf.vars.instance_id
    elif wf.get_attr("hostname"):
        _lookup["hostname"] = wf.vars.hostname
    else:
        raise Exception("need to provide availability_zone/hostname/instance_id")

    if match:
        _lookup["match"] = match

    server_info = list(wf.get_resource(**_lookup))[0]

    wf.set_variable("availability_zone",
                    server_info["availability_zone"],
                    tags="tfvar",
                    types="str")

    return


def run(wf):
    """Declare an encrypted EBS volume in the supplied or inferred zone."""
    volume_name = wf.required("volume_name",
                              tags="tfvar,db",
                              types="str")

    wf.required("volume_size",
                default=10,
                tags="tfvar,db",
                types="int")

    wf.optional("availability_zone",
                default="null",
                tags="tfvar,db",
                types="str")

    wf.optional("hostname",
                default="null",
                types="str")

    wf.optional("instance_id",
                default="null",
                types="str")

    aws_default_region = wf.optional("aws_default_region",
                                     default="eu-west-1",
                                     tags="tfvar,db,resource,tf_exec_env",
                                     types="str")

    wf.add_execgroup("config0-hub:::aws_storage::ebs_volume",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    _determine_avail_zone(wf)

    if not wf.get_attr("availability_zone"):
        wf.logger.error(f"availability zone: {wf.vars.availability_zone}")
        raise Exception("cannot determine availability zone")

    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=volume_name,
        resource_type="ebs_volume"
    )

    tf.include(values={
        "aws_default_region": aws_default_region
    })

    tf.output(keys=["volume_id"])

    wf.workflows.tf_executor.insert(display=True, **tf.get())
