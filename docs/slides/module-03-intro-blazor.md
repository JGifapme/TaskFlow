# Module 3 : Introduction a Blazor
## Workshop TaskFlow - Blazor .NET 8
### Construisez des interfaces web interactives avec C#

---

# Objectifs du Module

- Comprendre ce qu'est Blazor et ses modes de rendu
- Maitriser la syntaxe Razor (directives, expressions, blocs de code)
- Creer des composants avec data binding et evenements
- Gerer le cycle de vie des composants
- Utiliser le systeme de navigation et de layout
- Appliquer le CSS scoped (isole)

---

# Qu'est-ce que Blazor ?

- Framework web de Microsoft pour creer des **interfaces interactives en C#**
- Pas besoin de JavaScript (ou presque) !
- Utilise la syntaxe **Razor** (melange HTML + C#)
- Fait partie de **ASP.NET Core** (.NET 8)

### Avantage principal
> Reutilisez vos competences C# pour le frontend ET le backend

---

# Les 3 modes de rendu Blazor (.NET 8)

| Mode | Execution | Interactivite | Usage |
|------|-----------|---------------|-------|
| **Server** | Serveur via SignalR | Temps reel | Apps internes, faible latence |
| **WebAssembly (WASM)** | Navigateur client | Apres chargement | Apps offline, PWA |
| **Auto** | Server puis WASM | Hybride | Meilleur des deux mondes |

### .NET 8 : mode de rendu par composant
```csharp
// Chaque composant peut choisir son mode
@rendermode InteractiveServer
@rendermode InteractiveWebAssembly
@rendermode InteractiveAuto
```

> Pour ce workshop, nous utiliserons **InteractiveServer**.

---

# Creer un projet Blazor .NET 8

```bash
# Creer le projet
dotnet new blazor -n TaskFlow.Web -int server

# Structure generee
TaskFlow.Web/
  |-- Components/
  |   |-- Layout/
  |   |   |-- MainLayout.razor
  |   |   |-- MainLayout.razor.css
  |   |   |-- NavMenu.razor
  |   |   |-- NavMenu.razor.css
  |   |-- Pages/
  |   |   |-- Home.razor
  |   |   |-- Counter.razor
  |   |   |-- Weather.razor
  |   |-- App.razor
  |   |-- Routes.razor
  |   |-- _Imports.razor
  |-- wwwroot/                # Fichiers statiques (CSS, JS, images)
  |-- Program.cs              # Configuration de l'application
  |-- appsettings.json
```

---

# Program.cs - Configuration

```csharp
// Program.cs
var builder = WebApplication.CreateBuilder(args);

// Ajouter les services Blazor
builder.Services.AddRazorComponents()
    .AddInteractiveServerComponents();

// Enregistrer nos services (injection de dependances)
builder.Services.AddScoped<ITacheService, TacheService>();

var app = builder.Build();

app.UseStaticFiles();
app.UseAntiforgery();

// Configurer le routing Blazor
app.MapRazorComponents<App>()
    .AddInteractiveServerRenderMode();

app.Run();
```

> `AddScoped` : une instance par connexion utilisateur (ideal pour Blazor Server).

---

# Fichiers .razor : anatomie

```razor
@* Directives (en haut du fichier) *@
@page "/taches"
@rendermode InteractiveServer
@using TaskFlow.Domain
@inject ITacheService TacheService

@* Section HTML (template) *@
<h3>Liste des taches</h3>

<ul>
    @foreach (var tache in taches)
    {
        <li>@tache.Titre</li>
    }
</ul>

@* Bloc de code C# *@
@code {
    private List<Tache> taches = new();

    protected override void OnInitialized()
    {
        taches = TacheService.ObtenirTout();
    }
}
```

---

# Syntaxe Razor : expressions

```razor
@* Expression simple : afficher une valeur *@
<p>Bonjour, @nom !</p>
<p>Date : @DateTime.Now.ToString("dd/MM/yyyy")</p>

@* Expression complexe : utiliser des parentheses *@
<p>Total : @(taches.Count) tache(s)</p>
<p>Statut : @(estTerminee ? "Terminee" : "En cours")</p>

@* Attributs dynamiques *@
<div class="@cssClasse">Contenu</div>
<input disabled="@estDesactive" />
<button class="btn @(estActif ? "btn-primary" : "btn-secondary")">
    Cliquer
</button>

@code {
    private string nom = "Marie";
    private bool estTerminee = false;
    private string cssClasse = "card";
    private bool estDesactive = false;
    private bool estActif = true;
}
```

---

# Syntaxe Razor : blocs conditionnels

```razor
<h3>Tableau de bord</h3>

@if (taches.Count == 0)
{
    <div class="alert alert-info">
        Aucune tache pour le moment. Commencez par en creer une !
    </div>
}
else if (taches.All(t => t.EstTerminee))
{
    <div class="alert alert-success">
        Toutes les taches sont terminees !
    </div>
}
else
{
    <p>Vous avez <strong>@taches.Count(t => !t.EstTerminee)</strong>
       tache(s) en cours.</p>

    <ul>
        @foreach (var tache in taches.Where(t => !t.EstTerminee))
        {
            <li class="@(tache.Priorite == Priorite.Haute ? "text-danger" : "")">
                @tache.Titre
            </li>
        }
    </ul>
}
```

---

# Syntaxe Razor : boucles

```razor
@* foreach : le plus courant *@
<table class="table">
    <thead>
        <tr>
            <th>Statut</th>
            <th>Titre</th>
            <th>Priorite</th>
        </tr>
    </thead>
    <tbody>
        @foreach (var tache in taches)
        {
            <tr>
                <td>@(tache.EstTerminee ? "V" : "O")</td>
                <td>@tache.Titre</td>
                <td>@tache.Priorite</td>
            </tr>
        }
    </tbody>
</table>

@* for : quand on a besoin de l'index *@
@for (int i = 0; i < taches.Count; i++)
{
    <p>@(i + 1). @taches[i].Titre</p>
}
```

---

# Directives principales

| Directive | Role | Exemple |
|-----------|------|---------|
| `@page` | Definir la route du composant | `@page "/taches"` |
| `@rendermode` | Mode de rendu interactif | `@rendermode InteractiveServer` |
| `@using` | Importer un namespace | `@using TaskFlow.Domain` |
| `@inject` | Injecter un service | `@inject ITacheService Service` |
| `@attribute` | Ajouter un attribut | `@attribute [Authorize]` |
| `@implements` | Implementer une interface | `@implements IDisposable` |
| `@inherits` | Heriter d'une classe | `@inherits ComponentBase` |
| `@typeparam` | Composant generique | `@typeparam TItem` |

---

# _Imports.razor : imports globaux

```razor
@* Components/_Imports.razor *@
@* Ces imports sont disponibles dans TOUS les composants *@

@using System.Net.Http
@using System.Net.Http.Json
@using Microsoft.AspNetCore.Components.Forms
@using Microsoft.AspNetCore.Components.Routing
@using Microsoft.AspNetCore.Components.Web
@using static Microsoft.AspNetCore.Components.Web.RenderMode
@using Microsoft.JSInterop
@using TaskFlow.Web
@using TaskFlow.Web.Components
@using TaskFlow.Domain
@using TaskFlow.Services
```

> Evite de repeter les `@using` dans chaque fichier .razor.

---

# Data Binding : one-way (unidirectionnel)

```razor
@page "/dashboard"
@rendermode InteractiveServer

<h3>Dashboard TaskFlow</h3>

@* One-way binding : C# -> HTML *@
<p>Nombre de taches : <strong>@totalTaches</strong></p>
<p>Derniere mise a jour : @derniereMaj.ToString("HH:mm:ss")</p>

<div class="progress">
    <div class="progress-bar" style="width: @pourcentage%">
        @pourcentage%
    </div>
</div>

<button class="btn btn-primary" @onclick="Rafraichir">
    Rafraichir
</button>

@code {
    private int totalTaches = 12;
    private int tachesTerminees = 5;
    private DateTime derniereMaj = DateTime.Now;

    private int pourcentage => totalTaches > 0
        ? tachesTerminees * 100 / totalTaches : 0;

    private void Rafraichir()
    {
        derniereMaj = DateTime.Now;
    }
}
```

---

# Data Binding : @bind (bidirectionnel)

```razor
@page "/recherche"
@rendermode InteractiveServer

<h3>Rechercher des taches</h3>

@* Two-way binding : C# <-> HTML *@
<input @bind="recherche" placeholder="Rechercher..." />
<p>Vous cherchez : @recherche</p>

@* Bind avec evenement specifique *@
<input @bind="recherche" @bind:event="oninput" />

@* Bind sur differents types *@
<input type="number" @bind="prioriteMin" />
<input type="date" @bind="dateDebut" />
<input type="checkbox" @bind="afficherTerminees" />
<select @bind="filtreCategorie">
    <option value="">Toutes</option>
    <option value="travail">Travail</option>
    <option value="personnel">Personnel</option>
</select>

@code {
    private string recherche = "";
    private int prioriteMin = 1;
    private DateTime dateDebut = DateTime.Today;
    private bool afficherTerminees = false;
    private string filtreCategorie = "";
}
```

---

# Evenements : @onclick, @onchange

```razor
@page "/taches"
@rendermode InteractiveServer

<h3>Mes taches (@taches.Count)</h3>

@foreach (var tache in taches)
{
    <div class="d-flex align-items-center mb-2">
        <input type="checkbox"
               checked="@tache.EstTerminee"
               @onchange="() => ToggleStatut(tache)" />

        <span class="ms-2 @(tache.EstTerminee ? "text-decoration-line-through" : "")">
            @tache.Titre
        </span>

        <button class="btn btn-sm btn-danger ms-auto"
                @onclick="() => Supprimer(tache)">
            Supprimer
        </button>
    </div>
}

@code {
    private List<Tache> taches = new();

    private void ToggleStatut(Tache tache)
        => tache.EstTerminee = !tache.EstTerminee;

    private void Supprimer(Tache tache)
        => taches.Remove(tache);
}
```

---

# Evenements : exemples supplementaires

```razor
@* Evenement avec argument *@
<button @onclick="@(e => Console.WriteLine($"Position: {e.ClientX},{e.ClientY}"))">
    Cliquer ici
</button>

@* Evenement clavier *@
<input @onkeydown="GererTouche" placeholder="Appuyez sur Entree..." />

@* Empecher le comportement par defaut *@
<form @onsubmit="Soumettre" @onsubmit:preventDefault>
    <button type="submit">Envoyer</button>
</form>

@* Arreter la propagation *@
<div @onclick="GererParent">
    <button @onclick="GererBouton" @onclick:stopPropagation>
        Bouton
    </button>
</div>

@code {
    private void GererTouche(KeyboardEventArgs e)
    {
        if (e.Key == "Enter")
            Console.WriteLine("Entree pressee !");
    }

    private void Soumettre() { /* ... */ }
    private void GererParent() { /* ... */ }
    private void GererBouton() { /* ... */ }
}
```

---

# Cycle de vie des composants

```
Composant cree
       |
       v
  OnInitialized()          -> Initialisation (1 seule fois)
  OnInitializedAsync()
       |
       v
  OnParametersSet()        -> Parametres recus/modifies
  OnParametersSetAsync()
       |
       v
  BuildRenderTree()        -> Rendu HTML
       |
       v
  OnAfterRender(true)      -> Premier rendu effectue
  OnAfterRenderAsync(true)
       |
       v
  [Interaction utilisateur] -> Re-rendu
       |
       v
  OnAfterRender(false)     -> Rendus suivants
       |
       v
  Dispose()                -> Composant supprime
```

---

# Cycle de vie : exemple pratique

```razor
@page "/taches"
@rendermode InteractiveServer
@inject ITacheService TacheService
@implements IDisposable

<h3>Mes taches</h3>

@if (chargement)
{
    <p><em>Chargement en cours...</em></p>
}
else
{
    @foreach (var tache in taches)
    {
        <p>@tache.Titre</p>
    }
}

@code {
    private List<Tache> taches = new();
    private bool chargement = true;

    protected override async Task OnInitializedAsync()
    {
        // Ideal pour charger les donnees
        await Task.Delay(500); // Simule un appel API
        taches = TacheService.ObtenirTout();
        chargement = false;
    }

    protected override void OnAfterRender(bool firstRender)
    {
        if (firstRender)
            Console.WriteLine("Premier rendu termine !");
    }

    public void Dispose()
    {
        Console.WriteLine("Composant detruit, ressources liberees.");
    }
}
```

---

# Navigation : @page et routes

```razor
@* Route simple *@
@page "/taches"

@* Route avec parametre *@
@page "/taches/{Id:int}"

@* Routes multiples *@
@page "/taches"
@page "/mes-taches"

@* Parametres optionnels *@
@page "/taches/{Page:int?}"

@code {
    [Parameter] public int Id { get; set; }
    [Parameter] public int? Page { get; set; }
}
```

### Types de contraintes de route
| Contrainte | Exemple | Correspond a |
|-----------|---------|-------------|
| `int` | `{Id:int}` | `123` |
| `bool` | `{Actif:bool}` | `true` / `false` |
| `guid` | `{Id:guid}` | GUID valide |
| `datetime` | `{Date:datetime}` | Date valide |

---

# Navigation : NavigationManager et NavLink

```razor
@page "/taches"
@rendermode InteractiveServer
@inject NavigationManager Navigation

<h3>Taches</h3>

@* NavLink : lien avec style actif automatique *@
<nav>
    <NavLink href="/taches" Match="NavLinkMatch.All">
        Toutes
    </NavLink>
    <NavLink href="/taches/actives">
        En cours
    </NavLink>
    <NavLink href="/taches/terminees">
        Terminees
    </NavLink>
</nav>

<button @onclick="AllerVersCreation">
    Nouvelle tache
</button>

@code {
    private void AllerVersCreation()
    {
        // Navigation programmatique
        Navigation.NavigateTo("/taches/creer");
    }

    private void AllerVersEdition(int id)
    {
        Navigation.NavigateTo($"/taches/modifier/{id}");
    }
}
```

---

# Layout : MainLayout

```razor
@* Components/Layout/MainLayout.razor *@
@inherits LayoutComponentBase

<div class="page">
    <div class="sidebar">
        <NavMenu />
    </div>

    <main>
        <div class="top-row px-4">
            <span class="fw-bold">TaskFlow</span>
            <span class="ms-auto">@DateTime.Now.ToString("dd/MM/yyyy")</span>
        </div>

        <article class="content px-4">
            @Body
        </article>

        <footer class="px-4 py-2 text-muted">
            TaskFlow Workshop &copy; 2026
        </footer>
    </main>
</div>
```

> `@Body` est le **RenderFragment** ou le contenu de la page est injecte.

---

# Layout : NavMenu

```razor
@* Components/Layout/NavMenu.razor *@
<div class="top-row ps-3 navbar navbar-dark">
    <div class="container-fluid">
        <a class="navbar-brand" href="">TaskFlow</a>
    </div>
</div>

<nav class="flex-column">
    <div class="nav-item px-3">
        <NavLink class="nav-link" href="" Match="NavLinkMatch.All">
            Accueil
        </NavLink>
    </div>
    <div class="nav-item px-3">
        <NavLink class="nav-link" href="taches">
            Mes taches
        </NavLink>
    </div>
    <div class="nav-item px-3">
        <NavLink class="nav-link" href="taches/creer">
            Nouvelle tache
        </NavLink>
    </div>
    <div class="nav-item px-3">
        <NavLink class="nav-link" href="dashboard">
            Tableau de bord
        </NavLink>
    </div>
</nav>
```

---

# CSS Isolation (.razor.css)

```css
/* Components/Pages/Taches.razor.css */
/* Ce CSS ne s'applique QU'A ce composant */

h3 {
    color: #1a73e8;
    border-bottom: 2px solid #1a73e8;
    padding-bottom: 8px;
}

.tache-card {
    border: 1px solid #dee2e6;
    border-radius: 8px;
    padding: 16px;
    margin-bottom: 12px;
    transition: box-shadow 0.2s;
}

.tache-card:hover {
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.tache-terminee {
    opacity: 0.6;
    text-decoration: line-through;
}

.priorite-haute {
    border-left: 4px solid #dc3545;
}
```

> Nommez le fichier exactement comme le composant : `MonComposant.razor.css`

---

# CSS Isolation : exemple complet

```razor
@* Components/Pages/Taches.razor *@
@page "/taches"
@rendermode InteractiveServer

<h3>Mes taches</h3>

@foreach (var tache in taches)
{
    <div class="tache-card
                @(tache.EstTerminee ? "tache-terminee" : "")
                @(tache.Priorite == Priorite.Haute ? "priorite-haute" : "")">
        <div class="tache-header">
            <input type="checkbox"
                   checked="@tache.EstTerminee"
                   @onchange="() => Toggle(tache)" />
            <strong>@tache.Titre</strong>
        </div>
        <p class="tache-description">@tache.Description</p>
    </div>
}

@code {
    private List<Tache> taches = new();

    protected override void OnInitialized()
    {
        taches = new List<Tache>
        {
            new() { Titre = "Apprendre Blazor", Priorite = Priorite.Haute },
            new() { Titre = "Creer les composants", Priorite = Priorite.Moyenne }
        };
    }

    private void Toggle(Tache t) => t.EstTerminee = !t.EstTerminee;
}
```

---

# Page complete : Liste des taches

```razor
@page "/taches"
@rendermode InteractiveServer
@inject ITacheService TacheService
@inject NavigationManager Navigation

<div class="d-flex justify-content-between align-items-center mb-3">
    <h3>Mes taches (@tachesFiltrees.Count)</h3>
    <button class="btn btn-primary" @onclick="Creer">+ Nouvelle tache</button>
</div>

<input @bind="recherche" @bind:event="oninput"
       class="form-control mb-3" placeholder="Rechercher..." />

@if (tachesFiltrees.Count == 0)
{
    <p class="text-muted">Aucune tache trouvee.</p>
}
else
{
    @foreach (var tache in tachesFiltrees)
    {
        <div class="card mb-2 p-3">
            <strong>@tache.Titre</strong>
            <span class="badge bg-info">@tache.Priorite</span>
        </div>
    }
}

@code {
    private List<Tache> taches = new();
    private string recherche = "";

    private List<Tache> tachesFiltrees => string.IsNullOrEmpty(recherche)
        ? taches
        : taches.Where(t => t.Titre.Contains(recherche,
            StringComparison.OrdinalIgnoreCase)).ToList();

    protected override void OnInitialized()
        => taches = TacheService.ObtenirTout();

    private void Creer()
        => Navigation.NavigateTo("/taches/creer");
}
```

---

# Exercice : Page d'accueil TaskFlow

### Consigne
Creez une page `Home.razor` qui affiche :
1. Un message de bienvenue avec le nom de l'utilisateur (saisi dans un champ)
2. Un compteur de taches (total, en cours, terminees)
3. Les 5 dernieres taches creees
4. Un bouton pour naviguer vers la liste des taches

### Points a implementer
- `@page "/"`
- `@bind` pour le champ nom
- `@foreach` pour la liste
- `@onclick` pour la navigation
- CSS scoped pour le style

---

# Recapitulatif du Module 3

### Ce que vous avez appris :
- **Blazor** : framework web C# avec 3 modes de rendu
- **Fichiers .razor** : melange HTML + C# avec directives
- **Syntaxe Razor** : expressions, conditions, boucles
- **Data binding** : one-way et two-way (`@bind`)
- **Evenements** : `@onclick`, `@onchange`, `@onkeydown`
- **Cycle de vie** : OnInitialized, OnParametersSet, OnAfterRender
- **Navigation** : `@page`, NavLink, NavigationManager
- **Layout** : MainLayout, NavMenu
- **CSS isolation** : styles scoped par composant

### Prochain module :
**Module 4** - Composants Blazor Avances : [Parameter], EventCallback, RenderFragment

---

# Questions ?

### Ressources
- Documentation Blazor : **https://learn.microsoft.com/aspnet/core/blazor/**
- Blazor School : **https://blazorschool.com/**
- Awesome Blazor : **https://github.com/AdrienTorris/awesome-blazor**

### Commandes rapides
```bash
dotnet new blazor -n MonApp -int server   # Creer un projet Blazor Server
dotnet watch                               # Hot reload pendant le dev
```
