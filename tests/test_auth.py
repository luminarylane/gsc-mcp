import pytest

import gsc_server


def test_missing_credentials_fails_without_a_google_api_call(monkeypatch):
    """A clean install must fail locally and explain how to configure auth."""
    monkeypatch.setattr(gsc_server, "SKIP_OAUTH", True)
    monkeypatch.setattr(gsc_server, "POSSIBLE_CREDENTIAL_PATHS", [])

    with pytest.raises(FileNotFoundError, match="Authentication failed"):
        gsc_server.get_gsc_service()
