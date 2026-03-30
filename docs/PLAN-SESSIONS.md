# Plan de Formation TaskFlow Pro - 3 Sessions de 4 Heures

**Formateur** : Mohamad Haji
**Public** : IFAPME X75/X77
**Duree totale** : 12 heures (3 x 4h)
**Prerequis** : Modules 1-2 deja realises (bases C# et POO)

---

## Presentations Gamma (liens directs)

| Module | Presentation Gamma |
|--------|-------------------|
| Module 1 : C# et .NET 8 | https://gamma.app/docs/7dkhp2j5qeifw3a |
| Module 2 : POO et Collections | https://gamma.app/docs/i42bc37is2mlnxz |
| Module 3 : Introduction a Blazor | https://gamma.app/docs/my0qab7whlnhs6d |
| Module 4 : Composants Avances | https://gamma.app/docs/me7m4qfdqmam615 |
| Module 5 : Formulaires et Validation | https://gamma.app/docs/7p969mcw423h646 |
| Module 6 : Injection de Dependances | https://gamma.app/docs/6h5mm6zcn7c9qer |
| Module 7 : EF Core et SQLite | https://gamma.app/docs/w9mz8yiw4lfi056 |
| Module 8 : API REST | https://gamma.app/docs/dmuxlysu2ci6mq5 |
| Module 9 : Authentification | https://gamma.app/docs/4yqo4p5q77w46od |
| Module 10 : PWA et Deploiement | https://gamma.app/docs/ss7rp3no7c4kdmm |

---

## SESSION 1 : Blazor Fondamentaux (4 heures)

**Modules couverts** : 3, 4, 5
**Objectif** : Les eleves passent de la console a une vraie app web Blazor

### Bloc 1 (1h00) : Introduction a Blazor - Theorie + Setup

**Slides** : Module 3 (slides 1-15)

| Temps | Activite | Detail |
|-------|----------|--------|
| 0:00 | Accueil et contexte | Ou en sommes-nous dans le workshop? Recap modules 1-2 |
| 0:10 | **Theorie** : Qu'est-ce que Blazor? | Server vs WASM vs Auto, architecture SignalR |
| 0:25 | **Theorie** : Syntaxe Razor | @page, @code, @if, @foreach, @bind, @onclick |
| 0:35 | **Demo live** : Creer TaskFlow.Web | `dotnet new blazorserver`, structure du projet |
| 0:45 | **Exercice** : Setup du projet | Eleves checkout `starter/module-03` et explorent |

**Commandes eleves :**
```bash
git checkout starter/module-03
git checkout -b mon-travail/session-1
dotnet build
```

### Bloc 2 (1h00) : Premiere page Blazor interactive

**Slides** : Module 3 (slides 16-28)

| Temps | Activite | Detail |
|-------|----------|--------|
| 1:00 | **Demo live** : Page Accueil | Dashboard avec statistiques, @inject, OnInitialized |
| 1:15 | **Exercice** : Page Taches | Les eleves creent la page liste de taches |
| 1:35 | **Demo live** : Filtrage interactif | @bind, @oninput, recherche en temps reel |
| 1:45 | **Exercice** : Ajouter les filtres | Filtrage par statut et priorite |
| 1:55 | **Pause** (5 min) |

**Verification** : Les eleves comparent avec la solution
```bash
git diff module/03-intro-blazor -- src/TaskFlow.Web/Pages/
```

### Bloc 3 (1h00) : Composants reutilisables

**Slides** : Module 4

| Temps | Activite | Detail |
|-------|----------|--------|
| 2:00 | **Theorie** : Pourquoi des composants? | [Parameter], EventCallback, composition |
| 2:15 | **Demo live** : Creer PrioriteBadge | Composant simple avec [Parameter] |
| 2:25 | **Exercice** : Creer StatutBadge | Les eleves reproduisent le pattern |
| 2:35 | **Demo live** : TaskCard avec EventCallback | Communication parent -> enfant |
| 2:50 | **Exercice** : TaskList + SearchBar | Assembler les composants |

**Verification** :
```bash
git diff module/04-composants-avances -- src/TaskFlow.Web/Components/
```

### Bloc 4 (1h00) : Formulaires et Validation

**Slides** : Module 5

| Temps | Activite | Detail |
|-------|----------|--------|
| 3:00 | **Theorie** : EditForm et DataAnnotations | Validation cote client |
| 3:10 | **Demo live** : Formulaire d'ajout de tache | EditForm, InputText, InputSelect |
| 3:25 | **Exercice** : Completer le formulaire | Ajouter InputDate, validation |
| 3:40 | **Exercice** : Page de modification | Route avec parametre /modifier/{Id:int} |
| 3:50 | **Recap Session 1** | Ce qu'on a appris, questions |
| 3:55 | **Devoir** : Ajouter une page "Detail de tache" |

**Commit de fin de session :**
```bash
git add -A
git commit -m "feat: session 1 terminee - Blazor fondamentaux"
```

---

## SESSION 2 : Architecture et Donnees (4 heures)

**Modules couverts** : 6, 7, 8
**Objectif** : Architecture propre, persistance, API REST

### Bloc 1 (1h00) : Injection de Dependances

**Slides** : Module 6

| Temps | Activite | Detail |
|-------|----------|--------|
| 0:00 | Recap Session 1 | Questions, verification du devoir |
| 0:10 | **Theorie** : Couplage fort vs faible | Pourquoi les interfaces? |
| 0:20 | **Theorie** : DI dans .NET | Singleton, Scoped, Transient |
| 0:30 | **Demo live** : Creer ITacheService | Extraire l'interface |
| 0:40 | **Exercice** : Creer IExportService | Les eleves extraient l'interface |
| 0:48 | **Demo live** : Refactorer Program.cs | AddSingleton<ITacheService, GestionnaireTaches> |
| 0:55 | **Exercice** : Mettre a jour les pages | @inject ITacheService au lieu de la classe concrete |

**Commandes eleves :**
```bash
git checkout starter/module-06
git checkout -b mon-travail/session-2
```

**Verification :**
```bash
git diff module/06-injection-dependances -- src/TaskFlow.Services/Interfaces/
```

### Bloc 2 (1h15) : Entity Framework Core et SQLite

**Slides** : Module 7

| Temps | Activite | Detail |
|-------|----------|--------|
| 1:00 | **Theorie** : Qu'est-ce qu'un ORM? | EF Core, DbContext, DbSet |
| 1:15 | **Demo live** : Creer TaskFlowDbContext | Configuration Fluent API, relations |
| 1:30 | **Demo live** : Seed Data | Donnees de demonstration |
| 1:40 | **Exercice** : Creer TacheServiceEF | Implementer ITacheService avec EF Core |
| 2:00 | **Demo live** : Brancher dans Program.cs | AddDbContext, EnsureCreated |
| 2:10 | **Test ensemble** : Verifier la persistance | Ajouter une tache, redemarrer, elle est toujours la! |
| 2:15 | **Pause** (5 min) |

**Verification :**
```bash
git diff module/07-efcore-sqlite -- src/TaskFlow.Data/
```

### Bloc 3 (1h15) : API REST avec ASP.NET Core

**Slides** : Module 8

| Temps | Activite | Detail |
|-------|----------|--------|
| 2:20 | **Theorie** : Qu'est-ce qu'une API REST? | Verbes HTTP, codes retour |
| 2:35 | **Demo live** : Creer TaskFlow.API | Projet Web API, Swagger |
| 2:50 | **Demo live** : TachesController | GET, POST, PUT, DELETE |
| 3:05 | **Exercice** : CategoriesController | Les eleves creent un 2eme controller |
| 3:20 | **Demo live** : Tester avec Swagger | Ouvrir le navigateur, tester les endpoints |
| 3:30 | **Exercice** : TacheServiceHttp | Client HTTP pour connecter Blazor a l'API |

**Verification :**
```bash
git diff module/08-api-rest -- src/TaskFlow.API/
```

### Bloc 4 (0h30) : Recap et Integration

| Temps | Activite | Detail |
|-------|----------|--------|
| 3:35 | **Recap architecture** | Schema Domain -> Services -> Data -> API -> Web |
| 3:45 | **Questions / Debug** | Aider les eleves qui sont bloques |
| 3:55 | **Devoir** : Ajouter un endpoint /api/taches/statistiques |

**Commit de fin de session :**
```bash
git add -A
git commit -m "feat: session 2 terminee - Architecture et donnees"
```

---

## SESSION 3 : Securite, PWA et Deploiement (4 heures)

**Modules couverts** : 9, 10 + Recap general
**Objectif** : Securiser l'app, la rendre installable, et deployer

### Bloc 1 (1h15) : Authentification JWT

**Slides** : Module 9

| Temps | Activite | Detail |
|-------|----------|--------|
| 0:00 | Recap Session 2 | Questions, verification du devoir |
| 0:10 | **Theorie** : Auth vs Authz | Authentification vs Autorisation |
| 0:20 | **Theorie** : JWT explique | Header, Payload, Signature, Claims |
| 0:35 | **Demo live** : AuthService | Generation de tokens JWT |
| 0:50 | **Demo live** : AuthController | Endpoints /connexion et /inscription |
| 1:00 | **Exercice** : [Authorize] sur TachesController | Proteger les routes |
| 1:10 | **Demo live** : Page Connexion Blazor | Formulaire de login |

**Commandes eleves :**
```bash
git checkout starter/module-09
git checkout -b mon-travail/session-3
```

**Verification :**
```bash
git diff module/09-authentification -- src/TaskFlow.API/Controllers/AuthController.cs
```

### Bloc 2 (1h00) : Page Inscription + Test complet

**Slides** : Module 9 (suite)

| Temps | Activite | Detail |
|-------|----------|--------|
| 1:15 | **Exercice** : Page Inscription | Formulaire de creation de compte |
| 1:35 | **Demo live** : Test complet du flow | Inscription -> Connexion -> Token -> Acces aux taches |
| 1:50 | **Theorie** : Bonnes pratiques securite | Hachage MDP, HTTPS, CORS |
| 2:00 | **Questions / Debug** |
| 2:10 | **Pause** (5 min) |

### Bloc 3 (1h00) : PWA et Deploiement

**Slides** : Module 10

| Temps | Activite | Detail |
|-------|----------|--------|
| 2:15 | **Theorie** : Qu'est-ce qu'une PWA? | Installable, offline, responsive |
| 2:25 | **Demo live** : manifest.json | Nom, icones, theme |
| 2:35 | **Demo live** : Service Worker | Install, Activate, Fetch, strategies de cache |
| 2:50 | **Exercice** : Tester l'installation PWA | Ouvrir dans Chrome, installer |
| 3:00 | **Theorie** : Docker | Images, containers, Dockerfile |
| 3:10 | **Demo live** : Dockerfile multi-stage | Build + Runtime |
| 3:20 | **Exercice** : docker build + docker run | (si Docker installe) |

**Verification :**
```bash
git diff module/10-deploiement -- Dockerfile src/TaskFlow.Web/wwwroot/
```

### Bloc 4 (0h45) : Recap General et Presentation

| Temps | Activite | Detail |
|-------|----------|--------|
| 3:15 | **Recap des 10 modules** | Schema complet de l'architecture |
| 3:25 | **Demo finale** : L'app complete | Parcourir toutes les fonctionnalites |
| 3:35 | **Questions libres** | Debugging, approfondissement |
| 3:45 | **Prochaines etapes** | Ressources pour continuer a apprendre |
| 3:55 | **Cloture** | Feedback, remerciements |

---

## Recapitulatif des Branches par Session

### Session 1 (Modules 3-5)
```
starter/module-03  ->  (travail eleves)  ->  module/03-intro-blazor
starter/module-04  ->  (travail eleves)  ->  module/04-composants-avances
starter/module-05  ->  (travail eleves)  ->  module/05-formulaires-validation
```

### Session 2 (Modules 6-8)
```
starter/module-06  ->  (travail eleves)  ->  module/06-injection-dependances
starter/module-07  ->  (travail eleves)  ->  module/07-efcore-sqlite
starter/module-08  ->  (travail eleves)  ->  module/08-api-rest
```

### Session 3 (Modules 9-10)
```
starter/module-09  ->  (travail eleves)  ->  module/09-authentification
starter/module-10  ->  (travail eleves)  ->  module/10-deploiement
```

---

## Checklist Formateur

### Avant la Session 1
- [ ] Verifier que tous les eleves ont .NET 8 SDK installe
- [ ] Verifier que VS Code + C# Dev Kit sont installes
- [ ] Verifier que Git est configure
- [ ] Cloner le repo sur la machine formateur
- [ ] Tester `dotnet build` sur module/03-intro-blazor

### Avant la Session 2
- [ ] Verifier que les eleves ont committe leur travail session 1
- [ ] Preparer un dump SQLite de demonstration
- [ ] Tester Swagger sur module/08-api-rest

### Avant la Session 3
- [ ] Verifier Docker Desktop (si deploiement Docker prevu)
- [ ] Preparer le recapitulatif des 10 modules
- [ ] Avoir la demo finale prete sur module/10-deploiement

---

## Materiel par Session

| Session | Slides Gamma | Branches Starter | Branches Solution |
|---------|-------------|-----------------|-------------------|
| 1 | Modules 3, 4, 5 | starter/module-03,04,05 | module/03,04,05 |
| 2 | Modules 6, 7, 8 | starter/module-06,07,08 | module/06,07,08 |
| 3 | Modules 9, 10 | starter/module-09,10 | module/09,10 |
