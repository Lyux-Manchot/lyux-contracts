# LyuX Contracts

> **Le dictionnaire commun de LyuX OS.**
> Un dépôt minuscule (~300 lignes) qui contient **les définitions partagées** entre `lyux-server`, `lyux-desktop` et `os-builder`.

---

## 🤔 À quoi ça sert ?

Imaginez **3 pays** qui doivent se parler.

**Avant :** chacun tient **son propre dictionnaire**, copié-collé à une certaine date.

```
lyux-server/rbac.py            → rôles : admin, prof, eleve, technicien
lyux-desktop/.../constants.js  → rôles : admin, prof, eleve          ← « technicien » a disparu
lyux-admin-ui/.../constants.js → rôles : admin, prof, eleve, technicien, libellés différents
```

Résultat : l'interface dit **« Professeur »** à un endroit et **« Enseignant »** à un autre, un rôle existe côté serveur mais pas côté client, et personne ne s'en aperçoit avant la production.

**Après :** un **seul dictionnaire**, que les 3 dépôts consultent.

```
lyux-contracts/constants/roles.py   → la source unique de vérité
        ↑                ↑                ↑
   lyux-server      lyux-desktop      admin-ui
```

Si on ajoute un rôle, on le fait **une fois**, dans **un fichier**, et les 3 dépôts l'ont au prochain `git pull`.

---

## 📦 Contenu

| Fichier | Ce qu'il contient | Ce qu'il remplace |
|---|---|---|
| `schemas/profile_manifest.py` | Le schéma **Pydantic** d'un manifeste de profil (champs, types, validation, signature) | `profile_manifest.py` (desktop) **et** `profile_trust.py` (serveur), qui décrivent la même chose en deux endroits |
| `schemas/profile_manifest.d.ts` | L'équivalent **TypeScript** pour le front React | les types devinés à la main dans `admin-ui` |
| `constants/roles.py` | Rôles, permissions, libellés affichés | `rbac.py` (serveur) + les **2 `constants.js` divergents** (front) |
| `constants/env.py` | Noms de variables `LYUX_*`, chemins, ports, IPs, version Debian | les **31 variables éparpillées** dans 10 fichiers + le codage en dur |
| `VERSION` | **Une seule version** du produit | `0.6.3` / `0.6.4` / fallback `0.5.0-beta.1` qui dérivent |

**Règle absolue :** ce dépôt ne contient **aucune logique métier**, aucun serveur, aucun appel réseau, aucun test. **Que des définitions.**

---

## 🚫 Ce qu'il ne faut JAMAIS mettre ici

- Du code qui *fait* quelque chose (requêtes HTTP, écriture fichiers, appels DB)
- Des fonctions métier de l'un des 3 dépôts
- Des tests (chaque dépôt teste ses propres fichiers)

Si ça a besoin d'un `import requests`, **ça n'a pas sa place dans contracts**.

---

## 🔌 Installation

```bash
# Côté Python (lyux-server, lyux-desktop, os-builder)
pip install git+https://github.com/Luux-Manchot/lyux-contracts.git

# Dans requirements.txt
lyux-contracts @ git+https://github.com/Luux-Manchot/lyux-contracts.git
```

```bash
# Côté front (admin-ui) — les types TS sont copiés par la CI
npm install github:Luux-Manchot/lyux-contracts#types
```

---

## ✅ La règle des frontières

> **Un dépôt ne peut importer que `lyux-contracts` + ses propres fichiers. Jamais un dépôt voisin.**

### Avant (couplé)

```python
# lyux-desktop/tests/test_*.py  — IMPOSSIBLE à tester sans cloner lyux-server
import sys
sys.path.insert(0, "../../lyux-server/lyux-server-api/src")
from profile_trust import verify_manifest
```

### Après (autonome)

```python
# lyux-desktop/tests/test_*.py  — tourne seul, n'importe où
from lyux_schemas import verify_manifest
```

**Vérification rapide :**
```bash
grep -rn "lyux-server\|lyux-desktop\|os-builder" lyux-desktop/tests/   # doit donner 0
grep -rn "lyux-server\|lyux-desktop\|os-builder" os-builder/tests/      # doit donner 0
```

---

## 🧪 Pourquoi c'est bon pour les tests

Aujourd'hui, **les tests de `lyux-desktop` importent le code de `lyux-server`**.
Conséquences concrètes :

1. ❌ Impossible de lancer les tests d'un dépôt **sans cloner les 3**
2. ❌ Impossible de mettre une CI **par dépôt** (elle échoue faute de voisin)
3. ❌ Un changement dans l'API casse les tests du desktop **sans préavis**
4. ❌ L'état partagé entre dépôts a déjà produit **48 tests rouges d'ordre d'exécution**

Avec contracts : chaque dépôt est **100 % autonome**, sa CI tourne seule, et un changement de schéma se voit **immédiatement** (erreur de type à l'import) au lieu d'être découvert en production.

---

## 🗂️ Organisation

```
lyux-contracts/
├── README.md                  ← ce fichier
├── VERSION                    ← 0.6.5 (source unique de version)
├── pyproject.toml             ← packaging + mypy strict + ruff
├── src/lyux_contracts/
│   ├── __init__.py
│   ├── py.typed               ← marqueur de typage
│   ├── schemas/
│   │   ├── profile_manifest.py
│   │   └── profile_manifest.d.ts
│   └── constants/
│       ├── roles.py
│       └── env.py
└── tests/
    └── test_schemas.py        ← valide que les schémas sont bien formés
```

---

## 📈 Ce qui change une fois en place

| Avant | Après |
|---|---|
| 3 workflows CI copiés identiques | 1 seul `quality.yml` réutilisable (`workflow_call`) |
| 3 versions qui dérivent | 1 `VERSION` |
| Rôles dupliqués et divergents | 1 source |
| Tests d'un dépôt dépendant des 2 autres | Tests 100 % autonomes |
| Refactor transverse = 3 PR à synchroniser | Refactor transverse = 1 PR dans contracts + 3 mises à jour mineures |

---

## 📖 Contexte

Ce dépôt fait partie de la migration qualité du projet LyuX OS. Voir `PLAN_QUALITE_10_10.md` à la racine du workspace, **Niveau 0**.
