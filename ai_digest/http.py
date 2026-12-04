"""Shared JSON HTTP transport."""
import sys
from time import sleep

import requests


def request_json(method, url, *, headers=None, params=None, data=None, timeout=30,
                 retry_503_delays=()):
    delays = iter(retry_503_delays)
    while True:
        response = requests.request(
            method, url, headers=headers, params=params, json=data, timeout=timeout
        )
        if response.status_code != 503:
            break
        delay = next(delays, None)
        if delay is None:
            break
        print(f"HTTP 503 from {url}. Retrying in {delay}s.", file=sys.stderr)
        sleep(delay)
    if not response.ok:
        raise RuntimeError(
            f"{method} request failed (HTTP {response.status_code}): {response.text[:300]}"
        )
    return response.json()
