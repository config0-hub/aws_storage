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

import os

import boto3

from config0_publisher.cloud.aws.xe_engine import target_creds_for_sops
from config0_publisher.terraform import TFConstructor


def _get_ecr_repo(wf):
    """Read repository metadata from ECR in the execution account."""

    creds = target_creds_for_sops()
    ecr_client = boto3.client(
        'ecr', region_name=wf.vars.aws_default_region,
        aws_access_key_id=creds["AWS_ACCESS_KEY_ID"],
        aws_secret_access_key=creds["AWS_SECRET_ACCESS_KEY"],
        aws_session_token=creds["AWS_SESSION_TOKEN"],
    )

    try:
        response = ecr_client.describe_repositories(repositoryNames=[wf.vars.ecr_repo])
    except ecr_client.exceptions.RepositoryNotFoundException:
        return

    if 'repositories' not in response:
        return

    if not response.get('repositories'):
        return

    repository = response['repositories'][0]

    return {
        'name': wf.vars.ecr_repo,
        'repository_uri': repository['repositoryUri'],
        'region': repository['repositoryArn'].split(":")[3],
        'arn': repository['repositoryArn']
    }


def run(wf):
    """Reuse a recorded ECR repository, record an existing one or request creation."""
    ecr_repo = wf.required("ecr_repo",
                           tags="resource,db,tfvar",
                           types="str")

    aws_default_region = wf.optional("aws_default_region",
                                     default="eu-west-1",
                                     tags="tfvar,db,resource,tf_exec_env",
                                     types="str")

    wf.add_execgroup("config0-hub:::aws_storage::ecr_repo",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    records = wf.get_resource(
        name=ecr_repo,
        resource_type="ecr_repo",
        provider="aws",
        overlay_tfstate=False,
        match={"aws_account_id": os.environ["TARGET_AWS_ACCOUNT"]}
    )

    # Rerun must reproduce the owner's Terraform folder. Other schedules
    # reuse the repository without adding a shell command to the replay graph.
    owned = any(row.get("schedule_id") == wf.schedule_id and
                (row.get("source_method") == "terraform" or row.get("install_unconfirmed"))
                for row in records)
    if records and not owned:
        if any(not row.get("install_unconfirmed") for row in records):
            return
        # A failed install can still own a partial state. Never replace its row.
        if _get_ecr_repo(wf):
            return
        raise ValueError("ECR creation was not confirmed. Rerun the owning Run Workflow first.")

    values = None if records else _get_ecr_repo(wf)

    if values:
        inputargs = {
            "cluster": wf.cluster,
            "instance": wf.instance,
            "schedule_id": wf.schedule_id
        }

        values.update(inputargs)
        values.update({
            "provider": "aws",
            "source_method": "manual",
            "resource_type": "ecr_repo",
            "aws_account_id": os.environ["TARGET_AWS_ACCOUNT"],
        })

        _id = wf.get_hash_object(values)
        values["_id"] = _id
        values["id"] = _id

        # Record the existing repository inline with the computed ID. This emits no order.
        wf.record_resource(values=values)

        return

    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=ecr_repo,
        resource_type="ecr_repo"
    )

    tf.include(values={
        "aws_default_region": aws_default_region,
        "ecr_repo": ecr_repo,
    })

    tf.include(maps={"repository_uri": "repository_url"})
    tf.output(keys=["arn", "repository_uri"])

    wf.workflows.tf_executor.insert(display=True, **tf.get())
