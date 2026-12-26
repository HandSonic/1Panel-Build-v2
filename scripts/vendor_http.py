"""Retry temporary server errors before a vendor response is consumed."""
import sys
import time
from urllib.error import HTTPError
from urllib.request import build_opener


def open_vendor_get(request, redirect_handler, *, timeout):
    opener = build_opener(redirect_handler)
    for delay in (1, 2):
        try:
            return opener.open(request, timeout=timeout)
        except HTTPError as error:
            if error.code not in (500, 502, 503, 504):
                raise
            error.close()
            print(f'Vendor GET returned HTTP {error.code}, retrying in {delay}s', file=sys.stderr)
            time.sleep(delay)
    return opener.open(request, timeout=timeout)
