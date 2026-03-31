# Module 5 : Formulaires et Validation - Exercices

## Preparation

```bash
git checkout starter/module-05
git checkout -b travail/module-05
```

## Exercice 1 : Modele avec DataAnnotations

**Objectif** : Ajouter les regles de validation au modele Tache.

### Etape 1 : Modifier Models/TacheModel.cs

```csharp
using System.ComponentModel.DataAnnotations;

namespace TaskFlow.Web.Models;

public class TacheModel
{
    public int Id { get; set; }

    [Required(ErrorMessage = "Le titre est obligatoire")]
    [StringLength(100, MinimumLength = 3, ErrorMessage = "Entre 3 et 100 caracteres")]
    public string Titre { get; set; } = string.Empty;

    [StringLength(500, ErrorMessage = "Maximum 500 caracteres")]
    public string? Description { get; set; }

    [Required]
    public string Priorite { get; set; } = "Moyenne";

    [Required]
    public string Statut { get; set; } = "A faire";

    public DateTime? DateEcheance { get; set; }
}
```

**Resultat** : Modele avec annotations de validation.

## Exercice 2 : Formulaire de creation

**Objectif** : Creer un EditForm avec les composants Input.

### Etape 1 : Creer Components/Pages/CreerTache.razor

```razor
@page "/creer"
@rendermode InteractiveServer

<h2>Nouvelle Tache</h2>

<EditForm Model="tache" OnValidSubmit="Sauvegarder" FormName="creerTache">
    <DataAnnotationsValidator />
    <ValidationSummary class="text-danger" />

    <div class="mb-3">
        <label class="form-label">Titre</label>
        <InputText @bind-Value="tache.Titre" class="form-control" />
        <ValidationMessage For="() => tache.Titre" />
    </div>

    <div class="mb-3">
        <label class="form-label">Description</label>
        <InputTextArea @bind-Value="tache.Description" class="form-control" rows="3" />
    </div>

    <div class="mb-3">
        <label class="form-label">Priorite</label>
        <InputSelect @bind-Value="tache.Priorite" class="form-select">
            <option value="Basse">Basse</option>
            <option value="Moyenne">Moyenne</option>
            <option value="Haute">Haute</option>
            <option value="Critique">Critique</option>
        </InputSelect>
    </div>

    <div class="mb-3">
        <label class="form-label">Date d'echeance</label>
        <InputDate @bind-Value="tache.DateEcheance" class="form-control" />
    </div>

    <button type="submit" class="btn btn-primary">Creer</button>
    <a href="/taches" class="btn btn-secondary">Annuler</a>
</EditForm>

@code {
    private TacheModel tache = new();

    private void Sauvegarder()
    {
        // Sera connecte au service plus tard
        Navigation.NavigateTo("/taches");
    }

    [Inject] private NavigationManager Navigation { get; set; } = default!;
}
```

**Resultat** : Formulaire avec validation cote client.

## Exercice 3 : Formulaire de modification

**Objectif** : Page de modification avec parametre de route.

### Etape 1 : Creer Components/Pages/ModifierTache.razor

```razor
@page "/modifier/{Id:int}"
@rendermode InteractiveServer

<h2>Modifier la tache #@Id</h2>

@if (tache is not null)
{
    <EditForm Model="tache" OnValidSubmit="Sauvegarder" FormName="modifierTache">
        <DataAnnotationsValidator />

        <div class="mb-3">
            <label class="form-label">Titre</label>
            <InputText @bind-Value="tache.Titre" class="form-control" />
            <ValidationMessage For="() => tache.Titre" />
        </div>

        <div class="mb-3">
            <label class="form-label">Statut</label>
            <InputSelect @bind-Value="tache.Statut" class="form-select">
                <option value="A faire">A faire</option>
                <option value="En cours">En cours</option>
                <option value="Terminee">Terminee</option>
                <option value="Annulee">Annulee</option>
            </InputSelect>
        </div>

        <div class="mb-3">
            <label class="form-label">Priorite</label>
            <InputSelect @bind-Value="tache.Priorite" class="form-select">
                <option value="Basse">Basse</option>
                <option value="Moyenne">Moyenne</option>
                <option value="Haute">Haute</option>
                <option value="Critique">Critique</option>
            </InputSelect>
        </div>

        <button type="submit" class="btn btn-primary">Sauvegarder</button>
        <a href="/taches" class="btn btn-secondary">Annuler</a>
    </EditForm>
}

@code {
    [Parameter] public int Id { get; set; }
    [Inject] private NavigationManager Navigation { get; set; } = default!;

    private TacheModel? tache;

    protected override void OnInitialized()
    {
        tache = new TacheModel { Id = Id, Titre = "Tache exemple", Priorite = "Haute", Statut = "En cours" };
    }

    private void Sauvegarder() => Navigation.NavigateTo("/taches");
}
```

**Resultat** : Navigation vers /modifier/1 affiche le formulaire pre-rempli.

## Verification finale

```bash
git add .
git diff module/05-formulaires-validation
```
