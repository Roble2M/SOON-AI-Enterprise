import asyncio
import logging

from app.services.network_monitoring_service import (
    network_monitoring_service,
)


logger = logging.getLogger(__name__)


class NetworkMonitorWorker:

    def __init__(
        self,
        interval: int = 60,
        timeout: int = 2,
    ):
        self.interval = interval
        self.timeout = timeout
        self.running = False

    async def run(self):

        if self.running:
            logger.warning(
                "Network monitor worker is already running"
            )
            return

        self.running = True

        logger.info(
            "Network monitor worker started "
            "(interval=%ss, timeout=%ss)",
            self.interval,
            self.timeout,
        )

        try:

            while self.running:

                try:

                    result = (
                        network_monitoring_service
                        .check_all_devices(
                            timeout=self.timeout
                        )
                    )

                    logger.info(
                        "Network monitoring cycle completed: "
                        "%s devices checked",
                        result["total"],
                    )

                except Exception:

                    logger.exception(
                        "Network monitoring cycle failed"
                    )

                await asyncio.sleep(
                    self.interval
                )

        except asyncio.CancelledError:

            logger.info(
                "Network monitor worker cancelled"
            )

            raise

        finally:

            self.running = False

            logger.info(
                "Network monitor worker stopped"
            )

    def stop(self):

        self.running = False


network_monitor_worker = NetworkMonitorWorker()