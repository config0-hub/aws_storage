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
    """Declare an S3 bucket with optional versioning and expiration rules."""
    bucket = wf.required("bucket",
                         tags="resource,db,tfvar",
                         types="str")

    wf.required("acl",
                default="private",
                tags="tfvar",
                types="str")

    wf.optional("versioning",
                tags="resource,tfvar",
                default=None,
                types="bool")

    wf.optional("force_destroy",
                tags="resource,tfvar",
                default=None,
                types="bool")

    wf.optional("enable_lifecycle",
                tags="resource,tfvar",
                default=None,
                types="bool")

    wf.optional("noncurrent_version_expiration",
                tags="resource,tfvar",
                default=None,
                types="int")  # Retention in days.

    wf.optional("expire_days",
                tags="resource,db,tfvar",
                types="int")

    aws_default_region = wf.optional("aws_default_region",
                                     default="eu-west-1",
                                     tags="tfvar,db,resource,tf_exec_env",
                                     types="str")

    wf.add_execgroup("config0-hub:::aws_storage::buckets",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=bucket,
        resource_type="cloud_storage"
    )

    tf.include(values={
        "aws_default_region": aws_default_region,
        "bucket": bucket,
        "s3_bucket": bucket
    })

    tf.include(maps={"id": "arn"})
    tf.output(keys=["arn"])

    wf.workflows.tf_executor.insert(display=True, **tf.get())
