"""Schéma du manifeste de profil LyuX — source unique de vérité.

Le manifeste est le document signé (Ed25519) qu'un poste client vérifie avant
d'appliquer un profil. Sa définition doit être **identique** côté serveur
(``profile_trust.py``) et côté client (``profile_manifest.py``) : c'est tout
l'objet de ce module.

Ce module ne valide rien par lui-même (pas de clé, pas d'appel réseau) — il
fournit les **constantes de schéma**. La validation vit chez chaque dépôt.
"""

from __future__ import annotations

import re
from typing import Any

SCHEMA_NAME: str = "lyux-profile-manifest"
SCHEMA_VERSION: int = 1

#: Profils livrés avec le système.
STABLE_PROFILES: frozenset[str] = frozenset({
    "standard",
    "nsi",
    "sciences",
    "multimedia",
    "atelier",
    "prof",
    "eleve",
})

#: Types d'artefacts qu'un manifeste a le droit d'invoquer.
ALLOWED_ARTIFACT_TYPES: frozenset[str] = frozenset({
    "deb",
    "apt-repository",
    "flatpak",
    "theme",
    "kde-config",
    "kiosk-config",
    "veyon-config",
    "ansible-playbook-signed",
    "lyux-asset",
    "config",
    "ansible",
})

#: Paquets Debian autorisés (allowlist stricte).
APPROVED_DEBIAN_PACKAGES: frozenset[str] = frozenset({
    "lyux-profile-standard",
    "lyux-profile-nsi",
    "lyux-profile-sciences",
    "lyux-profile-multimedia",
    "lyux-profile-atelier",
    "thonny",
    "geogebra",
    "veyon-service",
    "veyon-master",
    "firefox-esr-l10n-fr",
    "libreoffice-l10n-fr",
    "fonts-inter",
})

#: Flatpaks autorisés (allowlist stricte).
APPROVED_FLATPAKS: frozenset[str] = frozenset({
    "org.blender.Blender",
    "org.gimp.GIMP",
    "org.audacityteam.Audacity",
    "org.kde.krita",
})

#: Cycle de vie d'une application de profil.
APPLY_STATES: tuple[str, ...] = (
    "pending",
    "verifying",
    "downloading",
    "applying",
    "applied",
    "failed",
    "rolling_back",
)

#: Sources APT/Flatpak acceptées (allowlist stricte).
DEFAULT_APPROVED_SOURCES: tuple[str, ...] = (
    "https://deb.debian.org/",
    "https://flathub.org/",
    "https://github.com/Luux-Manchot/",
    "http://lyux-server",
    "https://lyux-server",
)

#: Empreinte attendue d'un artefact.
SHA256_RE: re.Pattern[str] = re.compile(r"^[0-9a-f]{64}$")

#: Caractères interdits dans les champs de commande (anti-injection).
FORBIDDEN_CHARS: tuple[str, ...] = (";", "|", "&", "`", "$(", "\n", "\r")

#: Champs obligatoires d'un manifeste valide.
REQUIRED_FIELDS: frozenset[str] = frozenset({
    "schema",
    "schema_version",
    "scope",
    "profile",
    "artifacts",
    "signature",
})

#: Champs qui doivent être présents dans ``scope``.
REQUIRED_SCOPE_FIELDS: frozenset[str] = frozenset({"role", "scope_id"})


def is_well_formed(manifest: dict[str, Any]) -> bool:
    """Vérifie la **forme** du manifeste (pas la signature).

    Renvoie ``False`` si un champ obligatoire manque ou si un type d'artefact
    n'est pas dans l'allowlist. Ne vérifie ni la signature ni les hashs :
    c'est le rôle du dépôt qui détient les clés.
    """
    if not isinstance(manifest, dict):
        return False
    if not REQUIRED_FIELDS.issubset(manifest.keys()):
        return False
    if manifest.get("schema") != SCHEMA_NAME:
        return False
    if manifest.get("schema_version") != SCHEMA_VERSION:
        return False

    scope = manifest.get("scope")
    if not isinstance(scope, dict) or not REQUIRED_SCOPE_FIELDS.issubset(scope.keys()):
        return False

    artifacts = manifest.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts:
        return False
    for artifact in artifacts:
        if not isinstance(artifact, dict):
            return False
        if artifact.get("type") not in ALLOWED_ARTIFACT_TYPES:
            return False
    return True
