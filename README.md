# TaskFlow Pro — Workshop Blazor Full Stack .NET 8

**Guide Complet | 40 heures | IFAPME X75/X77**

Application PWA collaborative de gestion de taches construite module par module.

## Stack Technique

- **Langage** : C# / .NET 8
- **Frontend** : Blazor Server (interactif)
- **Backend** : ASP.NET Core API
- **Base de donnees** : Entity Framework Core + SQLite
- **Auth** : JWT (JSON Web Tokens)
- **PWA** : Service Worker + Manifest
- **Deploiement** : Docker

## Structure des Branches

| Branche | Description |
|---------|-------------|
| `main` | Version finale complete |
| `starter/module-01` | Point de depart Module 1 |
| `module/01-csharp-dotnet` | Code complet fin Module 1 |
| `starter/module-02` | Point de depart Module 2 |
| `module/02-poo-collections` | Code complet fin Module 2 |
| `starter/module-03` | Point de depart Module 3 |
| `module/03-intro-blazor` | Code complet fin Module 3 |
| `starter/module-04` | Point de depart Module 4 |
| `module/04-composants-avances` | Code complet fin Module 4 |
| `starter/module-05` | Point de depart Module 5 |
| `module/05-formulaires-validation` | Code complet fin Module 5 |
| `starter/module-06` | Point de depart Module 6 |
| `module/06-injection-dependances` | Code complet fin Module 6 |
| `starter/module-07` | Point de depart Module 7 |
| `module/07-efcore-sqlite` | Code complet fin Module 7 |
| `starter/module-08` | Point de depart Module 8 |
| `module/08-api-rest` | Code complet fin Module 8 |
| `starter/module-09` | Point de depart Module 9 |
| `module/09-authentification` | Code complet fin Module 9 |
| `starter/module-10` | Point de depart Module 10 |
| `module/10-deploiement` | Code complet fin Module 10 |

## Modules Disponibles

### Module 1 : Introduction a C# et .NET 8
**Branche** : `module/01-csharp-dotnet`

- 3 projets console fonctionnels
- HelloWorld : Variables, types, couleurs, interaction utilisateur
- CarteVisite : Classes, Models, Services, validation email/telephone
- Calculatrice : TimeSpan, DateTime, menu interactif, 6 fonctions de calcul

### Module 2 : POO Avancee et Collections
**Branche** : `module/02-poo-collections`

- Architecture 3 couches (Domain, Services, Console)
- TaskFlow.Domain : Models (Tache, Categorie, Tag, Utilisateur) + Enums
- TaskFlow.Services : CRUD, recherche LINQ, statistiques, export JSON/CSV
- TaskFlow.Console : Application complete de gestion de taches avec menu interactif

### Module 3 : Introduction a Blazor
**Branche** : `module/03-intro-blazor`

- Projet TaskFlow.Web (Blazor Server)
- Pages : Accueil (dashboard), Taches (liste filtrable), Statistiques, A propos
- Layout avec sidebar et navigation (NavLink, routing)
- Directives Blazor : @page, @inject, @bind, @onclick, @foreach, @if
- CSS custom complet sans dependance externe

### Module 4 : Composants Blazor Avances
**Branche** : `module/04-composants-avances`

- Composants reutilisables : TaskCard, TaskList, SearchBar, PrioriteBadge, StatutBadge
- [Parameter] et [EditorRequired] pour les proprietes de composant
- EventCallback\<T\> pour la communication parent-enfant
- CSS isolation par composant (.razor.css)
- Vue grille/table switchable

### Module 5 : Formulaires et Validation
**Branche** : `module/05-formulaires-validation`

- EditForm avec DataAnnotationsValidator
- InputText, InputTextArea, InputSelect, InputDate
- ValidationMessage et ValidationSummary
- DataAnnotations sur le modele (Required, StringLength)
- Page de creation/modification de taches avec navigation par route

### Module 6 : Injection de Dependances et Services
**Branche** : `module/06-injection-dependances`

- Interfaces : ITacheService, IExportService
- Implementations : GestionnaireTaches, ExportService
- Enregistrement DI : AddSingleton, AddScoped, AddTransient
- Refactorisation des pages pour injecter des interfaces

### Module 7 : Entity Framework Core et SQLite
**Branche** : `module/07-efcore-sqlite`

- Nouveau projet TaskFlow.Data
- TaskFlowDbContext avec configuration Fluent API
- TacheServiceEF : implementation ITacheService avec persistance SQLite
- Relations : Tache->Categorie (many-to-one), Tache->Tags (many-to-many)
- Seed Data pour donnees de demonstration

### Module 8 : API REST avec ASP.NET Core
**Branche** : `module/08-api-rest`

- Nouveau projet TaskFlow.API (ASP.NET Core Web API)
- TachesController : CRUD complet + filtrage + statistiques
- CategoriesController : gestion des categories
- Swagger/OpenAPI pour documentation interactive
- TacheServiceHttp : client HTTP pour connecter Blazor a l'API
- CORS configure pour le frontend

### Module 9 : Authentification et Autorisation
**Branche** : `module/09-authentification`

- AuthService : generation de tokens JWT, inscription/connexion
- AuthController : endpoints /api/auth/inscription et /api/auth/connexion
- [Authorize] sur les routes protegees, [AllowAnonymous] sur les routes publiques
- Pages Blazor : Connexion et Inscription avec formulaires
- Configuration JWT dans appsettings.json

### Module 10 : PWA et Deploiement
**Branche** : `module/10-deploiement`

- manifest.json pour installation comme application native
- Service Worker avec strategie Network First + Cache Fallback
- Support hors-ligne basique
- Dockerfile multi-stage (build + runtime)
- .dockerignore pour optimiser le build

## Comment utiliser ce repo

### Option A : Suivre module par module (recommande)

```bash
# 1. Cloner le repository
git clone https://github.com/Redtigerr73/taskflow-workshop-template.git
cd taskflow-workshop-template

# 2. Partir du starter du module en cours (exemple Module 3)
git checkout starter/module-03
git checkout -b mon-travail/module-03

# 3. Travailler pendant le cours...

# 4. Comparer avec la solution :
git diff module/03-intro-blazor

# 5. Voir la solution complete :
git checkout module/03-intro-blazor
dotnet build
```

### Option B : Tester un module complet

```bash
# Module 1 - Console C#
git checkout module/01-csharp-dotnet
cd src/HelloWorld && dotnet run

# Module 3 - Blazor Web
git checkout module/03-intro-blazor
cd src/TaskFlow.Web && dotnet run

# Module 8 - API REST
git checkout module/08-api-rest
cd src/TaskFlow.API && dotnet run
# Ouvrir https://localhost:5003/swagger

# Module 10 - Docker
git checkout module/10-deploiement
docker build -t taskflow-pro .
docker run -p 8080:8080 taskflow-pro
```

### Option C : Voir le resultat final

```bash
git checkout module/10-deploiement
dotnet build
```

## Prerequis

- [.NET 8 SDK](https://dotnet.microsoft.com/download/dotnet/8.0)
- [Visual Studio Code](https://code.visualstudio.com) avec extensions :
  - C# Dev Kit
  - .NET Extension Pack
  - GitLens
- [Git](https://git-scm.com/downloads)
- [Docker](https://www.docker.com/get-started) (Module 10 uniquement)

## Structure du Projet

```
taskflow-workshop-template/
├── src/
│   ├── HelloWorld/              (Module 1)
│   ├── CarteVisite/             (Module 1)
│   ├── Calculatrice/            (Module 1)
│   ├── TaskFlow.Domain/         (Module 2+)
│   ├── TaskFlow.Services/       (Module 2+)
│   ├── TaskFlow.Console/        (Module 2)
│   ├── TaskFlow.Web/            (Modules 3-5, 9-10)
│   ├── TaskFlow.Data/           (Module 7+)
│   └── TaskFlow.API/            (Modules 8-9)
├── .github/
├── Dockerfile                   (Module 10)
├── TaskFlow.sln
└── README.md
```

## Licence

MIT
