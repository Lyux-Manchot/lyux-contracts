"""Contrat : les rôles sont cohérents d'un bout à l'autre du projet."""

from __future__ import annotations

import pytest

from lyux_contracts.constants.roles import (
    DEFAULT_PERMISSION_MATRIX,
    DEFAULT_ROLES,
    PERMISSION_KEYS,
    RBAC_SCHEMA,
    RBAC_SCHEMA_VERSION,
    ROLE_ALIASES,
    ROLE_LABELS,
    ROLE_TONES,
    SYSTEM_ROLE_IDS,
)

pytestmark = [pytest.mark.unit, pytest.mark.contract]

ROLE_IDS = ["admin", "technicien", "direction", "viesco", "enseignant", "eleve"]


def test_six_roles_systeme() -> None:
    assert [r["id"] for r in DEFAULT_ROLES] == ROLE_IDS


def test_priorites_decroissantes_et_uniques() -> None:
    priorities = [r["priority"] for r in DEFAULT_ROLES]
    assert priorities == sorted(priorities, reverse=True)
    assert len(set(priorities)) == len(priorities)


def test_system_role_ids() -> None:
    assert frozenset(ROLE_IDS) == SYSTEM_ROLE_IDS


def test_labels_courent_tous_les_roles() -> None:
    """Le bug d'origine : `technicien` manquait dans `Identite/constants.js`."""
    assert set(ROLE_LABELS) == SYSTEM_ROLE_IDS
    assert ROLE_LABELS["technicien"] == "Technicien"
    assert ROLE_LABELS["enseignant"] == "Professeur"


def test_tones_courent_tous_les_roles() -> None:
    assert set(ROLE_TONES) == SYSTEM_ROLE_IDS


def test_aliases_resolvent_vers_des_roles_valides() -> None:
    assert set(ROLE_ALIASES.values()) <= SYSTEM_ROLE_IDS


def test_matrice_couverte_par_tous_les_roles() -> None:
    """Chaque ligne de permissions porte exactement les 6 rôles."""
    for row in DEFAULT_PERMISSION_MATRIX:
        missing = SYSTEM_ROLE_IDS - set(row)
        assert not missing, f"{row['key']} sans rôle : {missing}"


def test_cles_de_permission_uniques() -> None:
    keys = [row["key"] for row in DEFAULT_PERMISSION_MATRIX]
    assert len(keys) == len(set(keys))
    assert len(PERMISSION_KEYS) == len(keys)


def test_admin_a_tout_et_eleve_presque_rien() -> None:
    for row in DEFAULT_PERMISSION_MATRIX:
        assert row["admin"] is True, row["key"]
        # `eleve` ne détient que la consultation du catalogue.
    eleve = {r["key"] for r in DEFAULT_PERMISSION_MATRIX if r["eleve"]}
    assert eleve == {"apps.view"}


def test_schema_versionne() -> None:
    assert RBAC_SCHEMA == "lyux-rbac-matrix"
    assert RBAC_SCHEMA_VERSION == 1
