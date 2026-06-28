# 📝 TODO List App - Conteneurisation Docker

Une application full stack minimaliste pour démontrer la conteneurisation avec Docker et Docker Compose.

## 🏗️ Architecture

L'application est composée de **3 services conteneurisés** :
┌─────────────────────────────────────────────┐

│        Frontend (nginx)                     │

│        Port: 8000                           │

│        - Servir index.html                  │

│        - Proxy API vers le backend          │

└─────────────┬───────────────────────────────┘

│ (HTTP requests)

↓

┌─────────────────────────────────────────────┐

│        Backend (Flask - Python)             │

│        Port: 5000                           │

│        - API REST pour les tâches           │

│        - Connexion à MySQL                  │

└─────────────┬───────────────────────────────┘

│ (SQL queries)

↓

┌─────────────────────────────────────────────┐

│        Database (MySQL)                     │

│        Port: 3306                           │

│        - Table: tasks                       │

│        - Volume persistant                  │

└─────────────────────────────────────────────┘

## 📊 Technologies

| Service | Technologie | Version |
|---------|-------------|---------|
| Frontend | nginx | alpine |
| Backend | Python + Flask | 3.11 |
| Database | MySQL | 8.0 |
| Orchestration | Docker Compose | - |

## 🗂️ Structure du projet
todo-app/

├── docker-compose.yml           # Version développement (build local)

├── docker-compose-hub.yml       # Version production (images Docker HUB)

├── README.md                    # Cette documentation

├── frontend/

│   ├── Dockerfile

│   ├── index.html

│   └── nginx.conf

└── backend/

├── Dockerfile

├── app.py

└── requirements.txt

## 🚀 Démarrage rapide

### Prérequis
- Docker
- Docker Compose

### Lancer l'application

**Option 1 : Construire localement (développement)**
```bash
docker-compose up -d
```

**Option 2 : Utiliser les images Docker HUB (production)**
```bash
docker-compose -f docker-compose-hub.yml up -d
```

### Accéder à l'application
http://localhost:8000

### Arrêter l'application
```bash
docker-compose down
```

**Pour réinitialiser la base de données :**
```bash
docker-compose down -v
```

## 📡 API Endpoints

### Health Check
```bash
GET /health
```
Vérifie que le serveur et la base de données sont actifs.

### Récupérer toutes les tâches
```bash
GET /tasks
```

### Créer une tâche
```bash
POST /tasks
Content-Type: application/json

{
  "title": "Nouvelle tâche"
}
```

### Basculer l'état d'une tâche (réalisée/non réalisée)
```bash
PUT /tasks/{id}/toggle
```

### Supprimer une tâche
```bash
DELETE /tasks/{id}
```

## 🔧 Configuration

### Variables d'environnement (backend)

| Variable | Valeur par défaut | Description |
|----------|------------------|-------------|
| DB_HOST | db | Nom d'hôte de la base de données |
| DB_PORT | 3306 | Port MySQL |
| DB_USER | todouser | Utilisateur MySQL |
| DB_PASSWORD | todopass | Mot de passe MySQL |
| DB_NAME | tododb | Nom de la base de données |

### Volumes

| Nom | Point de montage | Utilisation |
|-----|-----------------|-------------|
| `todo_db_data` | `/var/lib/mysql` | Persistance des données MySQL |

### Réseau

Un réseau Docker personnalisé `todo_network` est créé pour sécuriser la communication entre les conteneurs.

## 🧪 Tests

### 1. Vérifier que les conteneurs tournent
```bash
docker-compose ps
```

### 2. Consulter les logs
```bash
docker-compose logs -f
# ou pour un service spécifique
docker-compose logs -f backend
```

### 3. Tester l'API avec curl
```bash
# Health check
curl http://localhost:5000/health

# Récupérer les tâches
curl http://localhost:5000/tasks

# Ajouter une tâche
curl -X POST http://localhost:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Test"}'

# Basculer une tâche (remplacer 1 par l'ID)
curl -X PUT http://localhost:5000/tasks/1/toggle

# Supprimer une tâche (remplacer 1 par l'ID)
curl -X DELETE http://localhost:5000/tasks/1
```

## 🐳 Images Docker HUB

Les images officielles sont disponibles sur Docker HUB :

- **Backend** : `skdotyml/simple-app-backend:latest`
- **Frontend** : `skdotyml/simple-app-frontend:latest`
- **Database** : `mysql:8.0` (image officielle)

Pour les utiliser directement :
```bash
docker-compose -f docker-compose-hub.yml up -d
```

## 🔐 Bonnes pratiques Docker appliquées

✅ **Conteneurs distincts** : Chaque service a son propre conteneur
✅ **Volumes persistants** : Les données MySQL sont sauvegardées
✅ **Réseau personnalisé** : Communication sécurisée entre conteneurs
✅ **Variables d'environnement** : Configuration externalisée
✅ **Health checks** : Vérification de l'état de la base de données
✅ **Dépendances** : Démarrage ordonné des services
✅ **Images légères** : `nginx:alpine` et `python:3.11-slim`
✅ **Docker Compose** : Orchestration simple et reproductible

## 📝 Groupe de projet

- **FODIL Hocine**
- **ALARFI Youssef**
- **AOUICI Amine**

---

**Application créée pour le projet de conteneurisation Docker - ESGI L2**
