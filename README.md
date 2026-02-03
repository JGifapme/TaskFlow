# TaskFlow Pro — Workshop Blazor Full Stack .NET 8

**Guide Complet | 40 heures | IFAPME X75/X77**

Application PWA collaborative de gestion de taches construite module par module.

## Stack Technique

- **Langage** : C# 14 / .NET 8
- **Frontend** : Blazor (Server + WebAssembly + Auto)
- **Backend** : ASP.NET Core API
- **Base de donnees** : Entity Framework Core + SQLite
- **Auth** : JWT + Identity
- **PWA** : Service Worker + Manifest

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
| ... | ... |
| `module/10-deploiement` | Code complet fin Module 10 |

## Modules Disponibles

### ✅ Module 1 : Introduction a C# et .NET 8
**Branche** : `module/01-csharp-dotnet`

- 3 projets console fonctionnels
- HelloWorld : Variables, couleurs, interaction
- CarteVisite : Classes, Models, Services, validation
- Calculatrice : TimeSpan, DateTime, menu interactif

### ✅ Module 2 : POO Avancee et Collections
**Branche** : `module/02-poo-collections`

- Architecture 3 couches (Domain, Services, Console)
- TaskFlow.Domain : Models (Tache, Categorie, Tag, Utilisateur) + Enums
- TaskFlow.Services : CRUD, recherche, statistiques, export JSON/CSV
- TaskFlow.Console : Application complete de gestion de taches

### 🚧 Module 3 : Introduction a Blazor (a venir)

## Comment utiliser ce repo

### Option A : Suivre module par module (recommande)

```bash
# 1. Cloner le repository
git clone https://github.com/Redtigerr73/taskflow-workshop-template.git
cd taskflow-workshop-template

# 2. Partir du starter du module en cours (exemple Module 1)
git checkout starter/module-01
git checkout -b mon-travail/module-01

# 3. Travailler pendant le cours...

# 4. Comparer avec la solution :
git diff module/01-csharp-dotnet

# 5. Voir la solution complete :
git checkout module/01-csharp-dotnet
dotnet build
```

### Option B : Tester un module complet

```bash
# Module 1
git checkout module/01-csharp-dotnet
cd src/HelloWorld
dotnet run

# Module 2
git checkout module/02-poo-collections
cd src/TaskFlow.Console
dotnet run
```

### Option C : Voir le resultat final (quand disponible)

```bash
git checkout main
dotnet build
```

## Prerequis

- [.NET 8 SDK](https://dotnet.microsoft.com/download/dotnet/8.0)
- [Visual Studio Code](https://code.visualstudio.com) avec extensions :
  - C# Dev Kit
  - .NET Extension Pack
  - GitLens
- [Git](https://git-scm.com/downloads)
- Compte [GitHub](https://github.com)

## Structure du Projet

```
taskflow-workshop-template/
├── src/
│   ├── HelloWorld/              (Module 1)
│   ├── CarteVisite/             (Module 1)
│   ├── Calculatrice/            (Module 1)
│   ├── TaskFlow.Domain/         (Module 2)
│   ├── TaskFlow.Services/       (Module 2)
│   ├── TaskFlow.Console/        (Module 2)
│   ├── TaskFlow.Web/            (Modules 3-5, 9)
│   └── TaskFlow.API/            (Modules 6-8)
├── docs/
├── .github/
├── TaskFlow.sln
└── README.md
```

## Licence

MIT
