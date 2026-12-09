"""Chemins, variables d'environnement et constantes d'infrastructure.

Une seule définition pour shell, Python et PowerShell. Plus aucune valeur
codée en dur à 48 endroits différents.
"""

from __future__ import annotations

import os
from pathlib import Path

# ---------------------------------------------------------------------------
# Version
# ---------------------------------------------------------------------------

#: Source unique de version du produit. Lue par lyux-server, lyux-desktop,
#: os-builder et le front. Ne plus jamais coder ``0.5.0-beta.1`` en dur.
VERSION_FILE = Path(__file__).resolve().parents[3] / "VERSION"


def read_version() -> str:
    """Retourne la version du produit (fallback ``0.0.0-dev``)."""
    try:
        return VERSION_FILE.read_text(encoding="utf-8").strip()
    except OSError:
        return "0.0.0-dev"


# ---------------------------------------------------------------------------
# Variables d'environnement
# ---------------------------------------------------------------------------

#: Toutes les variables ``LYUX_*`` lues par les applications, avec leur nom
#: canonique. Corriger l'historique ``LYUX_STATE_FILE`` / ``LYUX_ENROLLMENT_STATE``
#: qui pointent vers le même fichier sous deux noms.
ENV_VARS: dict[str, str] = {
    "server_url": "LYUX_SERVER_URL",
    "enrollment_state": "LYUX_ENROLLMENT_STATE",
    "state_file": "LYUX_STATE_FILE",
    "api_url": "LYUX_API_URL",
    "auth_secret": "LYUX_AUTH_SECRET",
    "domain": "LYUX_DOMAIN",
    "profile_state_file": "LYUX_PROFILE_STATE_FILE",
    "trusted_keys_file": "LYUX_TRUSTED_KEYS_FILE",
    "active_profile_dir": "LYUX_ACTIVE_PROFILE_DIR",
    "backup_profile_dir": "LYUX_BACKUP_PROFILE_DIR",
    "profile_log": "LYUX_PROFILE_LOG",
    "enrolled_file": "LYUX_ENROLLED_FILE",
    "client_id_file": "LYUX_CLIENT_ID_FILE",
    "first_boot_flag": "LYUX_FIRST_BOOT_FLAG",
    "maintenance_conf": "LYUX_MAINTENANCE_CONF",
    "maintenance_log": "LYUX_MAINTENANCE_LOG",
    "net_log": "LYUX_NET_LOG",
    "oobe_log": "LYUX_OOBE_LOG",
    "oobe_exit_on_enroll": "LYUX_OOBE_EXIT_ON_ENROLL",
    "version_file": "LYUX_VERSION_FILE",
    "tls_cert_sha": "LYUX_TLS_CERT_SHA",
    "approved_sources": "LYUX_APPROVED_SOURCES",
    "ssh_ca_pub": "LYUX_SSH_CA_PUB",
    "ssh_sudoers": "LYUX_SSH_SUDOERS",
    "sshd_dropin": "LYUX_SSHD_DROPIN",
    "revoked_tokens": "LYUX_REVOKED_TOKENS",
    "static_conf": "LYUX_STATIC_CONF",
    "require_root_password": "LYUX_REQUIRE_ROOT_PASSWORD",
}

# ---------------------------------------------------------------------------
# Chemins système (poste client)
# ---------------------------------------------------------------------------

OPT_APPS: str = "/opt/lyux/apps"
OPT_ENROLLMENT_SRC: str = f"{OPT_APPS}/enrollment/src"
OPT_LYUX: str = "/opt/lyux"
VAR_LYUX: str = "/var/lib/lyux"
LOG_LYUX: str = "/var/log"
ETC_LYUX: str = "/etc/lyux"
SAMBA_HOMES: str = "/srv/samba/homes"
VERSION_PATH: str = f"{OPT_LYUX}/VERSION"

#: Chemins absolus répétés dans le code → un seul endroit.
PATHS: dict[str, str] = {
    "opt_apps": OPT_APPS,
    "enrollment_src": OPT_ENROLLMENT_SRC,
    "opt_lyux": OPT_LYUX,
    "var_lyux": VAR_LYUX,
    "log_lyux": LOG_LYUX,
    "etc_lyux": ETC_LYUX,
    "samba_homes": SAMBA_HOMES,
    "version": VERSION_PATH,
    "enrollment_state": f"{VAR_LYUX}/enrollment-state.json",
    "profile_state": f"{VAR_LYUX}/profile-state.json",
    "active_profile": f"{VAR_LYUX}/active-profile",
    "backup_profile": f"{VAR_LYUX}/backup-profile",
    "trusted_keys": f"{ETC_LYUX}/trusted-public-keys.json",
}

# ---------------------------------------------------------------------------
# Réseau & infra
# ---------------------------------------------------------------------------

#: Plan de réseau du lycée (LAN de production).
PRODUCTION_NETWORK: str = "192.168.10.0/24"
PRODUCTION_GATEWAY: str = "192.168.10.1"
PRODUCTION_SERVER: str = "192.168.10.10"

#: Plan de réseau du labo de test (Vagrant/VirtualBox).
LAB_NETWORK: str = "192.168.100.0/24"
LAB_SERVER: str = "192.168.100.10"

#: Ports des services. Une seule source, partagée avec les fixtures de test.
PORTS: dict[str, int] = {
    "api": 8000,
    "admin_ui": 8087,
    "hub": 8086,
    "cockpit": 9090,
    "apt_cacher": 3142,
    "glpi": 8082,
    "samba": 445,
    "ldap": 389,
}

SERVER_URL: str = os.environ.get(ENV_VARS["server_url"], "http://lyux-server")
DOMAIN: str = os.environ.get(ENV_VARS["domain"], "lyux.lan")

# ---------------------------------------------------------------------------
# Versions logicielles
# ---------------------------------------------------------------------------

#: Version de Debian cible. Codée en dur dans 6 fichiers aujourd'hui.
DEBIAN_RELEASE: str = "13"
DEBIAN_CODENAME: str = "trixie"
DEBIAN_ISO_VERSION: str = "13.8.0"
DEBIAN_ISO_URL: str = (
    "https://cdimage.debian.org/debian-cd/current/amd64/iso-cd/"
    f"debian-{DEBIAN_ISO_VERSION}-amd64-netinst.iso"
)

DESKTOP_SESSION: str = "plasma6-x11"

ALL_ENV_VARS: tuple[str, ...] = tuple(ENV_VARS.values())
