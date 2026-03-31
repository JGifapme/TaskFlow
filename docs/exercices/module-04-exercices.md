# Module 4 : Composants Avances - Exercices

## Preparation

```bash
git checkout starter/module-04
git checkout -b travail/module-04
```

## Exercice 1 : Composant PrioriteBadge

**Objectif** : Creer un badge colore selon la priorite.

### Etape 1 : Creer Components/Shared/PrioriteBadge.razor

```razor
<span class="badge @CssClass">@Priorite</span>

@code {
    [Parameter] public string Priorite { get; set; } = "Moyenne";

    private string CssClass => Priorite switch
    {
        "Critique" => "bg-danger",
        "Haute" => "bg-warning text-dark",
        "Moyenne" => "bg-info",
        "Basse" => "bg-secondary",
        _ => "bg-secondary"
    };
}
```

**Resultat** : Badge avec couleur dynamique selon la priorite.

## Exercice 2 : Composant StatutBadge

**Objectif** : Badge pour le statut avec icone.

### Etape 1 : Creer Components/Shared/StatutBadge.razor

```razor
<span class="badge @CssClass">@Icone @Statut</span>

@code {
    [Parameter] public string Statut { get; set; } = "A faire";

    private string CssClass => Statut switch
    {
        "Terminee" => "bg-success",
        "En cours" => "bg-primary",
        "Annulee" => "bg-dark",
        _ => "bg-secondary"
    };

    private string Icone => Statut switch
    {
        "Terminee" => "✓",
        "En cours" => "▶",
        "Annulee" => "✗",
        _ => "○"
    };
}
```

## Exercice 3 : Composant TaskCard

**Objectif** : Carte affichant une tache avec les badges.

### Etape 1 : Creer Components/Shared/TaskCard.razor

```razor
<div class="card mb-2">
    <div class="card-body d-flex justify-content-between align-items-center">
        <div>
            <h6 class="mb-1">@Titre</h6>
            <PrioriteBadge Priorite="@Priorite" />
            <StatutBadge Statut="@Statut" />
        </div>
        <div>
            <button class="btn btn-outline-primary btn-sm" @onclick="OnModifier">Modifier</button>
            <button class="btn btn-outline-danger btn-sm" @onclick="OnSupprimer">Supprimer</button>
        </div>
    </div>
</div>

@code {
    [Parameter] public string Titre { get; set; } = "";
    [Parameter] public string Priorite { get; set; } = "Moyenne";
    [Parameter] public string Statut { get; set; } = "A faire";
    [Parameter] public EventCallback OnModifier { get; set; }
    [Parameter] public EventCallback OnSupprimer { get; set; }
}
```

**Resultat** : Carte complete avec badges et boutons d'action.

## Exercice 4 : Composant SearchBar

**Objectif** : Barre de recherche avec EventCallback.

### Etape 1 : Creer Components/Shared/SearchBar.razor

```razor
<div class="input-group mb-3">
    <input class="form-control" placeholder="Rechercher..."
           @bind="terme" @bind:event="oninput" @bind:after="Rechercher" />
    <button class="btn btn-outline-secondary" @onclick="Effacer">Effacer</button>
</div>

@code {
    private string terme = string.Empty;

    [Parameter] public EventCallback<string> OnRecherche { get; set; }

    private async Task Rechercher() => await OnRecherche.InvokeAsync(terme);
    private async Task Effacer() { terme = ""; await OnRecherche.InvokeAsync(""); }
}
```

## Exercice 5 : Assembler dans TaskList

**Objectif** : Combiner tous les composants dans une page.

### Etape 1 : Creer Components/Pages/TaskList.razor

```razor
@page "/taches"
@rendermode InteractiveServer

<h2>Mes Taches</h2>

<SearchBar OnRecherche="Filtrer" />

@foreach (var t in tachesFiltrees)
{
    <TaskCard Titre="@t.Titre" Priorite="@t.Priorite" Statut="@t.Statut"
              OnSupprimer="() => Supprimer(t)" />
}

@code {
    private record TacheVm(string Titre, string Priorite, string Statut);

    private List<TacheVm> taches = new()
    {
        new("Configurer le projet", "Haute", "Terminee"),
        new("Creer les composants", "Critique", "En cours"),
        new("Ecrire les tests", "Moyenne", "A faire")
    };

    private List<TacheVm> tachesFiltrees = new();

    protected override void OnInitialized() => tachesFiltrees = taches.ToList();

    private void Filtrer(string terme) =>
        tachesFiltrees = string.IsNullOrEmpty(terme)
            ? taches.ToList()
            : taches.Where(t => t.Titre.Contains(terme, StringComparison.OrdinalIgnoreCase)).ToList();

    private void Supprimer(TacheVm t) { taches.Remove(t); tachesFiltrees.Remove(t); }
}
```

**Resultat** : Page complete avec recherche, badges et suppression.

## Verification finale

```bash
git add .
git diff module/04-composants-avances
```
