# Module 10 : PWA et Deploiement

## Workshop TaskFlow - Blazor .NET 8

---

## Objectifs du Module

- Transformer l'application en PWA
- Comprendre les Service Workers
- Implementer des strategies de cache
- Containeriser avec Docker
- Publier et deployer l'application
- Recapituler l'ensemble du workshop

---

## Qu'est-ce qu'une PWA ?

> **PWA** = Progressive Web App

Une application web qui se comporte comme une application native.

| Caracteristique | Web classique | PWA |
|----------------|---------------|-----|
| Installation | Non | Oui |
| Hors-ligne | Non | Oui |
| Notifications push | Non | Oui |
| Icone sur l'ecran | Non | Oui |
| Mise a jour | Automatique | Automatique |
| Store requis | Non | Non |

---

## PWA : Les 3 piliers

```
┌─────────────────────────────────────────┐
│              Progressive Web App         │
│                                         │
│  ┌───────────┐ ┌──────────┐ ┌────────┐ │
│  │ manifest  │ │ Service  │ │ HTTPS  │ │
│  │  .json    │ │ Worker   │ │        │ │
│  │           │ │          │ │        │ │
│  │ Identite  │ │ Cache &  │ │Securite│ │
│  │ de l'app  │ │ Offline  │ │        │ │
│  └───────────┘ └──────────┘ └────────┘ │
└─────────────────────────────────────────┘
```

---

## manifest.json

```json
{
  "name": "TaskFlow - Gestion de Taches",
  "short_name": "TaskFlow",
  "description": "Application de gestion de taches",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#ffffff",
  "theme_color": "#512bd4",
  "icons": [
    {
      "src": "icon-192.png",
      "sizes": "192x192",
      "type": "image/png"
    },
    {
      "src": "icon-512.png",
      "sizes": "512x512",
      "type": "image/png"
    }
  ]
}
```

---

## Integrer le manifest dans Blazor

```html
<!-- wwwroot/index.html ou _Host.cshtml -->
<head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />

    <!-- PWA -->
    <link rel="manifest" href="manifest.json" />
    <meta name="theme-color" content="#512bd4" />
    <link rel="apple-touch-icon" href="icon-192.png" />

    <title>TaskFlow</title>
</head>
```

Les proprietes cles du manifest :
- `display: standalone` : pas de barre d'adresse
- `start_url` : page de demarrage
- `theme_color` : couleur de la barre systeme

---

## Service Worker : Concept

Un **Service Worker** est un script JavaScript qui s'execute en arriere-plan, independamment de la page.

```
┌──────────┐     ┌────────────────┐     ┌──────────┐
│ Navigateur│────>│ Service Worker │────>│ Serveur  │
│          │     │                │     │          │
│          │<────│  Intercepte    │<────│          │
│          │     │  les requetes  │     │          │
│          │     │  Gere le cache │     │          │
└──────────┘     └────────────────┘     └──────────┘
```

---

## Cycle de vie du Service Worker

```
┌──────────┐    ┌──────────┐    ┌──────────┐
│ Install  │───>│ Activate │───>│  Fetch   │
│          │    │          │    │          │
│ Telecharge│    │ Nettoie  │    │Intercepte│
│ les       │    │ l'ancien │    │ chaque   │
│ ressources│    │ cache    │    │ requete  │
└──────────┘    └──────────┘    └──────────┘
```

---

## Service Worker : Installation

```javascript
// wwwroot/service-worker.js
const CACHE_NAME = 'taskflow-v1';
const ASSETS_TO_CACHE = [
    '/',
    '/css/app.css',
    '/js/app.js',
    '/icon-192.png',
    '/manifest.json'
];

// Evenement Install : mise en cache des ressources statiques
self.addEventListener('install', event => {
    event.waitUntil(
        caches.open(CACHE_NAME).then(cache => {
            console.log('Cache ouvert, ajout des ressources');
            return cache.addAll(ASSETS_TO_CACHE);
        })
    );
    self.skipWaiting(); // Activer immediatement
});
```

---

## Service Worker : Activation

```javascript
// Evenement Activate : nettoyage des anciens caches
self.addEventListener('activate', event => {
    event.waitUntil(
        caches.keys().then(cacheNames => {
            return Promise.all(
                cacheNames
                    .filter(name => name !== CACHE_NAME)
                    .map(name => {
                        console.log('Suppression ancien cache:', name);
                        return caches.delete(name);
                    })
            );
        })
    );
    self.clients.claim(); // Prendre le controle immediatement
});
```

---

## Service Worker : Fetch

```javascript
// Evenement Fetch : interception des requetes
self.addEventListener('fetch', event => {
    event.respondWith(
        caches.match(event.request).then(cached => {
            if (cached) {
                return cached;  // Reponse depuis le cache
            }
            return fetch(event.request).then(response => {
                // Mettre en cache la nouvelle reponse
                if (response.status === 200) {
                    const clone = response.clone();
                    caches.open(CACHE_NAME).then(cache => {
                        cache.put(event.request, clone);
                    });
                }
                return response;
            });
        })
    );
});
```

---

## Strategie : Cache First

Cherche d'abord dans le cache, puis le reseau.

```javascript
// Ideal pour : ressources statiques (CSS, JS, images)
self.addEventListener('fetch', event => {
    event.respondWith(
        caches.match(event.request)
            .then(cached => cached || fetch(event.request))
    );
});
```

```
Requete ──> Cache ? ──Oui──> Reponse du cache (rapide)
                │
                Non
                │
                └──> Reseau ──> Reponse du serveur
```

---

## Strategie : Network First

Cherche d'abord sur le reseau, cache en fallback.

```javascript
// Ideal pour : donnees dynamiques (API, pages)
self.addEventListener('fetch', event => {
    if (event.request.url.includes('/api/')) {
        event.respondWith(
            fetch(event.request)
                .then(response => {
                    const clone = response.clone();
                    caches.open(CACHE_NAME).then(cache => {
                        cache.put(event.request, clone);
                    });
                    return response;
                })
                .catch(() => caches.match(event.request))
        );
    }
});
```

```
Requete ──> Reseau ? ──OK──> Reponse (+ mise en cache)
                │
              Erreur
                │
                └──> Cache ──> Reponse hors-ligne
```

---

## Fonctionnement hors-ligne

```razor
@* Composant pour afficher le statut de connexion *@
<div class="connection-status">
    @if (estEnLigne)
    {
        <span class="badge bg-success">En ligne</span>
    }
    else
    {
        <span class="badge bg-warning">Hors ligne</span>
        <small>Les modifications seront synchronisees</small>
    }
</div>

@code {
    private bool estEnLigne = true;

    protected override async Task OnInitializedAsync()
    {
        // Detecter via JS Interop
        estEnLigne = await JS.InvokeAsync<bool>(
            "navigator.onLine");
    }
}
```

---

## Enregistrer le Service Worker

```html
<!-- A la fin de index.html -->
<script>
    if ('serviceWorker' in navigator) {
        navigator.serviceWorker.register('/service-worker.js')
            .then(reg => {
                console.log('Service Worker enregistre:', reg.scope);
            })
            .catch(err => {
                console.error('Erreur SW:', err);
            });
    }
</script>
```

Blazor WASM offre un template PWA integre :

```bash
dotnet new blazorwasm --pwa -o TaskFlow.Client
```

---

## Docker : Concepts fondamentaux

```
┌─────────────────────────────────────────────┐
│                  Docker                      │
│                                             │
│  Image         = Recette (lecture seule)     │
│  Container     = Plat prepare (en execution) │
│  Dockerfile    = Instructions de la recette  │
│  Registry      = Livre de recettes (Docker Hub)│
│                                             │
│  Image ──run──> Container                    │
│  Dockerfile ──build──> Image                 │
└─────────────────────────────────────────────┘
```

---

## Dockerfile pour Blazor .NET 8

```dockerfile
# Dockerfile
FROM mcr.microsoft.com/dotnet/aspnet:8.0 AS base
WORKDIR /app
EXPOSE 8080

FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src
COPY ["TaskFlow.csproj", "."]
RUN dotnet restore
COPY . .
RUN dotnet build -c Release -o /app/build

FROM build AS publish
RUN dotnet publish -c Release -o /app/publish

FROM base AS final
WORKDIR /app
COPY --from=publish /app/publish .
ENTRYPOINT ["dotnet", "TaskFlow.dll"]
```

---

## Multi-stage Build explique

```
Etape 1 : base (runtime leger)
┌─────────────────────────┐
│ aspnet:8.0 (~220 MB)    │  Image finale legere
└─────────────────────────┘

Etape 2 : build (SDK complet)
┌─────────────────────────┐
│ sdk:8.0 (~900 MB)       │  Compile le code
│ dotnet restore           │
│ dotnet build             │
└─────────────────────────┘

Etape 3 : publish
┌─────────────────────────┐
│ dotnet publish           │  Optimise pour production
└─────────────────────────┘

Etape 4 : final
┌─────────────────────────┐
│ base + fichiers publies  │  Image finale ~250 MB
│ (sans SDK !)             │  au lieu de ~900 MB
└─────────────────────────┘
```

---

## .dockerignore

```
# .dockerignore
**/.vs
**/.vscode
**/bin
**/obj
**/node_modules
**/.git
**/.gitignore
**/README.md
**/*.user
**/*.dbmdl
**/docker-compose*.yml
**/.dockerignore
**/Dockerfile
```

Empeche la copie de fichiers inutiles dans l'image Docker. Accelere le build et reduit la taille de l'image.

---

## Commandes Docker essentielles

```bash
# Construire l'image
docker build -t taskflow:latest .

# Lancer un conteneur
docker run -d -p 8080:8080 --name taskflow-app taskflow:latest

# Voir les conteneurs en cours
docker ps

# Voir les logs
docker logs taskflow-app

# Arreter le conteneur
docker stop taskflow-app

# Supprimer le conteneur
docker rm taskflow-app

# Lister les images
docker images
```

---

## Docker Compose (multi-conteneurs)

```yaml
# docker-compose.yml
version: '3.8'

services:
  api:
    build:
      context: ./TaskFlow.Api
      dockerfile: Dockerfile
    ports:
      - "5001:8080"
    environment:
      - ConnectionStrings__DefaultConnection=Data Source=/data/taskflow.db
    volumes:
      - db-data:/data

  web:
    build:
      context: ./TaskFlow.Web
      dockerfile: Dockerfile
    ports:
      - "5000:8080"
    depends_on:
      - api

volumes:
  db-data:
```

```bash
docker compose up -d
```

---

## Publication .NET

```bash
# Publication standard
dotnet publish -c Release -o ./publish

# Publication autonome (sans .NET installe sur le serveur)
dotnet publish -c Release -r linux-x64 --self-contained

# Publication en fichier unique
dotnet publish -c Release -r linux-x64 \
  --self-contained -p:PublishSingleFile=true

# Publication trimmee (taille reduite)
dotnet publish -c Release -r linux-x64 \
  --self-contained -p:PublishTrimmed=true
```

---

## Options de publication

| Option | Description |
|--------|------------|
| `-c Release` | Mode Release (optimise) |
| `-r linux-x64` | Runtime cible |
| `--self-contained` | Inclut le runtime .NET |
| `PublishSingleFile` | Un seul executable |
| `PublishTrimmed` | Supprime le code inutilise |
| `PublishReadyToRun` | Pre-compile (demarrage rapide) |

```xml
<!-- Dans .csproj -->
<PropertyGroup>
    <PublishSingleFile>true</PublishSingleFile>
    <SelfContained>true</SelfContained>
    <RuntimeIdentifier>linux-x64</RuntimeIdentifier>
</PropertyGroup>
```

---

## Deploiement sur Azure App Service

```bash
# Installer Azure CLI
# az login

# Creer un groupe de ressources
az group create --name rg-taskflow --location westeurope

# Creer un App Service Plan
az appservice plan create \
  --name plan-taskflow \
  --resource-group rg-taskflow \
  --sku B1 --is-linux

# Creer l'application web
az webapp create \
  --name taskflow-app \
  --resource-group rg-taskflow \
  --plan plan-taskflow \
  --runtime "DOTNETCORE:8.0"

# Deployer
az webapp deploy \
  --resource-group rg-taskflow \
  --name taskflow-app \
  --src-path ./publish.zip
```

---

## Deploiement Docker sur Azure

```bash
# Pousser l'image sur Docker Hub
docker tag taskflow:latest moncompte/taskflow:latest
docker push moncompte/taskflow:latest

# Deployer depuis Docker Hub sur Azure
az webapp create \
  --name taskflow-app \
  --resource-group rg-taskflow \
  --plan plan-taskflow \
  --deployment-container-image-name moncompte/taskflow:latest

# Ou utiliser Azure Container Registry
az acr create --name taskflowacr \
  --resource-group rg-taskflow --sku Basic

az acr build --registry taskflowacr \
  --image taskflow:latest .
```

---

## Variables d'environnement en production

```csharp
// Program.cs - Configuration selon l'environnement
var builder = WebApplication.CreateBuilder(args);

// Les variables d'environnement surchargent appsettings.json
// ASPNETCORE_ENVIRONMENT=Production
// ConnectionStrings__DefaultConnection=...
// Jwt__Secret=...

if (builder.Environment.IsProduction())
{
    // Forcer HTTPS
    builder.Services.AddHsts(options =>
    {
        options.MaxAge = TimeSpan.FromDays(365);
        options.IncludeSubDomains = true;
    });
}
```

```bash
# Docker : passer les variables
docker run -d \
  -e ASPNETCORE_ENVIRONMENT=Production \
  -e ConnectionStrings__DefaultConnection="Data Source=/data/app.db" \
  -p 8080:8080 taskflow:latest
```

---

## Checklist de deploiement

- [ ] Mode Release (`-c Release`)
- [ ] HTTPS configure
- [ ] Variables d'environnement (pas de secrets dans le code)
- [ ] Logs configures (Serilog, Application Insights)
- [ ] CORS restreint aux domaines de production
- [ ] Base de donnees migree
- [ ] Health checks configures
- [ ] .dockerignore a jour
- [ ] Politique de cache definie
- [ ] Tests passes

---

## Recapitulatif du Workshop

```
Module 1  : Fondamentaux C# et .NET
Module 2  : Composants Blazor
Module 3  : Formulaires et Validation
Module 4  : Navigation et Routage
Module 5  : Gestion d'etat
Module 6  : Injection de Dependances    ← Services et interfaces
Module 7  : EF Core et SQLite           ← Persistance des donnees
Module 8  : API REST                    ← Communication client/serveur
Module 9  : Authentification             ← Securite
Module 10 : PWA et Deploiement           ← Mise en production
```

---

## Architecture finale de TaskFlow

```
┌───────────────────────────────────────────────┐
│                 TaskFlow PWA                   │
│            (Blazor .NET 8)                     │
│  ┌─────────┐ ┌──────────┐ ┌───────────────┐  │
│  │Composants│ │Formulaires│ │ Service Worker│  │
│  │  Razor   │ │Validation │ │  (Cache/PWA) │  │
│  └────┬─────┘ └─────┬────┘ └───────────────┘  │
│       │             │                          │
│  ┌────▼─────────────▼────┐                     │
│  │    HttpClient + JWT    │                     │
│  └───────────┬───────────┘                     │
└──────────────┼─────────────────────────────────┘
               │ API REST
┌──────────────▼─────────────────────────────────┐
│            ASP.NET Core API                     │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐  │
│  │ Controllers │ │  Services  │ │   Auth     │  │
│  │             │ │  (DI)      │ │  (JWT)     │  │
│  └──────┬─────┘ └──────┬─────┘ └────────────┘  │
│         │              │                        │
│  ┌──────▼──────────────▼─────┐                  │
│  │   EF Core + SQLite        │                  │
│  └───────────────────────────┘                  │
└─────────────────────────────────────────────────┘
```

---

## Competences acquises

A l'issue de ce workshop, vous savez :

- Developper des **composants Blazor** interactifs
- Creer des **formulaires** avec validation
- Gerer la **navigation** et le **routage**
- Utiliser l'**injection de dependances**
- Persister les donnees avec **EF Core et SQLite**
- Creer et consommer des **API REST**
- Implementer l'**authentification JWT**
- Transformer l'app en **PWA**
- **Containeriser** et **deployer** avec Docker

---

## Pour aller plus loin

- **Blazor WASM** : execution cote client dans le navigateur
- **SignalR** : communication temps reel (notifications live)
- **gRPC** : alternative performante aux API REST
- **Blazor Hybrid** : applications desktop avec .NET MAUI
- **Micro-frontends** : architecture modulaire
- **CI/CD** : GitHub Actions, Azure DevOps
- **Tests** : bUnit pour les composants Blazor
- **Monitoring** : Application Insights, Prometheus

---

## Exercice final

1. Ajouter le `manifest.json` a l'application TaskFlow
2. Creer un Service Worker avec strategie Network First
3. Ecrire un `Dockerfile` multi-stage
4. Construire et tester l'image Docker localement
5. Publier l'application avec `dotnet publish`

**Bonus :** Deployer sur Azure App Service ou Docker Hub.

---

## Merci et felicitations !

Vous avez complete le **Workshop TaskFlow** !

Ressources utiles :
- [Documentation Blazor](https://learn.microsoft.com/aspnet/core/blazor)
- [Documentation EF Core](https://learn.microsoft.com/ef/core)
- [Documentation Docker](https://docs.docker.com)
- [MDN - Progressive Web Apps](https://developer.mozilla.org/docs/Web/Progressive_web_apps)

**Continuez a pratiquer et a construire des applications !**
