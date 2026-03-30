# Module 4 : Composants Blazor Avances
## Workshop TaskFlow - Blazor .NET 8
### Creez des composants reutilisables et modulaires

---

# Objectifs du Module

- Comprendre pourquoi creer des composants reutilisables
- Maitriser les `[Parameter]` et `[EditorRequired]`
- Communiquer entre composants avec `EventCallback<T>`
- Utiliser `RenderFragment` pour le contenu dynamique
- Implementer un two-way binding personnalise
- Composer des composants complexes a partir de briques simples

---

# Pourquoi des composants reutilisables ?

### Sans composants (code duplique)
```razor
@* Page Taches.razor - copie-colle partout ! *@
<div class="card border-left-danger p-3 mb-2">
    <strong>Bug critique</strong>
    <span class="badge bg-danger">Haute</span>
</div>
<div class="card border-left-warning p-3 mb-2">
    <strong>Ameliorer le design</strong>
    <span class="badge bg-warning">Moyenne</span>
</div>
```

### Avec composants (reutilisable)
```razor
@* Composant TaskCard utilise partout *@
<TaskCard Tache="bug" OnClick="Editer" />
<TaskCard Tache="design" OnClick="Editer" />
```

> **DRY** : Don't Repeat Yourself !

---

# Anatomie d'un composant Blazor

```
Components/
  |-- UI/                      # Composants reutilisables
  |   |-- TaskCard.razor
  |   |-- TaskCard.razor.css
  |   |-- SearchBar.razor
  |   |-- PrioriteBadge.razor
  |   |-- ConfirmDialog.razor
  |-- Pages/                   # Pages (composants avec @page)
  |   |-- Taches.razor
  |   |-- TacheForm.razor
  |-- Layout/                  # Composants de mise en page
      |-- MainLayout.razor
      |-- NavMenu.razor
```

### Conventions de nommage
- **PascalCase** pour les noms de composants
- Un fichier `.razor` = un composant
- CSS scoped : `MonComposant.razor.css`

---

# [Parameter] : recevoir des donnees

```razor
@* Components/UI/PrioriteBadge.razor *@

<span class="badge @CssClass">@Priorite</span>

@code {
    [Parameter]
    public Priorite Priorite { get; set; }

    private string CssClass => Priorite switch
    {
        Priorite.Critique => "bg-danger",
        Priorite.Haute    => "bg-warning text-dark",
        Priorite.Moyenne  => "bg-info",
        Priorite.Basse    => "bg-secondary",
        _                 => "bg-light text-dark"
    };
}
```

### Utilisation
```razor
<PrioriteBadge Priorite="Priorite.Haute" />
<PrioriteBadge Priorite="@maTache.Priorite" />
```

---

# [EditorRequired] : parametres obligatoires

```razor
@* Components/UI/TaskCard.razor *@

<div class="card mb-2">
    <div class="card-body">
        <div class="d-flex justify-content-between">
            <h5 class="card-title">@Tache.Titre</h5>
            <PrioriteBadge Priorite="@Tache.Priorite" />
        </div>
        @if (!string.IsNullOrEmpty(Tache.Description))
        {
            <p class="card-text text-muted">@Tache.Description</p>
        }
        <small class="text-muted">
            Creee le @Tache.DateCreation.ToString("dd/MM/yyyy")
        </small>
    </div>
</div>

@code {
    [Parameter, EditorRequired]
    public Tache Tache { get; set; } = default!;

    [Parameter]
    public bool AfficherDescription { get; set; } = true;
}
```

> `[EditorRequired]` genere un avertissement si le parametre n'est pas fourni.

---

# Parametres multiples : exemple complet

```razor
@* Components/UI/TaskCard.razor *@

<div class="card mb-2 @(EstSelectionne ? "border-primary" : "")">
    <div class="card-body">
        <div class="d-flex align-items-center">
            @if (AfficherCheckbox)
            {
                <input type="checkbox" checked="@Tache.EstTerminee"
                       class="me-2" disabled />
            }
            <h5 class="mb-0 @(Tache.EstTerminee ? "text-decoration-line-through" : "")">
                @Tache.Titre
            </h5>
            <div class="ms-auto">
                <PrioriteBadge Priorite="@Tache.Priorite" />
            </div>
        </div>
    </div>
</div>

@code {
    [Parameter, EditorRequired]
    public Tache Tache { get; set; } = default!;

    [Parameter]
    public bool AfficherCheckbox { get; set; } = true;

    [Parameter]
    public bool EstSelectionne { get; set; } = false;
}
```

---

# EventCallback&lt;T&gt; : communication enfant vers parent

### Principe
```
  Parent (Taches.razor)
    |
    |-- passe [Parameter] -->  Enfant (TaskCard.razor)
    |<-- emet EventCallback -- Enfant (TaskCard.razor)
```

### Enfant : emet un evenement
```razor
@* TaskCard.razor *@
<div class="card mb-2" @onclick="HandleClick">
    <div class="card-body">
        <h5>@Tache.Titre</h5>
        <button class="btn btn-sm btn-danger" @onclick="HandleSupprimer"
                @onclick:stopPropagation>
            Supprimer
        </button>
    </div>
</div>

@code {
    [Parameter, EditorRequired]
    public Tache Tache { get; set; } = default!;

    [Parameter]
    public EventCallback<Tache> OnClick { get; set; }

    [Parameter]
    public EventCallback<Tache> OnSupprimer { get; set; }

    private async Task HandleClick() => await OnClick.InvokeAsync(Tache);
    private async Task HandleSupprimer() => await OnSupprimer.InvokeAsync(Tache);
}
```

---

# EventCallback : le parent ecoute

```razor
@* Pages/Taches.razor *@
@page "/taches"
@rendermode InteractiveServer

<h3>Mes taches</h3>

@foreach (var tache in taches)
{
    <TaskCard Tache="@tache"
              OnClick="EditerTache"
              OnSupprimer="SupprimerTache" />
}

@if (tacheSelectionnee is not null)
{
    <div class="alert alert-info mt-3">
        Tache selectionnee : <strong>@tacheSelectionnee.Titre</strong>
    </div>
}

@code {
    private List<Tache> taches = new();
    private Tache? tacheSelectionnee;

    protected override void OnInitialized()
    {
        taches = new List<Tache>
        {
            new() { Id = 1, Titre = "Apprendre Blazor", Priorite = Priorite.Haute },
            new() { Id = 2, Titre = "Creer les composants", Priorite = Priorite.Moyenne }
        };
    }

    private void EditerTache(Tache tache)
        => tacheSelectionnee = tache;

    private void SupprimerTache(Tache tache)
        => taches.Remove(tache);
}
```

---

# EventCallback sans parametre

```razor
@* Components/UI/ConfirmDialog.razor *@

@if (EstVisible)
{
    <div class="modal d-block" style="background: rgba(0,0,0,0.5)">
        <div class="modal-dialog">
            <div class="modal-content">
                <div class="modal-header">
                    <h5>@Titre</h5>
                </div>
                <div class="modal-body">
                    <p>@Message</p>
                </div>
                <div class="modal-footer">
                    <button class="btn btn-secondary" @onclick="Annuler">
                        Annuler
                    </button>
                    <button class="btn btn-danger" @onclick="Confirmer">
                        Confirmer
                    </button>
                </div>
            </div>
        </div>
    </div>
}

@code {
    [Parameter] public string Titre { get; set; } = "Confirmation";
    [Parameter] public string Message { get; set; } = "Etes-vous sur ?";
    [Parameter] public bool EstVisible { get; set; }
    [Parameter] public EventCallback OnConfirmer { get; set; }
    [Parameter] public EventCallback OnAnnuler { get; set; }

    private async Task Confirmer() => await OnConfirmer.InvokeAsync();
    private async Task Annuler() => await OnAnnuler.InvokeAsync();
}
```

---

# Utiliser ConfirmDialog

```razor
@page "/taches"
@rendermode InteractiveServer

@foreach (var tache in taches)
{
    <TaskCard Tache="@tache"
              OnSupprimer="DemanderSuppression" />
}

<ConfirmDialog Titre="Supprimer la tache"
               Message="@($"Voulez-vous supprimer '{tacheASupprimer?.Titre}' ?")"
               EstVisible="@afficherConfirmation"
               OnConfirmer="ConfirmerSuppression"
               OnAnnuler="AnnulerSuppression" />

@code {
    private List<Tache> taches = new();
    private Tache? tacheASupprimer;
    private bool afficherConfirmation;

    private void DemanderSuppression(Tache tache)
    {
        tacheASupprimer = tache;
        afficherConfirmation = true;
    }

    private void ConfirmerSuppression()
    {
        if (tacheASupprimer is not null)
            taches.Remove(tacheASupprimer);
        afficherConfirmation = false;
    }

    private void AnnulerSuppression()
        => afficherConfirmation = false;
}
```

---

# RenderFragment : contenu dynamique

```razor
@* Components/UI/Card.razor *@

<div class="card @CssClass">
    @if (Header is not null)
    {
        <div class="card-header">
            @Header
        </div>
    }
    <div class="card-body">
        @ChildContent
    </div>
    @if (Footer is not null)
    {
        <div class="card-footer">
            @Footer
        </div>
    }
</div>

@code {
    [Parameter]
    public RenderFragment? Header { get; set; }

    [Parameter]
    public RenderFragment ChildContent { get; set; } = default!;

    [Parameter]
    public RenderFragment? Footer { get; set; }

    [Parameter]
    public string CssClass { get; set; } = "";
}
```

---

# RenderFragment : utilisation

```razor
@* Utilisation simple *@
<Card>
    <p>Contenu de la carte (passe via ChildContent)</p>
</Card>

@* Utilisation avec Header et Footer *@
<Card CssClass="border-primary">
    <Header>
        <h5 class="mb-0">Mes taches du jour</h5>
    </Header>
    <ChildContent>
        <ul>
            @foreach (var tache in tachesDuJour)
            {
                <li>@tache.Titre</li>
            }
        </ul>
    </ChildContent>
    <Footer>
        <small class="text-muted">@tachesDuJour.Count tache(s)</small>
    </Footer>
</Card>
```

> `ChildContent` est le nom **conventionnel** pour le contenu principal.

---

# RenderFragment&lt;T&gt; : contenu generique

```razor
@* Components/UI/ListeAvecFiltre.razor *@
@typeparam TItem

<input @bind="filtre" @bind:event="oninput"
       class="form-control mb-3" placeholder="@Placeholder" />

@if (ElementsFiltres.Any())
{
    @foreach (var item in ElementsFiltres)
    {
        @ItemTemplate(item)
    }
}
else
{
    <p class="text-muted">Aucun element trouve.</p>
}

@code {
    [Parameter, EditorRequired]
    public List<TItem> Items { get; set; } = new();

    [Parameter, EditorRequired]
    public RenderFragment<TItem> ItemTemplate { get; set; } = default!;

    [Parameter, EditorRequired]
    public Func<TItem, string, bool> FiltreFunc { get; set; } = default!;

    [Parameter]
    public string Placeholder { get; set; } = "Rechercher...";

    private string filtre = "";

    private IEnumerable<TItem> ElementsFiltres =>
        string.IsNullOrEmpty(filtre)
            ? Items
            : Items.Where(i => FiltreFunc(i, filtre));
}
```

---

# RenderFragment&lt;T&gt; : utilisation

```razor
@page "/taches"
@rendermode InteractiveServer

<h3>Mes taches</h3>

<ListeAvecFiltre TItem="Tache"
                 Items="@taches"
                 FiltreFunc="@((t, f) => t.Titre.Contains(f,
                     StringComparison.OrdinalIgnoreCase))"
                 Placeholder="Rechercher une tache...">
    <ItemTemplate>
        <TaskCard Tache="@context"
                  OnClick="Editer"
                  OnSupprimer="Supprimer" />
    </ItemTemplate>
</ListeAvecFiltre>

@code {
    private List<Tache> taches = new();
    // ...
}
```

> `@context` represente l'element courant dans un `RenderFragment<T>`.

---

# Two-way binding personnalise

### Le pattern Value / ValueChanged

```razor
@* Components/UI/SearchBar.razor *@

<div class="input-group">
    <span class="input-group-text">Rechercher</span>
    <input type="text"
           class="form-control"
           value="@Value"
           @oninput="OnInput"
           placeholder="@Placeholder" />
    @if (!string.IsNullOrEmpty(Value))
    {
        <button class="btn btn-outline-secondary" @onclick="Effacer">
            X
        </button>
    }
</div>

@code {
    [Parameter]
    public string Value { get; set; } = "";

    [Parameter]
    public EventCallback<string> ValueChanged { get; set; }

    [Parameter]
    public string Placeholder { get; set; } = "";

    private async Task OnInput(ChangeEventArgs e)
        => await ValueChanged.InvokeAsync(e.Value?.ToString() ?? "");

    private async Task Effacer()
        => await ValueChanged.InvokeAsync("");
}
```

---

# Two-way binding : utilisation avec @bind

```razor
@page "/taches"
@rendermode InteractiveServer

<h3>Recherche de taches</h3>

@* Utilisation du two-way binding avec @bind-Value *@
<SearchBar @bind-Value="recherche" Placeholder="Filtrer les taches..." />

<p class="mt-2 text-muted">Filtre actif : "@recherche"</p>

@foreach (var tache in tachesFiltrees)
{
    <TaskCard Tache="@tache" />
}

@code {
    private string recherche = "";
    private List<Tache> taches = new();

    private List<Tache> tachesFiltrees =>
        string.IsNullOrEmpty(recherche)
            ? taches
            : taches.Where(t => t.Titre.Contains(recherche,
                StringComparison.OrdinalIgnoreCase)).ToList();
}
```

> **Convention** : `@bind-Value` fonctionne si le composant a `Value` + `ValueChanged`.

---

# CSS Scoped : styles isoles par composant

```css
/* Components/UI/TaskCard.razor.css */

.card {
    border-radius: 12px;
    transition: transform 0.2s, box-shadow 0.2s;
    cursor: pointer;
}

.card:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

.card-title {
    font-size: 1rem;
    font-weight: 600;
}

.terminee {
    opacity: 0.6;
}

.terminee .card-title {
    text-decoration: line-through;
}

::deep .badge {
    font-size: 0.75rem;
}
```

> `::deep` permet de cibler les elements des composants enfants.

---

# Composition de composants

```razor
@* Pages/Taches.razor - composants assembles *@
@page "/taches"
@rendermode InteractiveServer

<Card>
    <Header>
        <div class="d-flex justify-content-between align-items-center">
            <h3 class="mb-0">Mes taches (@tachesFiltrees.Count)</h3>
            <button class="btn btn-primary btn-sm" @onclick="Creer">
                + Nouvelle
            </button>
        </div>
    </Header>
    <ChildContent>
        <SearchBar @bind-Value="recherche"
                   Placeholder="Rechercher une tache..." />

        <div class="mt-3">
            @foreach (var tache in tachesFiltrees)
            {
                <TaskCard Tache="@tache"
                          OnClick="Editer"
                          OnSupprimer="DemanderSuppression" />
            }
        </div>
    </ChildContent>
    <Footer>
        <small>@taches.Count(t => t.EstTerminee) / @taches.Count terminees</small>
    </Footer>
</Card>

<ConfirmDialog @bind-EstVisible="afficherConfirmation"
               Message="@msgConfirmation"
               OnConfirmer="ConfirmerSuppression" />
```

---

# Composition : le code complet

```razor
@code {
    private List<Tache> taches = new();
    private string recherche = "";
    private Tache? tacheASupprimer;
    private bool afficherConfirmation;
    private string msgConfirmation = "";

    private List<Tache> tachesFiltrees =>
        string.IsNullOrEmpty(recherche) ? taches
        : taches.Where(t => t.Titre.Contains(recherche,
            StringComparison.OrdinalIgnoreCase)).ToList();

    protected override void OnInitialized()
    {
        taches = new()
        {
            new() { Id = 1, Titre = "Creer les composants", Priorite = Priorite.Haute },
            new() { Id = 2, Titre = "Ajouter le CSS", Priorite = Priorite.Moyenne },
            new() { Id = 3, Titre = "Ecrire les tests", Priorite = Priorite.Basse }
        };
    }

    private void Creer() => Navigation.NavigateTo("/taches/creer");
    private void Editer(Tache t) => Navigation.NavigateTo($"/taches/{t.Id}");

    private void DemanderSuppression(Tache t)
    {
        tacheASupprimer = t;
        msgConfirmation = $"Supprimer '{t.Titre}' ?";
        afficherConfirmation = true;
    }

    private void ConfirmerSuppression()
    {
        if (tacheASupprimer is not null) taches.Remove(tacheASupprimer);
        afficherConfirmation = false;
    }
}
```

---

# Exemple complet : PrioriteBadge

```razor
@* Components/UI/PrioriteBadge.razor *@

<span class="badge @CssClass @SizeClass" title="Priorite : @Priorite">
    @if (AfficherIcone)
    {
        <span class="me-1">@Icone</span>
    }
    @Priorite
</span>

@code {
    [Parameter, EditorRequired]
    public Priorite Priorite { get; set; }

    [Parameter]
    public bool AfficherIcone { get; set; } = true;

    [Parameter]
    public string Taille { get; set; } = "normal"; // "small", "normal", "large"

    private string CssClass => Priorite switch
    {
        Priorite.Critique => "bg-danger",
        Priorite.Haute    => "bg-warning text-dark",
        Priorite.Moyenne  => "bg-info text-dark",
        Priorite.Basse    => "bg-secondary",
        _                 => "bg-light text-dark"
    };

    private string Icone => Priorite switch
    {
        Priorite.Critique => "!!",
        Priorite.Haute    => "!",
        Priorite.Moyenne  => "-",
        Priorite.Basse    => "~",
        _                 => ""
    };

    private string SizeClass => Taille switch
    {
        "small" => "badge-sm",
        "large" => "badge-lg fs-6",
        _       => ""
    };
}
```

---

# Resume des patterns de communication

```
1. Parent -> Enfant : [Parameter]
   <TaskCard Tache="@maTache" />

2. Enfant -> Parent : EventCallback<T>
   <TaskCard OnClick="HandleClick" />

3. Two-way binding : Value + ValueChanged
   <SearchBar @bind-Value="recherche" />

4. Contenu dynamique : RenderFragment
   <Card><p>Mon contenu</p></Card>

5. Contenu generique : RenderFragment<T>
   <Liste Items="@items">
       <ItemTemplate>@context.Nom</ItemTemplate>
   </Liste>
```

---

# Exercice : Creer un composant StatCard

### Consigne
Creez un composant `StatCard.razor` qui affiche une statistique :
- Titre (string, obligatoire)
- Valeur (string, obligatoire)
- Icone (string, optionnel)
- Couleur (string, defaut "primary")
- OnClick (EventCallback, optionnel)

### Utilisation attendue
```razor
<div class="row">
    <div class="col-md-3">
        <StatCard Titre="Total" Valeur="@total.ToString()" Couleur="primary" />
    </div>
    <div class="col-md-3">
        <StatCard Titre="En cours" Valeur="@enCours.ToString()" Couleur="warning" />
    </div>
    <div class="col-md-3">
        <StatCard Titre="Terminees" Valeur="@terminees.ToString()" Couleur="success" />
    </div>
    <div class="col-md-3">
        <StatCard Titre="En retard" Valeur="@enRetard.ToString()" Couleur="danger" />
    </div>
</div>
```

---

# Exercice : Solution StatCard

```razor
@* Components/UI/StatCard.razor *@

<div class="card border-@Couleur h-100 @(OnClick.HasDelegate ? "clickable" : "")"
     @onclick="HandleClick">
    <div class="card-body text-center">
        @if (!string.IsNullOrEmpty(Icone))
        {
            <div class="fs-2 mb-2">@Icone</div>
        }
        <h2 class="text-@Couleur mb-1">@Valeur</h2>
        <p class="text-muted mb-0">@Titre</p>
    </div>
</div>

@code {
    [Parameter, EditorRequired]
    public string Titre { get; set; } = "";

    [Parameter, EditorRequired]
    public string Valeur { get; set; } = "0";

    [Parameter]
    public string Icone { get; set; } = "";

    [Parameter]
    public string Couleur { get; set; } = "primary";

    [Parameter]
    public EventCallback OnClick { get; set; }

    private async Task HandleClick()
    {
        if (OnClick.HasDelegate)
            await OnClick.InvokeAsync();
    }
}
```

---

# Recapitulatif du Module 4

### Ce que vous avez appris :
- **[Parameter]** et **[EditorRequired]** pour recevoir des donnees
- **EventCallback&lt;T&gt;** pour la communication enfant vers parent
- **RenderFragment** et **RenderFragment&lt;T&gt;** pour le contenu dynamique
- **Two-way binding** personnalise avec Value/ValueChanged
- **CSS scoped** et `::deep` pour les styles isoles
- **Composition** de composants pour construire des pages complexes
- Patterns : TaskCard, SearchBar, PrioriteBadge, ConfirmDialog, StatCard

### Prochain module :
**Module 5** - Formulaires et Validation : EditForm, DataAnnotations, navigation avec parametres

---

# Questions ?

### Bonnes pratiques composants
- **Un composant = une responsabilite** (principe SRP)
- Privilegiez les **petits composants** reutilisables
- Utilisez `[EditorRequired]` pour les parametres obligatoires
- Nommez les callbacks avec le prefixe **On** (OnClick, OnChange)
- Documentez vos composants avec des commentaires XML

### Structure recommandee
```
Components/UI/          # Composants reutilisables
Components/Pages/       # Pages de l'application
Components/Layout/      # Mise en page
```
