import json
from http import HTTPStatus
from wsgiref.simple_server import make_server


def app(environ, start_response):
    if environ.get("PATH_INFO") != "/purchase":
        status = HTTPStatus.NOT_FOUND
        payload = {"message": "Not found"}
    elif environ.get("REQUEST_METHOD") != "POST":
        status = HTTPStatus.METHOD_NOT_ALLOWED
        payload = {"message": "Method not allowed"}
    else:
        try:
            length = int(environ.get("CONTENT_LENGTH") or 0)
            data = json.loads(environ["wsgi.input"].read(length))
        except (ValueError, json.JSONDecodeError):
            status = HTTPStatus.BAD_REQUEST
            payload = {"message": "Invalid JSON"}
        else:
            print("Purchase received:", data)
            status = HTTPStatus.CREATED
            payload = {
                "message": "Purchase submitted successfully!",
                "data": data,
            }

    body = json.dumps(payload).encode("utf-8")
    start_response(
        f"{status.value} {status.phrase}",
        [("Content-Type", "application/json"), ("Content-Length", str(len(body)))],
    )
    return [body]


if __name__ == "__main__":
    with make_server("127.0.0.1", 5000, app) as server:
        server.serve_forever()
