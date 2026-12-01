"""RBAC: has_permission checks, unknown roles deny."""

from src.security.rbac import has_permission


def test_granted_and_denied():
    assert has_permission("manager", "write:document")
    assert not has_permission("employee", "write:document")
    assert has_permission("administrator", "admin")


def test_unknown_role_denies():
    assert has_permission("ghost", "read:document") is False
