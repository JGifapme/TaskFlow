# Module 5 : Formulaires et Validation
## Workshop TaskFlow - Blazor .NET 8
### Saisie de donnees robuste avec EditForm et DataAnnotations

---

# Objectifs du Module

- Maitriser `EditForm` et `DataAnnotationsValidator`
- Utiliser les composants de saisie Blazor (InputText, InputSelect, etc.)
- Appliquer des regles de validation avec les DataAnnotations
- Afficher les messages d'erreur avec `ValidationMessage` et `ValidationSummary`
- Gerer les soumissions valides et invalides
- Naviguer avec des parametres de route pour le pattern create/edit

---

# EditForm : le formulaire Blazor

```razor
@page "/taches/creer"
@rendermode InteractiveServer

<h3>Nouvelle tache</h3>

<EditForm Model="@tache" OnValidSubmit="Sauvegarder" FormName="tacheForm">
    <DataAnnotationsValidator />

    <div class="mb-3">
        <label class="form-label">Titre</label>
        <InputText @bind-Value="tache.Titre" class="form-control" />
        <ValidationMessage For="() => tache.Titre" />
    </div>

    <button type="submit" class="btn btn-primary">Creer</button>
</EditForm>

@code {
    private Tache tache = new();

    private void Sauvegarder()
    {
        Console.WriteLine($"Tache creee : {tache.Titre}");
    }
}
```

---

# Composants EditForm expliques

| Composant | Role |
|-----------|------|
| `EditForm` | Conteneur du formulaire, gere la validation |
| `DataAnnotationsValidator` | Active la validation par annotations |
| `Model` | L'objet lie au formulaire |
| `OnValidSubmit` | Callback quand le formulaire est valide |
| `OnInvalidSubmit` | Callback quand le formulaire est invalide |
| `FormName` | Nom unique pour le formulaire (SSR) |

### Important
```razor
@* NE PAS utiliser <form>, utilisez <EditForm> *@

@* Correct *@
<EditForm Model="@tache" OnValidSubmit="Save">

@* Incorrect *@
<form @onsubmit="Save">
```

---

# DataAnnotations : regles de validation

```csharp
using System.ComponentModel.DataAnnotations;

public class Tache
{
    public int Id { get; set; }

    [Required(ErrorMessage = "Le titre est obligatoire")]
    [StringLength(100, MinimumLength = 3,
        ErrorMessage = "Le titre doit contenir entre 3 et 100 caracteres")]
    public string Titre { get; set; } = "";

    [StringLength(500, ErrorMessage = "La description ne doit pas depasser 500 caracteres")]
    public string Description { get; set; } = "";

    [Required(ErrorMessage = "La priorite est obligatoire")]
    public Priorite Priorite { get; set; } = Priorite.Moyenne;

    [Required(ErrorMessage = "La categorie est obligatoire")]
    public string Categorie { get; set; } = "";

    public DateTime DateCreation { get; set; } = DateTime.Now;

    public DateTime? DateEcheance { get; set; }

    public bool EstTerminee { get; set; }
}
```

---

# DataAnnotations courantes

| Annotation | Description | Exemple |
|-----------|------------|---------|
| `[Required]` | Champ obligatoire | `[Required]` |
| `[StringLength]` | Longueur min/max | `[StringLength(100, MinimumLength = 3)]` |
| `[Range]` | Plage numerique | `[Range(1, 100)]` |
| `[EmailAddress]` | Format email valide | `[EmailAddress]` |
| `[Phone]` | Format telephone | `[Phone]` |
| `[Url]` | Format URL | `[Url]` |
| `[RegularExpression]` | Regex personnalisee | `[RegularExpression(@"^[A-Z].*")]` |
| `[Compare]` | Comparer deux champs | `[Compare("MotDePasse")]` |
| `[MinLength]` | Longueur minimale | `[MinLength(2)]` |
| `[MaxLength]` | Longueur maximale | `[MaxLength(50)]` |

---

# Validation personnalisee

```csharp
using System.ComponentModel.DataAnnotations;

public class Tache : IValidatableObject
{
    [Required]
    public string Titre { get; set; } = "";

    public DateTime? DateEcheance { get; set; }

    public Priorite Priorite { get; set; }

    // Validation personnalisee multi-champs
    public IEnumerable<ValidationResult> Validate(
        ValidationContext validationContext)
    {
        // L'echeance ne peut pas etre dans le passe
        if (DateEcheance.HasValue && DateEcheance.Value < DateTime.Today)
        {
            yield return new ValidationResult(
                "La date d'echeance ne peut pas etre dans le passe.",
                new[] { nameof(DateEcheance) });
        }

        // Les taches critiques doivent avoir une echeance
        if (Priorite == Priorite.Critique && !DateEcheance.HasValue)
        {
            yield return new ValidationResult(
                "Les taches critiques doivent avoir une date d'echeance.",
                new[] { nameof(DateEcheance) });
        }
    }
}
```

---

# InputText et InputTextArea

```razor
<EditForm Model="@tache" OnValidSubmit="Sauvegarder" FormName="formTache">
    <DataAnnotationsValidator />

    @* Champ texte simple *@
    <div class="mb-3">
        <label class="form-label">Titre *</label>
        <InputText @bind-Value="tache.Titre" class="form-control"
                   placeholder="Ex: Corriger le bug #42" />
        <ValidationMessage For="() => tache.Titre" />
    </div>

    @* Zone de texte multi-lignes *@
    <div class="mb-3">
        <label class="form-label">Description</label>
        <InputTextArea @bind-Value="tache.Description" class="form-control"
                       rows="4"
                       placeholder="Decrivez la tache en detail..." />
        <ValidationMessage For="() => tache.Description" />
        <small class="text-muted">
            @(tache.Description?.Length ?? 0) / 500 caracteres
        </small>
    </div>

    <button type="submit" class="btn btn-primary">Sauvegarder</button>
</EditForm>
```

---

# InputSelect

```razor
@* Select pour un enum *@
<div class="mb-3">
    <label class="form-label">Priorite *</label>
    <InputSelect @bind-Value="tache.Priorite" class="form-select">
        @foreach (var p in Enum.GetValues<Priorite>())
        {
            <option value="@p">@p</option>
        }
    </InputSelect>
    <ValidationMessage For="() => tache.Priorite" />
</div>

@* Select pour une liste de valeurs *@
<div class="mb-3">
    <label class="form-label">Categorie *</label>
    <InputSelect @bind-Value="tache.Categorie" class="form-select">
        <option value="">-- Selectionnez --</option>
        @foreach (var cat in categories)
        {
            <option value="@cat">@cat</option>
        }
    </InputSelect>
    <ValidationMessage For="() => tache.Categorie" />
</div>

@code {
    private List<string> categories = new()
        { "Developpement", "Design", "Tests", "Documentation", "DevOps" };
}
```

---

# InputDate et InputNumber

```razor
@* Champ date *@
<div class="mb-3">
    <label class="form-label">Date d'echeance</label>
    <InputDate @bind-Value="tache.DateEcheance" class="form-control" />
    <ValidationMessage For="() => tache.DateEcheance" />
</div>

@* Champ nombre *@
<div class="mb-3">
    <label class="form-label">Estimation (heures)</label>
    <InputNumber @bind-Value="tache.EstimationHeures" class="form-control"
                 min="0" max="100" step="0.5" />
    <ValidationMessage For="() => tache.EstimationHeures" />
</div>

@* Checkbox *@
<div class="mb-3 form-check">
    <InputCheckbox @bind-Value="tache.EstTerminee" class="form-check-input"
                   id="estTerminee" />
    <label class="form-check-label" for="estTerminee">
        Marquer comme terminee
    </label>
</div>
```

---

# Tous les composants Input de Blazor

| Composant | Type HTML | Type C# |
|-----------|----------|---------|
| `InputText` | `<input type="text">` | `string` |
| `InputTextArea` | `<textarea>` | `string` |
| `InputNumber` | `<input type="number">` | `int`, `double`, `decimal` |
| `InputDate` | `<input type="date">` | `DateTime`, `DateOnly` |
| `InputSelect` | `<select>` | `string`, `enum`, `int` |
| `InputCheckbox` | `<input type="checkbox">` | `bool` |
| `InputRadio` | `<input type="radio">` | Tout type |
| `InputRadioGroup` | Groupe de radios | Tout type |
| `InputFile` | `<input type="file">` | `IBrowserFile` |

> Tous supportent `@bind-Value` et les classes CSS de validation.

---

# ValidationMessage et ValidationSummary

```razor
<EditForm Model="@tache" OnValidSubmit="Sauvegarder"
          OnInvalidSubmit="GererErreurs" FormName="formValidation">
    <DataAnnotationsValidator />

    @* Resume de TOUTES les erreurs en haut du formulaire *@
    <ValidationSummary class="text-danger" />

    <div class="mb-3">
        <label class="form-label">Titre *</label>
        <InputText @bind-Value="tache.Titre" class="form-control" />
        @* Message d'erreur specifique a un champ *@
        <ValidationMessage For="() => tache.Titre" class="text-danger" />
    </div>

    <div class="mb-3">
        <label class="form-label">Categorie *</label>
        <InputSelect @bind-Value="tache.Categorie" class="form-select">
            <option value="">-- Choisir --</option>
            <option value="Dev">Developpement</option>
        </InputSelect>
        <ValidationMessage For="() => tache.Categorie" class="text-danger" />
    </div>

    <button type="submit" class="btn btn-primary">Sauvegarder</button>
</EditForm>
```

---

# OnValidSubmit vs OnInvalidSubmit

```razor
<EditForm Model="@tache"
          OnValidSubmit="Sauvegarder"
          OnInvalidSubmit="GererErreurs"
          FormName="formSubmit">
    <DataAnnotationsValidator />

    @if (!string.IsNullOrEmpty(messageSucces))
    {
        <div class="alert alert-success">@messageSucces</div>
    }
    @if (!string.IsNullOrEmpty(messageErreur))
    {
        <div class="alert alert-danger">@messageErreur</div>
    }

    @* ... champs du formulaire ... *@

    <button type="submit" class="btn btn-primary" disabled="@enCours">
        @(enCours ? "Sauvegarde..." : "Sauvegarder")
    </button>
</EditForm>

@code {
    private Tache tache = new();
    private string messageSucces = "";
    private string messageErreur = "";
    private bool enCours = false;

    private async Task Sauvegarder()
    {
        enCours = true;
        messageErreur = "";
        await Task.Delay(500); // Simule un appel service
        messageSucces = $"Tache '{tache.Titre}' sauvegardee !";
        enCours = false;
    }

    private void GererErreurs()
    {
        messageSucces = "";
        messageErreur = "Veuillez corriger les erreurs du formulaire.";
    }
}
```

---

# CSS de validation automatique

Blazor ajoute automatiquement des classes CSS aux champs :

| Classe | Etat |
|--------|------|
| `valid` | Champ valide |
| `invalid` | Champ invalide |
| `modified` | Champ modifie par l'utilisateur |

### Exploiter ces classes en CSS
```css
/* Styles de validation dans le fichier .razor.css */
:deep(.invalid) {
    border-color: #dc3545;
    box-shadow: 0 0 0 0.2rem rgba(220, 53, 69, 0.25);
}

:deep(.valid.modified) {
    border-color: #198754;
}

:deep(.validation-message) {
    color: #dc3545;
    font-size: 0.875rem;
    margin-top: 4px;
}
```

---

# Navigation avec parametres de route

```razor
@* Pages/TacheForm.razor *@
@page "/taches/creer"
@page "/taches/modifier/{Id:int}"
@rendermode InteractiveServer
@inject ITacheService TacheService
@inject NavigationManager Navigation

<h3>@(EstEdition ? "Modifier" : "Creer") une tache</h3>

@code {
    [Parameter]
    public int? Id { get; set; }

    private Tache tache = new();
    private bool EstEdition => Id.HasValue;

    protected override void OnParametersSet()
    {
        if (EstEdition)
        {
            // Mode edition : charger la tache existante
            var existante = TacheService.ObtenirParId(Id!.Value);
            if (existante is not null)
                tache = existante;
            else
                Navigation.NavigateTo("/taches");
        }
        else
        {
            // Mode creation : nouvelle tache vierge
            tache = new Tache();
        }
    }
}
```

---

# Pattern Create/Edit : formulaire complet (1/2)

```razor
@page "/taches/creer"
@page "/taches/modifier/{Id:int}"
@rendermode InteractiveServer
@inject ITacheService TacheService
@inject NavigationManager Navigation

<h3>@(EstEdition ? "Modifier" : "Nouvelle") tache</h3>

<EditForm Model="@tache" OnValidSubmit="Sauvegarder" FormName="tacheForm">
    <DataAnnotationsValidator />
    <ValidationSummary class="text-danger" />

    <div class="mb-3">
        <label class="form-label">Titre *</label>
        <InputText @bind-Value="tache.Titre" class="form-control" />
        <ValidationMessage For="() => tache.Titre" />
    </div>

    <div class="mb-3">
        <label class="form-label">Description</label>
        <InputTextArea @bind-Value="tache.Description" class="form-control"
                       rows="3" />
        <ValidationMessage For="() => tache.Description" />
    </div>

    <div class="row">
        <div class="col-md-4 mb-3">
            <label class="form-label">Priorite *</label>
            <InputSelect @bind-Value="tache.Priorite" class="form-select">
                @foreach (var p in Enum.GetValues<Priorite>())
                {
                    <option value="@p">@p</option>
                }
            </InputSelect>
        </div>

        <div class="col-md-4 mb-3">
            <label class="form-label">Categorie *</label>
            <InputSelect @bind-Value="tache.Categorie" class="form-select">
                <option value="">-- Choisir --</option>
                @foreach (var cat in categories)
                {
                    <option value="@cat">@cat</option>
                }
            </InputSelect>
            <ValidationMessage For="() => tache.Categorie" />
        </div>

        <div class="col-md-4 mb-3">
            <label class="form-label">Date d'echeance</label>
            <InputDate @bind-Value="tache.DateEcheance" class="form-control" />
            <ValidationMessage For="() => tache.DateEcheance" />
        </div>
    </div>

    @if (EstEdition)
    {
        <div class="mb-3 form-check">
            <InputCheckbox @bind-Value="tache.EstTerminee"
                           class="form-check-input" id="termine" />
            <label class="form-check-label" for="termine">
                Tache terminee
            </label>
        </div>
    }
```

---

# Pattern Create/Edit : formulaire complet (2/2)

```razor
    @* Suite du formulaire *@
    <div class="d-flex gap-2">
        <button type="submit" class="btn btn-primary">
            @(EstEdition ? "Modifier" : "Creer")
        </button>
        <button type="button" class="btn btn-secondary" @onclick="Annuler">
            Annuler
        </button>
    </div>
</EditForm>

@code {
    [Parameter]
    public int? Id { get; set; }

    private Tache tache = new();
    private bool EstEdition => Id.HasValue;
    private List<string> categories = new()
        { "Developpement", "Design", "Tests", "Documentation" };

    protected override void OnParametersSet()
    {
        if (EstEdition)
        {
            var existante = TacheService.ObtenirParId(Id!.Value);
            if (existante is not null)
                tache = existante;
            else
                Navigation.NavigateTo("/taches");
        }
        else
        {
            tache = new Tache();
        }
    }

    private void Sauvegarder()
    {
        if (EstEdition)
            TacheService.Modifier(tache);
        else
            TacheService.Ajouter(tache);

        Navigation.NavigateTo("/taches");
    }

    private void Annuler()
        => Navigation.NavigateTo("/taches");
}
```

---

# Lier la liste a la page d'edition

```razor
@* Pages/Taches.razor *@
@page "/taches"
@rendermode InteractiveServer
@inject ITacheService TacheService
@inject NavigationManager Navigation

<div class="d-flex justify-content-between mb-3">
    <h3>Mes taches</h3>
    <a href="/taches/creer" class="btn btn-primary">+ Nouvelle tache</a>
</div>

@foreach (var tache in taches)
{
    <div class="card mb-2 p-3">
        <div class="d-flex justify-content-between">
            <div>
                <strong>@tache.Titre</strong>
                <PrioriteBadge Priorite="@tache.Priorite" />
            </div>
            <div>
                <a href="/taches/modifier/@tache.Id"
                   class="btn btn-sm btn-outline-primary">
                    Modifier
                </a>
                <button class="btn btn-sm btn-outline-danger"
                        @onclick="() => Supprimer(tache.Id)">
                    Supprimer
                </button>
            </div>
        </div>
    </div>
}

@code {
    private List<Tache> taches = new();

    protected override void OnInitialized()
        => taches = TacheService.ObtenirTout();

    private void Supprimer(int id)
    {
        TacheService.Supprimer(id);
        taches = TacheService.ObtenirTout();
    }
}
```

---

# Formulaire dans un composant reutilisable

```razor
@* Components/UI/TacheFormFields.razor *@
@* Champs du formulaire extraits dans un composant reutilisable *@

<div class="mb-3">
    <label class="form-label">Titre *</label>
    <InputText @bind-Value="Tache.Titre" class="form-control" />
    <ValidationMessage For="() => Tache.Titre" />
</div>

<div class="mb-3">
    <label class="form-label">Description</label>
    <InputTextArea @bind-Value="Tache.Description" class="form-control" rows="3" />
    <ValidationMessage For="() => Tache.Description" />
</div>

<div class="row">
    <div class="col-md-6 mb-3">
        <label class="form-label">Priorite</label>
        <InputSelect @bind-Value="Tache.Priorite" class="form-select">
            @foreach (var p in Enum.GetValues<Priorite>())
            {
                <option value="@p">@p</option>
            }
        </InputSelect>
    </div>
    <div class="col-md-6 mb-3">
        <label class="form-label">Echeance</label>
        <InputDate @bind-Value="Tache.DateEcheance" class="form-control" />
        <ValidationMessage For="() => Tache.DateEcheance" />
    </div>
</div>

@code {
    [Parameter, EditorRequired]
    public Tache Tache { get; set; } = default!;
}
```

---

# Utilisation du composant TacheFormFields

```razor
@page "/taches/creer"
@page "/taches/modifier/{Id:int}"
@rendermode InteractiveServer
@inject ITacheService TacheService
@inject NavigationManager Navigation

<h3>@(EstEdition ? "Modifier" : "Nouvelle") tache</h3>

<EditForm Model="@tache" OnValidSubmit="Sauvegarder" FormName="tacheForm">
    <DataAnnotationsValidator />
    <ValidationSummary class="text-danger mb-3" />

    @* Composant reutilisable pour les champs *@
    <TacheFormFields Tache="@tache" />

    <div class="d-flex gap-2 mt-3">
        <button type="submit" class="btn btn-success">
            @(EstEdition ? "Enregistrer" : "Creer")
        </button>
        <a href="/taches" class="btn btn-secondary">Annuler</a>
    </div>
</EditForm>

@code {
    [Parameter] public int? Id { get; set; }
    private Tache tache = new();
    private bool EstEdition => Id.HasValue;

    protected override void OnParametersSet()
    {
        tache = EstEdition
            ? TacheService.ObtenirParId(Id!.Value) ?? new()
            : new();
    }

    private void Sauvegarder()
    {
        if (EstEdition) TacheService.Modifier(tache);
        else TacheService.Ajouter(tache);
        Navigation.NavigateTo("/taches");
    }
}
```

---

# QueryString : parametres d'URL

```razor
@page "/taches"
@rendermode InteractiveServer
@inject NavigationManager Navigation

<h3>Taches - Filtre : @(Filtre ?? "Toutes")</h3>

<nav class="mb-3">
    <a href="/taches" class="btn btn-sm btn-outline-secondary">Toutes</a>
    <a href="/taches?filtre=actives" class="btn btn-sm btn-outline-primary">Actives</a>
    <a href="/taches?filtre=terminees" class="btn btn-sm btn-outline-success">Terminees</a>
    <a href="/taches?filtre=enretard" class="btn btn-sm btn-outline-danger">En retard</a>
</nav>

@code {
    [SupplyParameterFromQuery]
    public string? Filtre { get; set; }

    private List<Tache> taches = new();
    private List<Tache> tachesFiltrees => Filtre switch
    {
        "actives"   => taches.Where(t => !t.EstTerminee).ToList(),
        "terminees" => taches.Where(t => t.EstTerminee).ToList(),
        "enretard"  => taches.Where(t => t.EstEnRetard).ToList(),
        _           => taches
    };
}
```

> `[SupplyParameterFromQuery]` lit automatiquement les parametres de l'URL.

---

# Exercice : Formulaire complet TaskFlow

### Consigne
Creez les pages suivantes pour le projet TaskFlow :

1. **`/taches`** : liste des taches avec boutons Modifier / Supprimer
2. **`/taches/creer`** : formulaire de creation
3. **`/taches/modifier/{Id:int}`** : formulaire d'edition (meme composant)

### Regles de validation
- Titre : obligatoire, 3 a 100 caracteres
- Description : max 500 caracteres
- Priorite : obligatoire
- Categorie : obligatoire
- Date echeance : ne peut pas etre dans le passe
- Si priorite Critique : echeance obligatoire

### Points bonus
- Composant `TacheFormFields` reutilisable
- Message de confirmation apres sauvegarde
- Bouton retour / annuler

---

# Exercice : Architecture attendue

```
Components/
  |-- Pages/
  |   |-- Taches.razor            # Liste avec filtres
  |   |-- TacheForm.razor         # Create + Edit
  |   |-- Home.razor              # Tableau de bord
  |-- UI/
  |   |-- TaskCard.razor          # Carte de tache
  |   |-- PrioriteBadge.razor     # Badge priorite
  |   |-- SearchBar.razor         # Barre de recherche
  |   |-- TacheFormFields.razor   # Champs du formulaire
  |   |-- ConfirmDialog.razor     # Dialogue de confirmation
  |   |-- StatCard.razor          # Carte statistique
  |-- Layout/
      |-- MainLayout.razor
      |-- NavMenu.razor
```

> Cette architecture sera la base de votre projet TaskFlow pour les modules suivants !

---

# Recapitulatif du Module 5

### Ce que vous avez appris :
- **EditForm** et **DataAnnotationsValidator** pour les formulaires
- Composants de saisie : **InputText**, **InputTextArea**, **InputSelect**, **InputDate**, **InputNumber**, **InputCheckbox**
- **ValidationMessage** et **ValidationSummary** pour les erreurs
- **DataAnnotations** : [Required], [StringLength], [Range], [EmailAddress]
- Validation personnalisee avec **IValidatableObject**
- **OnValidSubmit** vs **OnInvalidSubmit**
- Navigation avec parametres : `/taches/modifier/{Id:int}`
- **[SupplyParameterFromQuery]** pour les query strings
- **Pattern Create/Edit** avec un seul composant

### Prochain module :
**Module 6** - Injection de dependances et Services : architecture propre pour TaskFlow

---

# Questions ?

### Points cles a retenir
- Toujours utiliser `EditForm` au lieu de `<form>` standard
- Les **DataAnnotations** suffisent pour 90% des cas de validation
- Le pattern **Create/Edit** avec `{Id:int?}` evite la duplication
- Extraire les champs dans un composant reutilisable (`TacheFormFields`)
- Tester les formulaires avec des donnees invalides !

### Ressources
- EditForm : **https://learn.microsoft.com/aspnet/core/blazor/forms/**
- DataAnnotations : **https://learn.microsoft.com/dotnet/api/system.componentmodel.dataannotations**
