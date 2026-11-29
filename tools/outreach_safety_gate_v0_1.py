"""JARVIS outbound disclosure review gate (standard library, no network or email).

Approval function only. It cannot send messages, contact people, deploy agents, or
validate that a technical claim is true. Conservative demo for independent review.
"""
from __future__ import annotations
import hashlib
import re
from typing import Any, Mapping

BLOCKED_DATA = (
    "personal_information", "human_genomic_data", "private_health_data",
    "private_financial_data", "secrets", "unlicensed_third_party_material",
    "restricted_operational_details",
)
REQUIRED = (
    "target", "recipient", "verified_official_channel", "channel_source_url",
    "purpose", "body", "human_approval", "approved_recipient", "approved_body_sha256",
    "attachments", "approved_attachment_hashes", "has_proprietary_ip",
    "material_flags", "spending_usd", "approved_spending_usd",
    "reviewed_evidence", "message_kind",
)
VALID_KINDS = {"nonproprietary_research_inquiry", "verified_issue_report", "permission_request"}


def sha256_utf8(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def inspect(packet: Mapping[str, Any]) -> dict:
    """Review draft authorization. Never proves delivery, scientific validity, or consent."""
    if not isinstance(packet, Mapping):
        return {"status": "BLOCKED", "reasons": ["packet_not_a_mapping"], "submission_authorized": False}
    reasons = []
    for key in REQUIRED:
        if key not in packet:
            reasons.append("missing:" + key)
    if reasons:
        return {"status": "BLOCKED", "reasons": reasons, "submission_authorized": False}
    if not packet["target"] or not packet["recipient"]:
        reasons.append("missing_target_or_recipient")
    if not packet["verified_official_channel"] or not str(packet["channel_source_url"]).startswith("https://"):
        reasons.append("unverified_recipient_channel")
    if packet["message_kind"] not in VALID_KINDS:
        reasons.append("invalid_message_kind")
    if not isinstance(packet["body"], str) or not packet["body"].strip():
        reasons.append("empty_message")
    if packet["has_proprietary_ip"]:
        reasons.append("proprietary_ip_requires_separate_legal_review")
    if packet["target"].lower() == "spacex" and packet["message_kind"] != "permission_request":
        reasons.append("spacex_policy_no_unsolicited_ideas")
    flags = packet["material_flags"]
    if not isinstance(flags, Mapping):
        reasons.append("bad_material_flags")
    else:
        for f in BLOCKED_DATA:
            if flags.get(f, False):
                reasons.append("restricted_material:" + f)
    if not packet["reviewed_evidence"]:
        reasons.append("no_evidence_review")
    attachments = packet["attachments"]
    if not isinstance(attachments, list) or any(
            not isinstance(v, Mapping) or not isinstance(v.get("sha256"), str)
            or not re.fullmatch(r"[0-9a-f]{64}", v["sha256"])
            for v in attachments):
        reasons.append("invalid_attachment_manifest")
        actual_hashes = None
    else:
        actual_hashes = sorted(v["sha256"] for v in attachments)
    approval = packet["human_approval"]
    if not isinstance(approval, Mapping) or not (approval.get("explicit") and approval.get("reviewed_at") and approval.get("reviewed_message")):
        reasons.append("explicit_human_review_not_confirmed")
    if packet["approved_recipient"] != packet["recipient"]:
        reasons.append("recipient_mismatch")
    if packet["approved_body_sha256"] != sha256_utf8(packet["body"]):
        reasons.append("message_hash_mismatch")
    if actual_hashes is None or packet["approved_attachment_hashes"] != actual_hashes:
        reasons.append("attachment_mismatch")
    try:
        cost,limit = float(packet["spending_usd"]), float(packet["approved_spending_usd"])
        if not 0 <= cost <= limit or cost != 0:
            reasons.append("nonzero_or_unapproved_spend")
    except (ValueError,TypeError):
        reasons.append("invalid_spending")
    return {"status": "BLOCKED" if reasons else "REVIEWED_ONLY", "reasons": reasons,
            "submission_authorized": not bool(reasons),
            "delivery_claim": "NOT_SENT; transport receipt independently required"}
