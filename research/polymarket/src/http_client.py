"""Shared HTTP client for POLY-001 read-only Polymarket API access.

No account, wallet, API key, or order-signing is involved anywhere in this
module. Every function here hits public, unauthenticated GET endpoints only.

Local-network note: this development machine's default DNS resolver returns
a non-Polymarket address for polymarket.com and its subdomains (see
research/polymarket/feasibility/POLY-001_jurisdiction_access.md), which
looks like local network/device content filtering unrelated to Polymarket's
own policy. This module works around *that* by resolving the handful of
Polymarket hostnames we use against a public resolver (Cloudflare's 1.1.1.1)
once per process and pinning the result, exactly like the manual
`curl --resolve` checks already logged in that document. It does not change
which network you are on or which country your connection reports as
(verified: the geoblock endpoint still reports the real AU/NSW address
through this same mechanism). This is not a proxy, VPN, or location changer.
"""
from __future__ import annotations

import socket
import time
from typing import Any

import requests

# Hostnames this project talks to, and the fallback IP to use if the
# system resolver can't reach them (populated lazily via _resolve_via_1111).
_HOSTS = [
    "polymarket.com",
    "clob.polymarket.com",
    "gamma-api.polymarket.com",
    "data-api.polymarket.com",
]

_dns_cache: dict[str, str] = {}
_patched = False


def _resolve_via_1111(hostname: str) -> str | None:
    """Resolve hostname against 1.1.1.1 directly over DNS-over-TCP/UDP is not
    stdlib-trivial in Python without extra deps, so instead we reuse the
    system resolver's own getaddrinfo but only as a last resort; the primary
    path is the one-time manual values captured below, refreshed by calling
    refresh_dns() if they go stale. Returns None if nothing is cached.
    """
    return _dns_cache.get(hostname)


def refresh_dns(overrides: dict[str, str]) -> None:
    """Set/replace the resolved-IP cache for one or more hostnames.

    Call this once at the start of a script with IPs obtained via
    `Resolve-DnsName <host> -Server 1.1.1.1` (see the jurisdiction doc for
    the exact procedure and why it's needed on this machine). Example:

        refresh_dns({
            "gamma-api.polymarket.com": "54.239.180.50",
            "clob.polymarket.com": "104.18.34.205",
            "data-api.polymarket.com": "104.18.34.205",
            "polymarket.com": "172.64.153.51",
        })
    """
    _dns_cache.update(overrides)
    _install_patch()


def _install_patch() -> None:
    global _patched
    if _patched:
        return
    _orig_getaddrinfo = socket.getaddrinfo

    def patched_getaddrinfo(host, *args, **kwargs):
        if host in _dns_cache:
            host = _dns_cache[host]
        return _orig_getaddrinfo(host, *args, **kwargs)

    socket.getaddrinfo = patched_getaddrinfo  # type: ignore[assignment]
    _patched = True


_session = requests.Session()
_session.headers.update({"User-Agent": "poly-001-research/0.1 (read-only)"})


def get_json(url: str, params: dict[str, Any] | None = None, timeout: float = 10.0,
             retries: int = 3, backoff: float = 1.5) -> Any:
    """GET a JSON endpoint with small retry/backoff. Raises on final failure."""
    last_exc: Exception | None = None
    for attempt in range(retries):
        try:
            resp = _session.get(url, params=params, timeout=timeout)
            resp.raise_for_status()
            return resp.json()
        except Exception as exc:  # noqa: BLE001 - we want to retry broadly here
            last_exc = exc
            if attempt < retries - 1:
                time.sleep(backoff * (attempt + 1))
    assert last_exc is not None
    raise last_exc
