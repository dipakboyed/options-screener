from __future__ import annotations

from datetime import date
from unittest.mock import Mock

import pytest
import requests

from agent.providers.factory import _FallbackOptionsProvider
from agent.providers.public_provider import PublicOptionsProvider


def test_public_api_error_log_omits_request_and_response_secrets(monkeypatch):
    secret = "sensitive-api-secret"
    logger = Mock()
    provider = PublicOptionsProvider(logger, {}, log_dir=".")

    class ErrorResponse:
        status_code = 500
        text = secret

        @staticmethod
        def raise_for_status():
            raise requests.HTTPError("request failed")

    monkeypatch.setattr(requests, "request", lambda **kwargs: ErrorResponse())

    with pytest.raises(requests.HTTPError):
        provider._request_json("POST", "/token", payload={"secret": secret})

    assert secret not in repr(logger.error.call_args)
    logger.error.assert_called_once_with(
        "Public API request failed method=%s path=%s status=%s",
        "POST",
        "/token",
        500,
    )


def test_fallback_warning_omits_provider_exception_details():
    secret = "sensitive-api-secret"
    logger = Mock()
    primary = Mock()
    primary.get_options_expirations.side_effect = RuntimeError(secret)
    secondary = Mock()
    secondary.get_options_expirations.return_value = [date(2026, 12, 31)]
    provider = _FallbackOptionsProvider(primary, secondary, logger)

    assert provider.get_options_expirations("TEST") == [date(2026, 12, 31)]

    assert secret not in repr(logger.warning.call_args)
    assert secret not in provider.fallback_events[0]
