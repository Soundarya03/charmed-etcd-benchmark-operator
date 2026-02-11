#!/usr/bin/env python3
# Copyright 2026 Canonical Ltd.
# See LICENSE file for licensing details.

"""Functions for managing and interacting with the workload.

The intention is that this module could be used outside the context of a charm.
"""

import logging
import os
import subprocess

import ops
from typing_extensions import override

from core.workload import WorkloadBase
from literals import CLIENT_CERT_PATH, CLIENT_KEY_PATH, CA_CERT_PATH

logger = logging.getLogger(__name__)


class EtcdBenchmarkWorkload(WorkloadBase):
    """Implementation of WorkloadBase for running on VMs."""

    def __init__(self):
        super().__init__()
        self.benchmark_tool = os.path.join(os.environ["CHARM_DIR"], "bin", "benchmark")

    @override
    def start(self) -> None:
        """Start the workload."""
        logger.info(f"Benchmarking tool should be available. Checking...")
        help_text = subprocess.run([self.benchmark_tool, "--help"], capture_output=True, check=True)
        logger.debug(f"Benchmark health check successful: {help_text.stdout}")

    def run(self, key_prefix: str, end_key: str, endpoints: str) -> str:
        """Run `benchmark txn-mixed` command"""
        logger.info(f"Preparing to run benchmark put command...")
        put_benchmark = subprocess.check_output([self.benchmark_tool,
                "txn-mixed",
                key_prefix,
                "--end-key", end_key,
                "--endpoints",
                endpoints,
                "--cert",
                CLIENT_CERT_PATH,
                "--key",
                CLIENT_KEY_PATH,
                "--cacert",
                CA_CERT_PATH])
        logger.info(f"Benchmark put command successful: {put_benchmark.decode("utf-8").strip()}")
        return put_benchmark.decode("utf-8").strip()

