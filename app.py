"""Expose a credential-free Cloud Run fixture with one intentional repair target."""

from __future__ import annotations

import json
import logging
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

logging.basicConfig(level=logging.INFO)
LOGGER = logging.getLogger("fix-flow-v2-fixture")


def unit_price(total: int, quantity: int) -> int:
    """Return the integer unit price for a completed order."""
    if quantity == 0:
        return 0
    return total // quantity


class Handler(BaseHTTPRequestHandler):
    """Serve health and deterministic incident endpoints."""

    def do_GET(self) -> None:  # noqa: N802 - BaseHTTPRequestHandler contract
        if self.path == "/health":
            self._json(200, {"status": "ok"})
            return
        if self.path == "/boom":
            try:
                value = unit_price(100, 0)
            except Exception:
                LOGGER.exception("order unit-price calculation failed")
                self._json(500, {"error": "calculation_failed"})
                return
            self._json(200, {"unitPrice": value})
            return
        self._json(404, {"error": "not_found"})

    def log_message(self, format: str, *args: object) -> None:
        """Route access logs through structured Cloud Run stderr collection."""
        LOGGER.info(format, *args)

    def _json(self, status: int, payload: dict[str, object]) -> None:
        body = json.dumps(payload, separators=(",", ":")).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main() -> None:
    """Listen on the Cloud Run supplied port."""
    port = int(os.environ.get("PORT", "8080"))
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()  # noqa: S104


if __name__ == "__main__":
    main()
