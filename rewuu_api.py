"""Small REST client for the Rewuu Feedback Forms public API.

Every call goes to a fixed base URL. No caller-supplied host, path prefix or
URL is accepted, so the plugin never fetches arbitrary destinations.
"""

import httpx

BASE_URL = "https://rewuu.com/api/rest/v1"
TIMEOUT_SECONDS = 30.0


class RewuuError(Exception):
    """A request to Rewuu failed, or Rewuu returned an error response."""


def _error_message(response: httpx.Response) -> str:
    try:
        payload = response.json()
    except ValueError:
        return f"Rewuu returned HTTP {response.status_code}."

    error = payload.get("error") if isinstance(payload, dict) else None
    if isinstance(error, dict):
        message = error.get("message") or error.get("code")
        if message:
            return str(message)
    return f"Rewuu returned HTTP {response.status_code}."


def request(
    method: str,
    path: str,
    api_key: str,
    *,
    params: dict | None = None,
    body: dict | None = None,
    idempotency_key: str | None = None,
):
    """Call one Rewuu REST endpoint and return the decoded JSON body."""
    if not api_key:
        raise RewuuError("No Rewuu API key was provided.")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Accept": "application/json",
    }
    if idempotency_key:
        headers["Idempotency-Key"] = idempotency_key

    try:
        with httpx.Client(timeout=TIMEOUT_SECONDS) as client:
            response = client.request(
                method,
                f"{BASE_URL}{path}",
                headers=headers,
                params=params,
                json=body,
            )
    except httpx.TimeoutException:
        raise RewuuError("The request to Rewuu timed out.") from None
    except httpx.HTTPError:
        # Do not echo transport details: they can carry request headers.
        raise RewuuError("Could not reach Rewuu.") from None

    if response.status_code >= 400:
        raise RewuuError(_error_message(response))

    if not response.content:
        return {}

    try:
        return response.json()
    except ValueError:
        raise RewuuError("Rewuu returned a response that was not JSON.") from None
