"""Valida o laboratório: o app vulnerável cai, o corrigido resiste.

Rode com:  python -m pytest -v   (dentro desta pasta)
"""
import pytest

import app
import app_fixed

PAYLOADS = ["admin' --", "' OR '1'='1", "' OR 1=1 --", "admin'/*"]


@pytest.fixture
def vulnerable():
    return app.create_db()


@pytest.fixture
def fixed():
    return app_fixed.create_db()


def test_legitimate_login_works_in_both(vulnerable, fixed):
    assert app.login(vulnerable, "admin", "S3nh@Forte!")
    assert app_fixed.login(fixed, "admin", "S3nh@Forte!")


def test_wrong_password_rejected_in_both(vulnerable, fixed):
    assert not app.login(vulnerable, "admin", "errada")
    assert not app_fixed.login(fixed, "admin", "errada")


def test_vulnerable_app_is_bypassed(vulnerable):
    assert app.login(vulnerable, "admin' --", "qualquer")


@pytest.mark.parametrize("payload", PAYLOADS)
def test_fixed_app_resists_injection_in_username(fixed, payload):
    assert not app_fixed.login(fixed, payload, "qualquer")


@pytest.mark.parametrize("payload", PAYLOADS)
def test_fixed_app_resists_injection_in_password(fixed, payload):
    assert not app_fixed.login(fixed, "admin", payload)


def test_password_not_stored_in_plain_text(fixed):
    hashes = [r[0] for r in fixed.execute("SELECT password_hash FROM users")]
    assert all("S3nh@Forte!" not in h and "outra-senha-123" not in h for h in hashes)
