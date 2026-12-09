"""Contrat : la configuration d'infrastructure est unique et cohérente."""

from __future__ import annotations

import re

import pytest

from lyux_contracts.constants.env import (
    ALL_ENV_VARS,
    DEBIAN_CODENAME,
    DEBIAN_ISO_URL,
    DEBIAN_ISO_VERSION,
    LAB_NETWORK,
    PATHS,
    PORTS,
    PRODUCTION_NETWORK,
    PRODUCTION_SERVER,
    read_version,
)

pytestmark = [pytest.mark.unit, pytest.mark.contract]


def test_variables_lyux_prefixees() -> None:
    assert ALL_ENV_VARS
    for name in ALL_ENV_VARS:
        assert name.startswith("LYUX_"), name


def test_noms_de_variables_uniques() -> None:
    """Corrige l'historique LYUX_STATE_FILE / LYUX_ENROLLMENT_STATE : 2 noms,
    un même fichier. Les noms doivent rester distincts et non répétés."""
    assert len(ALL_ENV_VARS) == len(set(ALL_ENV_VARS))


def test_chemins_absolus() -> None:
    for key, value in PATHS.items():
        assert value.startswith("/"), f"{key} = {value}"


def test_chemin_enrollment_unique() -> None:
    assert PATHS["enrollment_src"] == "/opt/lyux/apps/enrollment/src"


def test_ports_uniques() -> None:
    values = list(PORTS.values())
    assert len(values) == len(set(values))
    for port in values:
        assert 1 <= port <= 65535


def test_debian_iso_url_coherente() -> None:
    assert DEBIAN_ISO_VERSION in DEBIAN_ISO_URL
    assert DEBIAN_ISO_URL.endswith(f"debian-{DEBIAN_ISO_VERSION}-amd64-netinst.iso")
    assert DEBIAN_CODENAME in ("trixie", "bookworm", "bullseye")


def test_plans_reseau_distincts() -> None:
    """Le labo (192.168.100.x) et la prod (192.168.10.x) ne doivent pas chevaucher."""
    assert PRODUCTION_NETWORK != LAB_NETWORK
    assert PRODUCTION_SERVER.startswith("192.168.10.")
    assert re.match(r"^192\.168\.10\.\d+$", PRODUCTION_SERVER)


def test_read_version_ne_crash_pas() -> None:
    version = read_version()
    assert isinstance(version, str)
    assert version
