# Module 3 : Introduction Blazor - Exercices

## Preparation

```bash
git checkout starter/module-03
git checkout -b travail/module-03
```

## Exercice 1 : Creer le projet Blazor

**Objectif** : Creer TaskFlow.Web avec le template Blazor Server.

### Etape 1 : Creer le projet

```bash
dotnet new blazor -n TaskFlow.Web -o src/TaskFlow.Web --interactivity Server
```

### Etape 2 : Lancer et verifier

```bash
dotnet run --project src/TaskFlow.Web
```

**Resultat** : L'application demarre sur https://localhost:5001.

## Exercice 2 : Page d'accueil

**Objectif** : Personnaliser la page d'accueil TaskFlow Pro.

### Etape 1 : Modifier Components/Pages/Home.razor

```razor
@page "/"

<PageTitle>TaskFlow Pro</PageTitle>

<div class="container text-center mt-5">
    <h1>Bienvenue sur TaskFlow Pro</h1>
    <p class="lead">Gerez vos taches efficacement</p>
    <a href="/taches" class="btn btn-primary btn-lg">Voir mes taches</a>
</div>
```

**Resultat** : Page d'accueil avec bouton de navigation.

## Exercice 3 : Page des taches

**Objectif** : Afficher et ajouter des taches avec @bind et @onclick.

### Etape 1 : Creer Components/Pages/Taches.razor

```razor
@page "/taches"
@rendermode InteractiveServer

<PageTitle>Mes Taches</PageTitle>

<h2>Mes Taches</h2>

<div class="mb-3 d-flex gap-2">
    <input @bind="nouveauTitre" class="form-control" placeholder="Nouvelle tache..." />
    <button @onclick="AjouterTache" class="btn btn-success">Ajouter</button>
</div>

@if (taches.Count == 0)
{
    <div class="alert alert-info">Aucune tache pour le moment.</div>
}
else
{
    <ul class="list-group">
        @foreach (var tache in taches)
        {
            <li class="list-group-item d-flex justify-content-between align-items-center">
                <span>@tache</span>
                <button @onclick="() => Supprimer(tache)" class="btn btn-danger btn-sm">X</button>
            </li>
        }
    </ul>
}

@code {
    private List<string> taches = new() { "Configurer le projet", "Creer les pages" };
    private string nouveauTitre = string.Empty;

    private void AjouterTache()
    {
        if (!string.IsNullOrWhiteSpace(nouveauTitre))
        {
            taches.Add(nouveauTitre);
            nouveauTitre = string.Empty;
        }
    }

    private void Supprimer(string tache) => taches.Remove(tache);
}
```

**Resultat** : Liste interactive avec ajout et suppression.

## Exercice 4 : Page statistiques

**Objectif** : Afficher des compteurs dynamiques.

### Etape 1 : Creer Components/Pages/Stats.razor

```razor
@page "/stats"
@rendermode InteractiveServer

<PageTitle>Statistiques</PageTitle>

<h2>Statistiques</h2>

<div class="row">
    <div class="col-md-4">
        <div class="card text-bg-primary mb-3">
            <div class="card-body text-center">
                <h3>@total</h3>
                <p>Total taches</p>
            </div>
        </div>
    </div>
</div>

@code {
    private int total = 5;
}
```

## Exercice 5 : Navigation

**Objectif** : Modifier le NavMenu pour ajouter les liens.

### Etape 1 : Modifier Components/Layout/NavMenu.razor

Ajouter dans le `nav` existant :

```razor
<NavLink class="nav-link" href="/taches">Taches</NavLink>
<NavLink class="nav-link" href="/stats">Statistiques</NavLink>
```

**Resultat** : Navigation fonctionnelle entre les 3 pages.

## Verification finale

```bash
git add .
git diff module/03-intro-blazor
```
