"""The request bodies the framework guides build, shared by both adapters. The session id, the
country, consent and privacy signals come from the server's context, never from the model."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..client import _contains_arrival_token
from ..rules import _effective_consent
from ..types import AixContext


def model_result(result: Mapping[str, Any]) -> dict[str, Any]:
    """Guard both tools even when the host supplies a custom client."""
    if _contains_arrival_token(result):
        return {"status": "skipped", "reason": "invalid_response"}
    return dict(result)


def intent_body(ctx: AixContext | Mapping[str, Any], task: Mapping[str, Any]) -> dict[str, Any]:
    body: dict[str, Any] = {"session_id": ctx["session_id"], "task": dict(task)}
    if ctx.get("country"):
        body["country"] = ctx["country"]
    # Intents carry an opt-out; "granted" goes on the handoff that follows the notice.
    signals = dict(ctx.get("privacy") or {})
    if _effective_consent(ctx) == "denied":
        signals["consent"] = "denied"
    if signals:
        body["privacy"] = signals
    return body


def handoff_body(ctx: AixContext | Mapping[str, Any], destination_url: str) -> dict[str, Any]:
    body: dict[str, Any] = {"session_id": ctx["session_id"], "destination_url": destination_url}
    consent = _effective_consent(ctx)
    if consent:
        body["consent"] = consent
    return body
