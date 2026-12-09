"""Définitions partagées de LyuX OS — source unique de vérité.

Ce package ne contient **aucune logique métier** : que des définitions
constantes, des schémas de données et des libellés. Voir le README.
"""

from lyux_contracts.constants.env import *  # noqa: F403
from lyux_contracts.constants.roles import (
    DEFAULT_PERMISSION_MATRIX,
    DEFAULT_ROLES,
    ROLE_ALIASES,
    ROLE_LABELS,
    ROLE_TONES,
    SYSTEM_ROLE_IDS,
)
from lyux_contracts.schemas.profile_manifest import (
    ALLOWED_ARTIFACT_TYPES,
    APPLY_STATES,
    SCHEMA_NAME,
    SCHEMA_VERSION,
    STABLE_PROFILES,
)

__version__ = "0.6.5"

__all__ = [
    "ALLOWED_ARTIFACT_TYPES",
    "APPLY_STATES",
    "DEFAULT_PERMISSION_MATRIX",
    "DEFAULT_ROLES",
    "ROLE_ALIASES",
    "ROLE_LABELS",
    "ROLE_TONES",
    "SCHEMA_NAME",
    "SCHEMA_VERSION",
    "STABLE_PROFILES",
    "SYSTEM_ROLE_IDS",
    "__version__",
]
