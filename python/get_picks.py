"""Fetch a licensed page from the PowerHouse Enterprise sports picks API."""

import os
import sys

import requests


def main() -> None:
    api_key = os.environ.get("POWERHOUSE_API_KEY")
    if not api_key:
        raise RuntimeError("Set POWERHOUSE_API_KEY in your server environment")

    base_url = os.environ.get(
        "POWERHOUSE_API_BASE_URL",
        "https://www.powerhouseaffiliates.com/api/v1",
    ).rstrip("/")

    response = requests.get(
        f"{base_url}/picks",
        headers={
            "Accept": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        params={
            "sport": "Soccer",
            "status": "upcoming",
            "limit": 10,
        },
        timeout=15,
    )

    body = response.json()
    if not response.ok:
        error = body.get("error", {})
        code = error.get("code", response.status_code)
        message = error.get("message", "Request failed")
        raise RuntimeError(f"{code}: {message}")

    print(body["data"])
    print(f"Request ID: {body['requestId']}", file=sys.stderr)
    print(
        f"Next cursor: {body['page'].get('nextCursor') or 'none'}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
