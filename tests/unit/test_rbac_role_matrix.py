"""RBAC: five roles with a monotone permission ladder."""

from src.security.rbac import ROLES, get_role


def test_five_roles():
    assert set(ROLES) == {"student", "employee", "manager", "professor", "administrator"}


def test_permission_ladder():
    student = ROLES["student"].permissions
    employee = ROLES["employee"].permissions
    manager = ROLES["manager"].permissions
    admin = ROLES["administrator"].permissions
    assert student == employee
    assert student < manager
    assert manager < admin
    assert "admin" in admin and "admin" not in manager


def test_unknown_role_is_none():
    assert get_role("superuser") is None
