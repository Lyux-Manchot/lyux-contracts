"""Contrat : la forme du manifeste de profil est stable."""

from __future__ import annotations

from typing import Any

import pytest

from lyux_contracts.schemas.profile_manifest import (
    ALLOWED_ARTIFACT_TYPES,
    APPLY_STATES,
    DEFAULT_APPROVED_SOURCES,
    FORBIDDEN_CHARS,
    REQUIRED_FIELDS,
    REQUIRED_SCOPE_FIELDS,
    SCHEMA_NAME,
    SCHEMA_VERSION,
    SHA256_RE,
    STABLE_PROFILES,
    is_well_formed,
)

pytestmark = [pytest.mark.unit, pytest.mark.contract]


def _valid_manifest() -> dict[str, Any]:
    return {
        "schema": SCHEMA_NAME,
        "schema_version": SCHEMA_VERSION,
        "scope": {"role": "eleve", "scope_id": "B204"},
        "profile": "standard",
        "artifacts": [{"type": "deb", "name": "lyux-profile-standard", "version": "1.0"}],
        "signature": "a" * 64,
    }


def test_schema_identifie() -> None:
    assert SCHEMA_NAME == "lyux-profile-manifest"
    assert SCHEMA_VERSION == 1


def test_profil_valide_accepte() -> None:
    assert is_well_formed(_valid_manifest()) is True


def test_champs_obligatoires_declares() -> None:
    assert "schema" in REQUIRED_FIELDS
    assert "artifacts" in REQUIRED_FIELDS
    assert frozenset({"role", "scope_id"}) == REQUIRED_SCOPE_FIELDS


@pytest.mark.parametrize("missing", sorted(REQUIRED_FIELDS))
def test_champ_manquant_rejete(missing: str) -> None:
    manifest = _valid_manifest()
    del manifest[missing]
    assert is_well_formed(manifest) is False


def test_schema_inconnu_rejete() -> None:
    manifest = _valid_manifest()
    manifest["schema"] = "autre-schema"
    assert is_well_formed(manifest) is False


def test_version_inconnue_rejete() -> None:
    manifest = _valid_manifest()
    manifest["schema_version"] = 99
    assert is_well_formed(manifest) is False


def test_artefact_hors_allowlist_rejete() -> None:
    manifest = _valid_manifest()
    manifest["artifacts"] = [{"type": "curl-pipe-bash", "name": "x"}]
    assert is_well_formed(manifest) is False


def test_liste_artefacts_vide_rejete() -> None:
    manifest = _valid_manifest()
    manifest["artifacts"] = []
    assert is_well_formed(manifest) is False


def test_scope_incomplet_rejete() -> None:
    manifest = _valid_manifest()
    manifest["scope"] = {"role": "eleve"}
    assert is_well_formed(manifest) is False


def test_non_dict_rejete() -> None:
    assert is_well_formed([]) is False  # type: ignore[arg-type]


def test_allowlists_non_vides() -> None:
    assert STABLE_PROFILES
    assert ALLOWED_ARTIFACT_TYPES
    assert DEFAULT_APPROVED_SOURCES
    assert FORBIDDEN_CHARS


def test_cycle_de_vie_complet() -> None:
    assert APPLY_STATES[0] == "pending"
    assert APPLY_STATES[-1] == "rolling_back"
    assert "applied" in APPLY_STATES
    assert "failed" in APPLY_STATES


def test_sha256_regex() -> None:
    assert SHA256_RE.match("a" * 64) is not None
    assert SHA256_RE.match("A" * 64) is None  # minuscules uniquement
    assert SHA256_RE.match("a" * 63) is None


def test_caracteres_interdits() -> None:
    assert ";" in FORBIDDEN_CHARS
    assert "\n" in FORBIDDEN_CHARS
