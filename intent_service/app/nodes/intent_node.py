import json
import re
from typing import Iterable

import requests

from app.clients.ollama_client import OllamaClient
from app.core.schemas import IntentResult


class IntentNode:
    def __init__(self):
        self.llm_client = OllamaClient()

    def process(self, message: str) -> IntentResult:
        ollama_result = self._predict_with_ollama(message)
        if ollama_result is not None:
            return ollama_result
        return self._predict_with_rules(message)

    def _predict_with_ollama(self, message: str) -> IntentResult | None:
        prompt = f"""Classify the banking customer message into one concise BANKING77-style snake_case intent.
Return JSON only with keys: intent, confidence, reason.

Examples of valid intents:
lost_or_stolen_card, card_swallowed, compromised_card, pin_blocked,
passcode_forgotten, transfer_not_received_by_recipient, failed_transfer,
declined_card_payment, request_refund, refund_not_showing_up,
transaction_charged_twice, verify_my_identity, activate_my_card,
apple_pay_or_google_pay, terminate_account, cash_withdrawal_not_recognised.

Customer message: {message}
JSON:"""
        try:
            raw_response = self.llm_client.generate(prompt)
            data = self._extract_json(raw_response)
            intent = self._normalize_intent(str(data.get("intent", "")))
            confidence = float(data.get("confidence", 0.85))
            reason = str(data.get("reason", "Predicted by Ollama"))
            if intent:
                return IntentResult(
                    intent=intent,
                    confidence=max(0.0, min(confidence, 1.0)),
                    reason=reason,
                )
        except (ValueError, KeyError, requests.RequestException) as exc:
            print(f"[Intent Ollama Fallback] {exc}")
        return None

    def _predict_with_rules(self, message: str) -> IntentResult:
        text = message.lower()
        rules: list[tuple[Iterable[str], str, float, str]] = [
            (
                ("swallowed", "atm ate", "nuốt thẻ", "thẻ bị nuốt"),
                "card_swallowed",
                0.9,
                "Matched card-swallowed emergency keywords.",
            ),
            (
                ("stolen card", "card was stolen", "lost card", "mất thẻ", "đánh cắp thẻ", "thẻ bị mất"),
                "lost_or_stolen_card",
                0.9,
                "Matched lost-or-stolen card keywords.",
            ),
            (
                ("fraud", "unauthorized", "not recognise", "not recognize", "giao dịch lạ", "không nhận ra", "lừa đảo"),
                "compromised_card",
                0.86,
                "Matched suspicious transaction or fraud keywords.",
            ),
            (
                ("pin", "passcode", "password", "mã pin", "mật khẩu", "khóa mã"),
                "pin_blocked",
                0.82,
                "Matched PIN or passcode support keywords.",
            ),
            (
                ("refund", "chargeback", "trừ hai lần", "trừ 2 lần", "hoàn tiền", "bị trừ đúp"),
                "request_refund",
                0.84,
                "Matched refund or duplicate-charge keywords.",
            ),
            (
                ("transfer", "bank transfer", "chuyển khoản", "chưa nhận tiền", "người nhận chưa"),
                "transfer_not_received_by_recipient",
                0.8,
                "Matched transfer tracking keywords.",
            ),
            (
                ("verify", "identity", "xác minh", "định danh", "nguồn tiền"),
                "verify_my_identity",
                0.8,
                "Matched identity verification keywords.",
            ),
            (
                ("activate", "kích hoạt"),
                "activate_my_card",
                0.78,
                "Matched card activation keywords.",
            ),
            (
                ("apple pay", "google pay", "ví điện tử"),
                "apple_pay_or_google_pay",
                0.78,
                "Matched digital wallet keywords.",
            ),
            (
                ("close account", "terminate", "đóng tài khoản", "hủy tài khoản"),
                "terminate_account",
                0.78,
                "Matched account termination keywords.",
            ),
        ]

        for keywords, intent, confidence, reason in rules:
            if any(keyword in text for keyword in keywords):
                return IntentResult(intent=intent, confidence=confidence, reason=reason)

        return IntentResult(
            intent="general_banking_support",
            confidence=0.55,
            reason="Fallback rule: no high-confidence intent keyword matched.",
        )

    @staticmethod
    def _extract_json(text: str) -> dict:
        match = re.search(r"\{.*\}", text, flags=re.DOTALL)
        if not match:
            raise ValueError("Ollama response did not contain a JSON object.")
        return json.loads(match.group(0))

    @staticmethod
    def _normalize_intent(intent: str) -> str:
        label = intent.strip().lower()
        label = re.sub(r"[^a-z0-9]+", "_", label)
        return re.sub(r"_+", "_", label).strip("_")
