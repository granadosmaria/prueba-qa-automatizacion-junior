import jsonschema
import os
import time

import requests


BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://jsonplaceholder.typicode.com",
)
TIMEOUT_SECONDS = 10


def test_get_post_returns_200_and_json():
    response = requests.get(
        f"{BASE_URL}/posts/1",
        timeout=TIMEOUT_SECONDS,
    )

    assert response.status_code == 200
    assert response.headers.get("Content-Type", "").startswith(
        "application/json"
    )


def test_post_creates_post_with_dynamic_data():
    payload = {
        "title": f"QA-{time.time_ns()}",
        "body": "Prueba técnica QA",
        "userId": 1,
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=payload,
        timeout=TIMEOUT_SECONDS,
    )

    assert response.status_code == 201
    assert response.headers.get("Content-Type", "").startswith(
        "application/json"
    )

    created_post = response.json()
    assert created_post["title"] == payload["title"]
    assert created_post["body"] == payload["body"]
    assert created_post["userId"] == payload["userId"]
    assert "id" in created_post


def test_get_nonexistent_post_returns_404():
    response = requests.get(
        f"{BASE_URL}/posts/999999",
        timeout=TIMEOUT_SECONDS,
    )

    assert response.status_code == 404
    assert response.headers.get("Content-Type", "").startswith(
        "application/json"
    )
    assert response.json() == {}


def test_get_post_matches_json_schema():
    response = requests.get(
        f"{BASE_URL}/posts/1",
        timeout=TIMEOUT_SECONDS,
    )

    assert response.status_code == 200

    post_schema = {
        "type": "object",
        "required": ["userId", "id", "title", "body"],
        "properties": {
            "userId": {"type": "integer"},
            "id": {"type": "integer"},
            "title": {"type": "string"},
            "body": {"type": "string"},
        },
        "additionalProperties": False,
    }

    jsonschema.validate(
        instance=response.json(),
        schema=post_schema,
    )


def test_get_post_response_is_under_1_5_seconds():
    response = requests.get(
        f"{BASE_URL}/posts/1",
        timeout=TIMEOUT_SECONDS,
    )

    latency_seconds = response.elapsed.total_seconds()
    print(f"GET /posts/1 latency: {latency_seconds:.3f} seconds")

    assert response.status_code == 200
    assert latency_seconds < 1.5, (
        f"Response took {latency_seconds:.3f}s; expected less than 1.5s"
    )