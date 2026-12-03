"""Typed client for Caraer's opt-in asynchronous bulk record edit."""

from __future__ import annotations

import json
from typing import Literal, cast

from typing_extensions import NotRequired, TypedDict

from caraer_client.api_client import ApiClient
from caraer_client.exceptions import ApiException
from caraer_client.models.bulk_edit_records_request import BulkEditRecordsRequest

_TASK_PATH = "/api/v2/records/bulk-tasks/{taskId}"
_TASK_MEDIA_TYPE = "application/vnd.caraer.bulk-task+json"

BulkTaskState = Literal[
    "QUEUED", "RUNNING", "CANCELLING", "SUCCEEDED",
    "COMPLETED_WITH_ERRORS", "FAILED", "CANCELLED",
]


class BulkTaskReceipt(TypedDict):
    taskId: str
    status: BulkTaskState
    statusUrl: str


class BulkTaskStatus(TypedDict):
    taskId: str
    status: BulkTaskState
    operation: Literal["BULK_EDIT"]
    objectName: str
    counts: dict[str, int]
    queuedAt: str
    updatedAt: str
    startedAt: NotRequired[str]
    finishedAt: NotRequired[str]
    resultExpiresAt: NotRequired[str]
    resultsUrl: NotRequired[str]
    pollAfterSeconds: NotRequired[int]
    reason: NotRequired[str]


class BulkTaskItem(TypedDict):
    index: int
    outcome: Literal["SUCCEEDED", "FAILED", "SKIPPED"]
    uuid: NotRequired[str]
    clientRef: NotRequired[str]
    created: NotRequired[bool]
    code: NotRequired[str]
    message: NotRequired[str]
    errors: NotRequired[list[dict[str, object]]]
    recordWriteOutcome: NotRequired[str]
    diagnosticId: NotRequired[str]


class BulkTaskPage(TypedDict):
    items: list[BulkTaskItem]
    nextCursor: NotRequired[int]


class BulkTasksApi:
    def __init__(self, api_client: ApiClient | None = None) -> None:
        self.api_client = api_client if api_client is not None else ApiClient.get_default()

    def submit_bulk_edit(
        self, object_name: str, body: BulkEditRecordsRequest, idempotency_key: str,
        *, ignore_errors: bool = False, timeout: float | None = None,
    ) -> BulkTaskReceipt:
        """Retry a lost response with the original key and body."""
        return cast(BulkTaskReceipt, self._request(
            "PUT", "/api/v2/records/{objectName}/bulk", {"objectName": object_name},
            [("execution", "async"), ("ignoreErrors", str(ignore_errors).lower())],
            body=body, idempotency_key=idempotency_key, timeout=timeout,
        ))

    def get_bulk_task(self, task_id: str, *, timeout: float | None = None) -> BulkTaskStatus:
        return cast(BulkTaskStatus, self._request("GET", _TASK_PATH, {"taskId": task_id}, timeout=timeout))

    def list_bulk_task_results(
        self, task_id: str, cursor: int = 0, limit: int = 50, *, timeout: float | None = None,
    ) -> BulkTaskPage:
        return cast(BulkTaskPage, self._request(
            "GET", _TASK_PATH + "/results", {"taskId": task_id},
            [("cursor", str(cursor)), ("limit", str(limit))], timeout=timeout,
        ))

    def cancel_bulk_task(self, task_id: str, *, timeout: float | None = None) -> BulkTaskReceipt:
        return cast(BulkTaskReceipt, self._request("POST", _TASK_PATH + "/cancel", {"taskId": task_id}, timeout=timeout))

    def _request(
        self, method: str, path: str, path_params: dict[str, str],
        query: list[tuple[str, str]] | None = None, *,
        body: BulkEditRecordsRequest | None = None, idempotency_key: str | None = None,
        timeout: float | None = None,
    ) -> object:
        serialized = self.api_client.param_serialize(
            method, path, path_params=path_params, query_params=query,
            body=body, auth_settings=["bearerAuth"], collection_formats={},
        )
        headers = serialized[2]
        required: dict[str, str] = {"Accept": "application/json"}
        if method == "PUT":
            required = {"Accept": _TASK_MEDIA_TYPE, "Content-Type": "application/json",
                        "Idempotency-Key": idempotency_key or ""}
        for name in list(headers):
            if name.lower() in {header.lower() for header in required}:
                del headers[name]
        headers.update(required)
        response = self.api_client.call_api(*serialized, _request_timeout=timeout)
        raw = response.read()
        if not 200 <= response.status < 300:
            raise ApiException.from_response(
                http_resp=response, body=raw.decode("utf-8", errors="replace"), data=None
            )
        if method == "PUT":
            media_type = response.headers.get("content-type", "").split(";", 1)[0].strip().lower()
            if response.status not in (200, 201) or media_type != _TASK_MEDIA_TYPE:
                raise ApiException(reason="Expected asynchronous bulk task receipt")
        result = json.loads(raw)["data"]
        if method == "PUT" and (not isinstance(result, dict) or not isinstance(result.get("taskId"), str)
                                or not isinstance(result.get("statusUrl"), str)):
            raise ApiException(reason="Expected asynchronous bulk task receipt")
        return result
