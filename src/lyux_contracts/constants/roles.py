"""Rôles, permissions et libellés affichés — source unique.

Avant contracts, ces définitions existaient en **trois endroits divergents** :

* ``lyux-server/.../rbac.py``          → 6 rôles + matrice de permissions
* ``admin-ui/.../Utilisateurs/constants.js`` → libellés + teintes (avec ``technicien``)
* ``admin-ui/.../Identite/constants.js``     → libellés + teintes (**sans** ``technicien``,
  et ``enseignant`` affiché « Enseignant » au lieu de « Professeur »)

Ici, il n'y a qu'une réponse à chaque question.
"""

from __future__ import annotations

from typing import Any

RBAC_SCHEMA: str = "lyux-rbac-matrix"
RBAC_SCHEMA_VERSION: int = 1

# ---------------------------------------------------------------------------
# Rôles système
# ---------------------------------------------------------------------------

DEFAULT_ROLES: list[dict[str, Any]] = [
    {
        "id": "admin",
        "name": "Administrateur",
        "description": "Accès complet au serveur, aux comptes, aux profils et aux outils système",
        "priority": 100,
        "system": True,
    },
    {
        "id": "technicien",
        "name": "Technicien",
        "description": (
            "Maintenance du parc, postes, dépôts, profils globaux et diagnostic technique"
        ),
        "priority": 85,
        "system": True,
    },
    {
        "id": "direction",
        "name": "Direction",
        "description": "Pilotage de l'établissement, rapports consolidés et consultation du parc",
        "priority": 70,
        "system": True,
    },
    {
        "id": "viesco",
        "name": "Vie scolaire",
        "description": (
            "Suivi des élèves, classes, inscriptions et réinitialisation de mots de passe"
        ),
        "priority": 55,
        "system": True,
    },
    {
        "id": "enseignant",
        "name": "Professeur",
        "description": (
            "Classes, ressources pédagogiques, catalogue logiciel et verrouillage de séance"
        ),
        "priority": 40,
        "system": True,
    },
    {
        "id": "eleve",
        "name": "Élève",
        "description": "Poste personnel, profil élève et ressources de sa classe",
        "priority": 10,
        "system": True,
    },
]

SYSTEM_ROLE_IDS: frozenset[str] = frozenset(r["id"] for r in DEFAULT_ROLES)

ROLE_ALIASES: dict[str, str] = {
    "prof": "enseignant",
    "professeur": "enseignant",
    "teacher": "enseignant",
    "vie_scolaire": "viesco",
    "vie-scolaire": "viesco",
    "student": "eleve",
    "élèves": "eleve",
    "eleves": "eleve",
    "tech": "technicien",
    "administrator": "admin",
}

# Libellés affichés dans les interfaces. **Une seule orthographe.**
ROLE_LABELS: dict[str, str] = {r["id"]: r["name"] for r in DEFAULT_ROLES}

# Teinte UI associée à chaque rôle (palette admin-ui).
ROLE_TONES: dict[str, str] = {
    "admin": "violet",
    "technicien": "brand",
    "direction": "brand",
    "viesco": "warning",
    "enseignant": "success",
    "eleve": "neutral",
}

# ---------------------------------------------------------------------------
# Matrice de permissions
# ---------------------------------------------------------------------------

ROLE_IDS_ORDER: tuple[str, ...] = (
    "admin",
    "technicien",
    "direction",
    "viesco",
    "enseignant",
    "eleve",
)


def _row(key: str, feature: str, *flags: bool) -> dict[str, Any]:
    """Une ligne de la matrice : ``admin, technicien, direction, viesco,
    enseignant, eleve``, dans cet ordre."""
    values = dict(zip(ROLE_IDS_ORDER, flags, strict=True))
    return {"key": key, "feature": feature, **values}


DEFAULT_PERMISSION_MATRIX: list[dict[str, Any]] = [
    _row("dashboard.view", "Tableau de bord & indicateurs", True, True, True, True, False, False),
    _row(
        "parc.view",
        "Consulter le parc, bâtiments et salles",
        True,
        True,
        True,
        True,
        True,
        False,
    ),
    _row(
        "parc.manage",
        "Gérer bâtiments, salles, postes et Wake-on-LAN",
        True,
        True,
        False,
        False,
        False,
        False,
    ),
    _row(
        "parc.room_lock",
        "Verrouiller / piloter une séance en salle",
        True,
        True,
        False,
        True,
        True,
        False,
    ),
    _row(
        "parc.ssh_exec",
        "Exécuter des commandes SSH nominatives sur le parc",
        True,
        False,
        False,
        False,
        False,
        False,
    ),
    _row("apps.view", "Consulter le catalogue d'applications", True, True, True, True, True, True),
    _row(
        "apps.manage",
        "Ajouter et déployer des applications",
        True,
        True,
        False,
        False,
        False,
        False,
    ),
    _row(
        "profiles.view",
        "Consulter les profils globaux lycée",
        True,
        True,
        True,
        True,
        True,
        False,
    ),
    _row(
        "profiles.manage",
        "Configurer et affecter les profils globaux",
        True,
        True,
        False,
        False,
        False,
        False,
    ),
    _row(
        "releases.view",
        "Consulter les versions OS et le dépôt APT",
        True,
        True,
        True,
        False,
        False,
        False,
    ),
    _row(
        "releases.manage",
        "Signer, publier et révoquer des releases OS",
        True,
        True,
        False,
        False,
        False,
        False,
    ),
    _row("users.view", "Consulter les comptes et classes", True, True, True, True, True, False),
    _row(
        "users.manage",
        "Créer/modifier comptes, classes et mots de passe",
        True,
        False,
        False,
        True,
        False,
        False,
    ),
    _row(
        "roles.view",
        "Consulter les rôles et la matrice de permissions",
        True,
        True,
        True,
        False,
        False,
        False,
    ),
    _row(
        "roles.manage",
        "Créer des rôles et modifier les permissions",
        True,
        False,
        False,
        False,
        False,
        False,
    ),
    _row(
        "setup.manage",
        "Configurer l'établissement, les modules et le serveur",
        True,
        True,
        False,
        False,
        False,
        False,
    ),
    _row(
        "cockpit.access",
        "Accéder à la console système native (Cockpit)",
        True,
        True,
        False,
        False,
        False,
        False,
    ),
    _row(
        "sessions.multi",
        "Autoriser les sessions simultanées sur plusieurs postes",
        True,
        True,
        True,
        False,
        True,
        False,
    ),
]

# Clés de permissions, pour la validation et les tests.
PERMISSION_KEYS: frozenset[str] = frozenset(row["key"] for row in DEFAULT_PERMISSION_MATRIX)
