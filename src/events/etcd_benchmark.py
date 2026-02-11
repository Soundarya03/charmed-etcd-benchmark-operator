#!/usr/bin/env python3
# Copyright 2026 Canonical Ltd.
# See LICENSE file for licensing details.

import logging
from pathlib import Path
from subprocess import CalledProcessError
from typing import TYPE_CHECKING

import ops
from ops import Object

if TYPE_CHECKING:
    from charm import CharmedEtcdBenchmarkOperatorCharm
from literals import ETCD_DATA_DIR, CLIENT_CERT_PATH, CLIENT_KEY_PATH

logger = logging.getLogger(__name__)


class EtcdBenchmarkEvents(Object):
    """Handle all base and etcd benchmark tool related events."""

    def __init__(self, charm: "CharmedEtcdBenchmarkOperatorCharm"):
        super().__init__(charm, key="etcd_benchmark_events")
        self.charm = charm

        # Core etcd benchmark charm events

        self.framework.observe(self.charm.on.start, self._on_start)
        self.framework.observe(self.charm.on.run_action, self._on_run_action)

    def _on_start(self, event: ops.StartEvent) -> None:
        """Handle start event."""
        self.charm.unit.status = ops.MaintenanceStatus("starting workload")
        self.charm.workload.start()
        self.charm.unit.status = ops.ActiveStatus()

    def _on_run_action(self, event: ops.ActionEvent):
        """Handle run action event."""
        if not self.charm.etcd_requires_events.etcd_relation:
            event.fail("The action can be run only after relation is created.")
            event.set_results({"ok": False})
            return

        uris = self.charm.etcd_requires_events.etcd_uris

        if not uris:
            event.fail("No uris available")
            event.set_results({"ok": False})
            return

        logger.info(f"Endpoints available for txn-mixed: {uris}") #TODO: debug log

        certs, private_key = self.charm.tls_events.certificates.get_assigned_certificates()
        cert = certs[0]
        # private_key = private_keys[0]
        if not cert or not private_key:
            event.fail("No certificate available")
            return

        # for cert in certs:
        Path(ETCD_DATA_DIR).mkdir(parents=True, exist_ok=True)
        Path(CLIENT_CERT_PATH).write_text(cert.certificate.raw)
        Path(CLIENT_KEY_PATH).write_text(private_key.raw)

        try:
            base_key = f"/{cert.certificate.common_name}/benchmark"
            end_key = f"/{cert.certificate.common_name}/benchmark0"
            logger.info(f"Base key: {base_key}")
            results = self.charm.workload.run(key_prefix=base_key, end_key=end_key, endpoints=uris)
            event.set_results({"results": results})
        except CalledProcessError as e:
            logger.error(e.stderr)
            event.set_results({"error": e.stderr})
            event.fail("Benchmark run failed. Check logs for more information.")
            return

            # if result := _put(uris, key, value):
            #     results[cert.certificate.common_name] = result
            # else:
            #     results[cert.certificate.common_name] = "Failed"

        # for common_name, result in results.items():
        #     if result == "Failed":
        #         event.set_results(
        #             {
        #                 "ok": False,
        #                 "results": json.dumps(results),
        #             }
        #         )
        #         event.fail(f"etcdctl put failed for certificate with common name: {common_name}")
        #         return
        # event.set_results(
        #     {
        #         "ok": True,
        #         "results": json.dumps(results),
        #     }
        # )