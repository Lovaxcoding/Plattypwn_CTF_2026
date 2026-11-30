# Plattypwn CTF 2026 — Writeups

Résumé des challenges du CTF Plattypwn 2026.

---

## Table des matières

- [Structure du dépôt](#structure-du-dépôt)
- [Catégories et challenges](#catégories-et-challenges)
  - [Crypto — crypto-ronsrevenge](#crypto--crypto-ronsrevenge)
  - [Misc — misc-bishbashbosh](#misc--misc-bishbashbosh)
  - [OSINT](#osint)
  - [Pwn — fullpwn-flacksafety](#pwn--fullpwn-flacksafety)
- [Outils utilisés](#outils-utilisés)
- [Remédiation générale](#remédiation-générale)
- [Avertissement](#avertissement)
- [Auteur](#auteur)

---

## Structure du dépôt

```text
Plattypwn_2026/
├── crypto/                  Cryptographie
│   ├── crypto-ronsrevenge/  Challenge oracle de keystream
│   └── crypto.ronsrevenge.zip
├── misc/                    Divers
│   ├── misc-bishbashbosh/   Challenge shell
│   ├── misc.bishbashbosh.zip
│   ├── exploit.py
│   └── test.py
├── OSINT/                   Renseignement en sources ouvertes
│   ├── osint-movingpictures/
│   ├── osint-signpost/
│   ├── web/
│   └── notes.txt
├── pwn/                     Exploitation binaire / FullPwn
│   └── fullpwn-flacksafety/
├── pp2026-vpn.conf          Configuration VPN du CTF (ne pas publier)
└── README.md
```

---

## Catégories et challenges

### Crypto — `crypto-ronsrevenge`

Oracle de chiffrement par flux (keystream). Le serveur expose un oracle
qui permet de récupérer le préfixe du keystream, à combiner avec les
axes (`axis1.txt`, `axis2.txt`) pour reconstruire le message.

**Fichiers :**

| Fichier | Rôle |
|---|---|
| `server.py` | Serveur de l'oracle |
| `oracle.txt` | Trace d'interaction avec l'oracle |
| `keystream_prefix.txt` | Préfixe de keystream récupéré |
| `axis1.txt`, `axis2.txt` | Données auxiliaires |
| `analyse_data.py` | Analyse des données collectées |
| `analyser.py` | Script d'analyse principal |
| `collect_axe.py` | Collecte des axes |
| `Dockerfile`, `compose.yaml` | Environnement reproductible |

**Méthode :**

1. Lancer le serveur via `docker compose up`.
2. Interroger l'oracle pour récupérer le préfixe du keystream.
3. Croiser avec les axes pour retrouver le message clair.

---

### Misc — `misc-bishbashbosh`

Challenge shell autour d'un serveur minimaliste exposant un service
en Bash.

**Fichiers :**

| Fichier | Rôle |
|---|---|
| `server.sh` | Logique du service |
| `entrypoint.sh` | Point d'entrée du conteneur |
| `Dockerfile`, `compose.yml` | Reproduction locale |
| `exploit.py` | Script d'exploitation |
| `test.py` | Tests |

**Reproduction :**

```bash
cd misc/misc-bishbashbosh
docker compose up --build
```

---

### OSINT

Deux challenges de géolocalisation et de recherche ouverte.

#### `osint-movingpictures`

À partir d'une image (`place.jpg`), retrouver le lieu exact. Les notes
de travail sont dans `notes.txt`.

#### `osint-signpost`

Identifier un panneau (`signpost.jpg`), croiser les indices visuels
(texte du panneau, architecture, végétation, orientation du soleil)
pour localiser le lieu.

#### Dossier `web/`

Scripts auxiliaires pour l'OSINT web :

- `bet.py` — automatisation de recherche
- `script.py` — script principal
- `cookies.txt` — cookies de session

#### Annexe

- `f21de641-7c4f-41e9-83e4-154bc58dd398.jfif` — image fournie en complément

---

### Pwn — `fullpwn-flacksafety`

Machine complète (FullPwn) : chaîne d'exploitation depuis l'accès
initial jusqu'à `root`.

**Fichiers :**

| Fichier | Rôle |
|---|---|
| `foothold.md` | Étapes de l'accès initial |
| `shadow.txt` | Extrait de `/etc/shadow` récupéré |
| `README.md` | Writeup complet de la machine |

**Chaîne d'exploitation :**

```text
Reconnaissance (nmap)
  → Service vulnérable identifié
    → Accès initial (foothold)
      → Énumération locale
        → Élévation de privilèges
          → root
```

---

## Outils utilisés

### Crypto

- Python (`pycryptodome`, `sympy`)
- Analyse de flux binaires
- Docker pour la reproduction

### Misc

- Docker et `docker compose`
- Scripts Bash et Python

### OSINT

- Recherche d'image inversée (Google, Yandex, Bing)
- Google Maps et Street View
- `exiftool` pour les métadonnées EXIF
- Croisement d'indices géographiques

### Pwn

- `nmap`, `gobuster`, `ffuf`
- `hydra`, `john`, `hashcat`
- Scripts Python d'exploitation

---

## Remédiation générale

Enseignements transverses tirés des challenges.

### Crypto

- Un oracle qui fuit un préfixe de keystream compromet l'ensemble du
  chiffrement.
- Les chiffrements par flux doivent générer un keystream **non
  observable** et **non réutilisable** (nonce unique par message).
- Ne jamais exposer d'oracle de chiffrement sans limite de requêtes
  ni filtrage.

### Misc

- Les scripts shell exposés doivent valider et filtrer toutes les
  entrées.
- Éviter `eval`, `bash -c` sur entrée utilisateur, et les
  interpolations non échappées.
- Restreindre les binaires disponibles dans l'environnement exposé.

### OSINT

- Les métadonnées EXIF (GPS, modèle d'appareil, horodatage) sont
  exploitables : les retirer avant publication.
- Les détails visuels (panneaux, architecture, végétation, ombres)
  permettent une géolocalisation précise.
- Flouter les éléments identifiants avant de publier une photo.

### FullPwn

- Appliquer le principe du moindre privilège.
- Patcher les services exposés et désactiver les comptes par défaut.
- Surveiller les journaux et segmenter le réseau.
- Ne jamais stocker de credentials en clair (`/etc/shadow` doit être
  protégé en lecture).

---

## Avertissement

Ce dépôt contient des writeups et scripts réalisés dans le cadre d'un
CTF **autorisé**. Aucune technique présentée ici ne doit être utilisée
sur des systèmes sans autorisation écrite préalable.

Le fichier `pp2026-vpn.conf` contient des credentials VPN et **ne doit
jamais être publié**. Il est exclu via `.gitignore`.

---

## Auteur

**kryptonite** — Plattypwn CTF 2026

---

## Licence

Contenu publié à des fins éducatives. 
