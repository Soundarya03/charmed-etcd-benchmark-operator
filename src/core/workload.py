#!/usr/bin/env python3
# Copyright 2026 Canonical Ltd.
# See LICENSE file for licensing details.

import logging
import socket
import subprocess
from abc import abstractmethod, ABC
from typing import List

logger = logging.getLogger(__name__)

class WorkloadBase(ABC):
    """Base interface for common workload operations."""

    @abstractmethod
    def start(self) -> None:
        """Start the workload service."""
        pass

    # @abstractmethod
    # def alive(self) -> bool:
    #     """Check if the workload is running.
    #
    #     Returns:
    #         bool: True if the workload is running, False otherwise.
    #     """
    #     pass
    #
    # @abstractmethod
    # def is_reachable(self, host: str, port: int) -> bool:
    #     """Check if the workload has started and is listening on the client port.
    #
    #     Returns:
    #         bool: True if the workload is up, False otherwise.
    #     """
    #
    # @abstractmethod
    # def stop(self) -> None:
    #     """Stop the workload service."""
    #     pass
    #
    # @abstractmethod
    # def restart(self) -> None:
    #     """Restart the workload service."""
    #     pass
    #
    # @abstractmethod
    # def exec(self, command: List[str]) -> str:
    #     """Run a command on the workload substrate."""
    #     pass
    #
    # @abstractmethod
    # def disable_service(self) -> None:
    #     """Disable the systemd service."""
    #     pass
    #
    # @abstractmethod
    # def enable_service(self) -> None:
    #     """Enable the systemd service."""
    #     pass
    #
    # @abstractmethod
    # def disable_database(self) -> None:
    #     """Stop the workload and disable the service."""
    #     pass
    #
    # @abstractmethod
    # def enable_database(self) -> None:
    #     """Enable the service and start the workload."""
    #     pass
    #
    # def get_public_ip(self) -> str | None:
    #     """Get the Public IP address of the current unit."""
    #     cmd = "unit-get public-address"
    #     try:
    #         output = subprocess.run(
    #             cmd,
    #             check=True,
    #             text=True,
    #             shell=True,
    #             capture_output=True,
    #             timeout=10,
    #         )
    #     except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
    #         logger.error(f"Error executing command '{cmd}': {e}")
    #         return None
    #
    #     if output.returncode != 0:
    #         return None
    #
    #     return output.stdout.strip()
    #
    # def get_private_ip(self) -> str:
    #     """Get the Private IP address of the current unit."""
    #     cmd = "unit-get private-address"
    #     try:
    #         output = subprocess.run(
    #             cmd,
    #             check=True,
    #             text=True,
    #             shell=True,
    #             capture_output=True,
    #             timeout=10,
    #         )
    #         if output.returncode == 0:
    #             return output.stdout.strip()
    #     except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
    #         logger.error(f"Error executing command '{cmd}': {e}")
    #
    #     return socket.gethostbyname(socket.gethostname())
    #
    # def get_host_mapping(self) -> dict[str, str]:
    #     """Collect hostname mapping for current unit.
    #
    #     Returns:
    #         dict[str, str]: Dict of string keys 'hostname', 'private_ip', 'public_ip' and their values
    #     """
    #     hostname = socket.gethostname()
    #     private_ip = self.get_private_ip()
    #     public_ip = self.get_public_ip() or ""
    #     if not private_ip:
    #         raise ValueError("Could not get private IP address of the unit.")
    #
    #     return {"hostname": hostname, "private_ip": private_ip, "public_ip": public_ip}
    #
    # @abstractmethod
    # def memory_size(self) -> int:
    #     """Get the total memory size of the system in Bytes.
    #
    #     Returns:
    #         int: The total memory size in Bytes.
    #     """
    #     pass
    #
    # @abstractmethod
    # def data_storage_size(self) -> int:
    #     """Get the size of the data storage in Bytes.
    #
    #     Returns:
    #         int: The size of the data storage in Bytes.
    #     """
    #     pass
    #
    # @abstractmethod
    # def get_db_file_size(self) -> int:
    #     """Get the size of the etcd database file in Bytes.
    #
    #     Returns:
    #         int: The size of the etcd database file in Bytes.
    #     """
    #     pass
    #
    # @abstractmethod
    # def is_lxd_cloud(self) -> bool:
    #     """Check if the workload is running in an LXD cloud environment.
    #
    #     Returns:
    #         bool: True if running in LXD cloud, False otherwise.
    #     """
    #     pass
    #
    # @abstractmethod
    # def data_storage_attached(self) -> bool:
    #     """Check if the data storage is attached.
    #
    #     Returns:
    #         bool: True if data storage is attached, False otherwise.
    #     """
    #     pass