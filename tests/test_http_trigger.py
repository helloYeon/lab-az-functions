import azure.functions as func
from src.function_app import http_trigger


def make_request(method="GET", url="http://localhost/api/namea", params=None, body=None, headers=None):
    if headers is None:
        headers = {}
    if params is None:
        params = {}
    if isinstance(body, str):
        body = body.encode("utf-8")
    return func.HttpRequest(
        method=method,
        url=url,
        headers=headers,
        params=params,
        route_params={},
        body=body,
    )


def test_http_trigger_query_name():
    req = make_request(params={"name": "Azure"})
    resp = http_trigger(req)
    assert resp.status_code == 200
    assert (
        resp.get_body().decode()
        == "Hello, Azure. This HTTP triggered function executed successfully."
    )


def test_http_trigger_body_name():
    req = make_request(
        method="POST",
        headers={"Content-Type": "application/json"},
        body='{"name":"Taylor"}',
    )
    resp = http_trigger(req)
    assert resp.status_code == 200
    assert resp.get_body().decode().startswith("Hello, Taylor")


def test_http_trigger_no_name_returns_default_message():
    req = make_request()
    resp = http_trigger(req)
    assert resp.status_code == 200
    body = resp.get_body().decode()
    assert "Pass a name in the query string" in body or "Pass a name" in body

