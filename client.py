import json
import urllib.error
import urllib.parse
import urllib.request

from config import API_KEY, BASE_URL


def _build_url(path, params=None):
    base = BASE_URL if BASE_URL.endswith("/") else f"{BASE_URL}/"
    url = urllib.parse.urljoin(base, path.lstrip("/"))
    if params:
        query = urllib.parse.urlencode(
            {k: v for k, v in params.items() if v is not None},
            doseq=True,
        )
        if query:
            url = f"{url}?{query}"
    return url


def request(method, path, params=None, body=None, headers=None, timeout=30):
    if not API_KEY:
        raise RuntimeError("VISION_ONE_API_KEY is not set")

    url = _build_url(path, params=params)
    req_headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json",
    }

    data = None
    if body is not None:
        req_headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")

    if headers:
        req_headers.update(headers)

    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            content = resp.read()
            if not content:
                return resp.status, None
            return resp.status, json.loads(content.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        error_body = exc.read()
        detail = error_body.decode("utf-8", "ignore")
        raise RuntimeError(f"HTTP {exc.code}: {detail}") from None
