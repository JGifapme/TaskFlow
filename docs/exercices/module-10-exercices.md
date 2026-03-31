# Module 10 : PWA et Deploiement - Exercices

## Preparation

```bash
git checkout starter/module-10
git checkout -b travail/module-10
```

## Exercice 1 : Manifest PWA

**Objectif** : Rendre l'application installable en tant que PWA.

### Etape 1 : Creer wwwroot/manifest.json

```json
{
  "name": "TaskFlow Pro",
  "short_name": "TaskFlow",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#ffffff",
  "theme_color": "#0d6efd",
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

### Etape 2 : Ajouter les meta tags dans Components/App.razor (dans `<head>`)

```html
<link rel="manifest" href="manifest.json" />
<meta name="theme-color" content="#0d6efd" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<link rel="apple-touch-icon" href="icon-192.png" />
```

**Resultat** : Le navigateur propose l'installation de l'application.

## Exercice 2 : Service Worker

**Objectif** : Ajouter le cache offline avec un service worker.

### Etape 1 : Creer wwwroot/service-worker.js

```javascript
const CACHE_NAME = 'taskflow-v1';
const URLS_TO_CACHE = [
  '/',
  '/css/app.css',
  '/manifest.json',
  '/icon-192.png'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(URLS_TO_CACHE))
  );
});

self.addEventListener('fetch', event => {
  event.respondWith(
    caches.match(event.request).then(response => response || fetch(event.request))
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys =>
      Promise.all(keys.filter(k => k !== CACHE_NAME).map(k => caches.delete(k)))
    )
  );
});
```

### Etape 2 : Enregistrer dans App.razor (avant `</body>`)

```html
<script>
  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/service-worker.js');
  }
</script>
```

**Resultat** : L'application fonctionne en mode hors ligne.

## Exercice 3 : Dockerfile multi-stage

**Objectif** : Conteneuriser l'application avec Docker.

### Etape 1 : Creer Dockerfile a la racine du projet

```dockerfile
# Build
FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src
COPY src/TaskFlow.Data/*.csproj TaskFlow.Data/
COPY src/TaskFlow.Web/*.csproj TaskFlow.Web/
RUN dotnet restore TaskFlow.Web/TaskFlow.Web.csproj

COPY src/TaskFlow.Data/ TaskFlow.Data/
COPY src/TaskFlow.Web/ TaskFlow.Web/
RUN dotnet publish TaskFlow.Web/TaskFlow.Web.csproj -c Release -o /app/publish

# Runtime
FROM mcr.microsoft.com/dotnet/aspnet:8.0
WORKDIR /app
COPY --from=build /app/publish .
EXPOSE 8080
ENV ASPNETCORE_URLS=http://+:8080
ENTRYPOINT ["dotnet", "TaskFlow.Web.dll"]
```

### Etape 2 : Creer .dockerignore

```
**/bin/
**/obj/
**/.git
**/*.db
```

**Resultat** : Dockerfile optimise avec build multi-stage.

## Exercice 4 : Build et run Docker

**Objectif** : Construire et lancer le conteneur.

### Etape 1 : Construire l'image

```bash
docker build -t taskflow-pro .
```

### Etape 2 : Lancer le conteneur

```bash
docker run -d -p 8080:8080 --name taskflow taskflow-pro
```

### Etape 3 : Verifier

Ouvrir http://localhost:8080 dans le navigateur.

```bash
docker logs taskflow
```

### Etape 4 : Arreter et nettoyer

```bash
docker stop taskflow
docker rm taskflow
```

**Resultat** : L'application tourne dans un conteneur Docker sur le port 8080.

## Verification finale

```bash
git add .
git diff module/10-deploiement
```
