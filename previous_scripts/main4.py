"""Utilities for retrieving weather data from a remote API.

This module performs network I/O using the requests library to fetch weather
information for a given city identifier. The function herein returns the
parsed JSON payload for successful (HTTP 200) responses and raises ValueError
for non-200 responses.

Notes and side effects:
- Performs a synchronous HTTP GET (network I/O).
- May raise requests.RequestException for connectivity issues or timeouts.
- Assumes the remote endpoint returns JSON when status code == 200.
"""
import requests  # HTTP client used to perform the GET request


def get_weather(city):
    """Fetch weather data for the provided city identifier.

    Parameters
    ----------
    city : str
        City identifier or path segment appended to the API endpoint. This value
        is interpolated directly into the URL and should be URL-safe.

    Returns
    -------
    dict
        Parsed JSON payload returned by the API when the response status is 200.

    Raises
    ------
    ValueError
        Raised when the HTTP response status code is not 200.

    Side effects and assumptions
    ----------------------------
    - Performs network I/O via requests.get.
    - Does not perform retries, schema validation, or URL encoding of `city`.
    - Callers should handle requests.RequestException for network-related errors
    - and ValueError for non-200 HTTP responses.
    """
    # Perform the HTTP GET request to the weather API endpoint for `city`.
    # `response` holds the full Response object from requests (status_code, headers, content).
    response = requests.get(f"https://api.weather.com/v1/{city}")

    # If the API indicates success (HTTP 200), parse and return the JSON body.
    # Assumes response.json() returns a dict-like object representing the payload.
    if response.status_code == 200:
        return response.json()
    else:
        # Non-200 responses are surfaced as ValueError to signal failure to callers.
        raise ValueError("Could not fetch weather data")