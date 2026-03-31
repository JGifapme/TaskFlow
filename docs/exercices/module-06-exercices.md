# Module 6 : Injection de Dependances - Exercices

## Preparation

```bash
git checkout starter/module-06
git checkout -b travail/module-06
```

## Exercice 1 : Interface ITacheService

**Objectif** : Definir le contrat du service de taches.

### Etape 1 : Creer Services/ITacheService.cs

```csharp
using TaskFlow.Web.Models;

namespace TaskFlow.Web.Services;

public interface ITacheService
{
    List<TacheModel> ObtenirTout();
    TacheModel? ObtenirParId(int id);
    void Ajouter(TacheModel tache);
    void Modifier(TacheModel tache);
    bool Supprimer(int id);
    List<TacheModel> Rechercher(string terme);
}
```

### Etape 2 : Creer Services/TacheServiceMemoire.cs

```csharp
using TaskFlow.Web.Models;

namespace TaskFlow.Web.Services;

public class TacheServiceMemoire : ITacheService
{
    private readonly List<TacheModel> _taches = new()
    {
        new() { Id = 1, Titre = "Configurer le projet", Priorite = "Haute", Statut = "Terminee" },
        new() { Id = 2, Titre = "Creer les composants", Priorite = "Critique", Statut = "En cours" },
        new() { Id = 3, Titre = "Ecrire les tests", Priorite = "Moyenne", Statut = "A faire" }
    };
    private int _prochainId = 4;

    public List<TacheModel> ObtenirTout() => _taches.ToList();
    public TacheModel? ObtenirParId(int id) => _taches.FirstOrDefault(t => t.Id == id);
    public void Ajouter(TacheModel t) { t.Id = _prochainId++; _taches.Add(t); }
    public void Modifier(TacheModel t)
    {
        var existante = ObtenirParId(t.Id);
        if (existante is null) return;
        existante.Titre = t.Titre;
        existante.Priorite = t.Priorite;
        existante.Statut = t.Statut;
        existante.Description = t.Description;
    }
    public bool Supprimer(int id) => _taches.RemoveAll(t => t.Id == id) > 0;
    public List<TacheModel> Rechercher(string terme) =>
        _taches.Where(t => t.Titre.Contains(terme, StringComparison.OrdinalIgnoreCase)).ToList();
}
```

**Resultat** : Interface et implementation en memoire.

## Exercice 2 : Interface IExportService

**Objectif** : Service d'export JSON.

### Etape 1 : Creer Services/IExportService.cs

```csharp
using TaskFlow.Web.Models;

namespace TaskFlow.Web.Services;

public interface IExportService
{
    string ExporterJson(List<TacheModel> taches);
}
```

### Etape 2 : Creer Services/ExportServiceJson.cs

```csharp
using System.Text.Json;
using TaskFlow.Web.Models;

namespace TaskFlow.Web.Services;

public class ExportServiceJson : IExportService
{
    public string ExporterJson(List<TacheModel> taches) =>
        JsonSerializer.Serialize(taches, new JsonSerializerOptions { WriteIndented = true });
}
```

## Exercice 3 : Enregistrer dans Program.cs

**Objectif** : Configurer l'injection de dependances.

### Etape 1 : Ajouter dans Program.cs (avant builder.Build())

```csharp
builder.Services.AddSingleton<ITacheService, TacheServiceMemoire>();
builder.Services.AddTransient<IExportService, ExportServiceJson>();
```

**Resultat** : Services enregistres dans le conteneur DI.

## Exercice 4 : Utiliser dans les pages

**Objectif** : Injecter les services dans les composants Blazor.

### Etape 1 : Modifier la page Taches.razor

```razor
@page "/taches"
@rendermode InteractiveServer
@inject ITacheService TacheService

<h2>Mes Taches</h2>

<SearchBar OnRecherche="Filtrer" />

@foreach (var t in tachesFiltrees)
{
    <TaskCard Titre="@t.Titre" Priorite="@t.Priorite" Statut="@t.Statut"
              OnSupprimer="() => Supprimer(t.Id)"
              OnModifier="() => Navigation.NavigateTo($\"/modifier/{t.Id}\")" />
}

@code {
    [Inject] private NavigationManager Navigation { get; set; } = default!;
    private List<TacheModel> tachesFiltrees = new();

    protected override void OnInitialized() => tachesFiltrees = TacheService.ObtenirTout();

    private void Filtrer(string terme) =>
        tachesFiltrees = string.IsNullOrEmpty(terme) ? TacheService.ObtenirTout() : TacheService.Rechercher(terme);

    private void Supprimer(int id) { TacheService.Supprimer(id); tachesFiltrees = TacheService.ObtenirTout(); }
}
```

### Etape 2 : Modifier CreerTache.razor - remplacer la methode Sauvegarder

```razor
@inject ITacheService TacheService

@code {
    private void Sauvegarder()
    {
        TacheService.Ajouter(tache);
        Navigation.NavigateTo("/taches");
    }
}
```

**Resultat** : Les pages utilisent les services injectes au lieu de donnees en dur.

## Verification finale

```bash
git add .
git diff module/06-injection-dependances
```
