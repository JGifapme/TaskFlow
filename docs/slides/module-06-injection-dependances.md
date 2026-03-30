# Module 6 : Injection de Dependances et Services

## Workshop TaskFlow - Blazor .NET 8

---

## Objectifs du Module

- Comprendre le concept d'injection de dependances (DI)
- Differencier couplage fort et couplage faible
- Creer et implementer des interfaces en C#
- Configurer les lifetimes des services
- Utiliser `@inject` dans les composants Razor

---

## Qu'est-ce que l'Injection de Dependances ?

> Un **design pattern** ou une classe recoit ses dependances de l'exterieur au lieu de les creer elle-meme.

**Sans DI :**
```csharp
public class TacheController
{
    private TacheService _service = new TacheService(); // couplage fort
}
```

**Avec DI :**
```csharp
public class TacheController
{
    private readonly ITacheService _service;

    public TacheController(ITacheService service) // injection
    {
        _service = service;
    }
}
```

---

## Pourquoi utiliser la DI ?

| Sans DI | Avec DI |
|---------|---------|
| Classes fortement couplees | Classes faiblement couplees |
| Difficile a tester | Facile a tester (mocks) |
| Changement = modification du code | Changement = configuration |
| Rigide | Flexible |

---

## Couplage Fort - Le Probleme

```csharp
public class GestionTaches
{
    // Couplage fort : depend directement de l'implementation
    private SqlTacheRepository _repo = new SqlTacheRepository();
    private EmailNotification _notif = new EmailNotification();

    public void AjouterTache(Tache tache)
    {
        _repo.Sauvegarder(tache);
        _notif.Envoyer("Nouvelle tache ajoutee");
    }
}
```

**Problemes :**
- Impossible de changer `SqlTacheRepository` sans modifier `GestionTaches`
- Impossible de tester sans base de donnees reelle
- Impossible d'envoyer des SMS au lieu d'emails

---

## Couplage Faible - La Solution

```csharp
public class GestionTaches
{
    private readonly ITacheRepository _repo;
    private readonly INotification _notif;

    public GestionTaches(ITacheRepository repo, INotification notif)
    {
        _repo = repo;
        _notif = notif;
    }

    public void AjouterTache(Tache tache)
    {
        _repo.Sauvegarder(tache);
        _notif.Envoyer("Nouvelle tache ajoutee");
    }
}
```

On depend d'**abstractions** (interfaces), pas d'implementations concretes.

---

## Les Interfaces en C#

Une **interface** definit un contrat : quelles methodes une classe doit implementer.

```csharp
public interface IVehicule
{
    void Demarrer();
    void Arreter();
    int Vitesse { get; }
}
```

- Prefixe `I` par convention
- Pas d'implementation, que des signatures
- Une classe peut implementer plusieurs interfaces

---

## Interface vs Classe Abstraite

| Interface | Classe Abstraite |
|-----------|-----------------|
| Que des signatures | Peut avoir du code |
| Heritage multiple | Heritage simple |
| Pas de champs | Peut avoir des champs |
| Contrat pur | Base commune |

En DI, on utilise principalement des **interfaces**.

---

## Creer ITacheService

```csharp
// Interfaces/ITacheService.cs
public interface ITacheService
{
    Task<List<Tache>> ObtenirToutesAsync();
    Task<Tache?> ObtenirParIdAsync(int id);
    Task AjouterAsync(Tache tache);
    Task MettreAJourAsync(Tache tache);
    Task SupprimerAsync(int id);
    Task<List<Tache>> RechercherAsync(string terme);
}
```

---

## Creer IExportService

```csharp
// Interfaces/IExportService.cs
public interface IExportService
{
    Task<byte[]> ExporterEnCsvAsync(List<Tache> taches);
    Task<byte[]> ExporterEnJsonAsync(List<Tache> taches);
    Task<byte[]> ExporterEnPdfAsync(List<Tache> taches);
    string ObtenirContentType(string format);
    string ObtenirNomFichier(string format);
}
```

---

## Implementer ITacheService

```csharp
// Services/TacheService.cs
public class TacheService : ITacheService
{
    private readonly List<Tache> _taches = new();
    private int _prochainId = 1;

    public Task<List<Tache>> ObtenirToutesAsync()
    {
        return Task.FromResult(_taches.ToList());
    }

    public Task<Tache?> ObtenirParIdAsync(int id)
    {
        var tache = _taches.FirstOrDefault(t => t.Id == id);
        return Task.FromResult(tache);
    }
    // ... suite
}
```

---

## Implementer ITacheService (suite)

```csharp
public Task AjouterAsync(Tache tache)
{
    tache.Id = _prochainId++;
    tache.DateCreation = DateTime.Now;
    _taches.Add(tache);
    return Task.CompletedTask;
}

public Task MettreAJourAsync(Tache tache)
{
    var existante = _taches.FirstOrDefault(t => t.Id == tache.Id);
    if (existante != null)
    {
        existante.Titre = tache.Titre;
        existante.Description = tache.Description;
        existante.Priorite = tache.Priorite;
        existante.EstTerminee = tache.EstTerminee;
    }
    return Task.CompletedTask;
}
```

---

## Implementer IExportService

```csharp
// Services/ExportService.cs
public class ExportService : IExportService
{
    public Task<byte[]> ExporterEnCsvAsync(List<Tache> taches)
    {
        var sb = new StringBuilder();
        sb.AppendLine("Id;Titre;Priorite;Terminee;DateCreation");

        foreach (var t in taches)
        {
            sb.AppendLine($"{t.Id};{t.Titre};{t.Priorite};" +
                         $"{t.EstTerminee};{t.DateCreation:yyyy-MM-dd}");
        }

        return Task.FromResult(Encoding.UTF8.GetBytes(sb.ToString()));
    }
}
```

---

## Le Conteneur DI de .NET

ASP.NET Core possede un **conteneur d'injection de dependances** integre.

```
┌─────────────────────────────────┐
│      Conteneur DI (.NET)        │
│                                 │
│  ITacheService -> TacheService  │
│  IExportService -> ExportService│
│  ILogger -> Logger              │
│                                 │
│  Resout automatiquement les     │
│  dependances a l'execution      │
└─────────────────────────────────┘
```

Pas besoin de librairie externe (Autofac, Ninject...).

---

## Les Lifetimes : Vue d'ensemble

| Lifetime | Duree de vie | Cas d'usage |
|----------|-------------|-------------|
| **Singleton** | Toute l'application | Cache, configuration |
| **Scoped** | Une requete HTTP | DbContext, services metier |
| **Transient** | Chaque injection | Services legers, sans etat |

---

## Singleton en detail

```csharp
builder.Services.AddSingleton<IMonService, MonService>();
```

```
Requete 1 ──> MonService (instance A)
Requete 2 ──> MonService (instance A)  ← meme instance !
Requete 3 ──> MonService (instance A)  ← meme instance !
```

**Attention :** thread-safety obligatoire !

**Usage typique :**
- Cache en memoire
- Configuration globale
- HttpClientFactory

---

## Scoped en detail

```csharp
builder.Services.AddScoped<IMonService, MonService>();
```

```
Requete 1 ──> MonService (instance A)
                └─> Composant X utilise instance A
                └─> Composant Y utilise instance A

Requete 2 ──> MonService (instance B)  ← nouvelle instance
```

**Usage typique :**
- DbContext Entity Framework
- Services avec etat par requete
- Unite de travail (Unit of Work)

---

## Transient en detail

```csharp
builder.Services.AddTransient<IMonService, MonService>();
```

```
Requete 1 ──> MonService (instance A)  ← pour Composant X
          ──> MonService (instance B)  ← pour Composant Y

Requete 2 ──> MonService (instance C)  ← nouvelle instance
```

**Usage typique :**
- Services sans etat
- Operations ponctuelles
- Validateurs

---

## Enregistrement dans Program.cs

```csharp
// Program.cs
var builder = WebApplication.CreateBuilder(args);

// Enregistrement des services
builder.Services.AddSingleton<ICacheService, CacheService>();
builder.Services.AddScoped<ITacheService, TacheService>();
builder.Services.AddTransient<IExportService, ExportService>();

// Blazor Server
builder.Services.AddRazorComponents()
    .AddInteractiveServerComponents();

var app = builder.Build();
```

---

## Enregistrement pour TaskFlow

```csharp
// Program.cs - Configuration de nos services
var builder = WebApplication.CreateBuilder(args);

// Services metier
builder.Services.AddScoped<ITacheService, TacheService>();
builder.Services.AddScoped<IExportService, ExportService>();

// Plus tard, on pourra changer l'implementation :
// builder.Services.AddScoped<ITacheService, TacheServiceEfCore>();

builder.Services.AddRazorComponents()
    .AddInteractiveServerComponents();

var app = builder.Build();
app.MapRazorComponents<App>()
    .AddInteractiveServerRenderMode();

app.Run();
```

---

## @inject dans les Composants Razor

```razor
@page "/taches"
@inject ITacheService TacheService
@inject IExportService ExportService

<h3>Liste des Taches</h3>

@foreach (var tache in taches)
{
    <div>@tache.Titre - @tache.Priorite</div>
}

@code {
    private List<Tache> taches = new();

    protected override async Task OnInitializedAsync()
    {
        taches = await TacheService.ObtenirToutesAsync();
    }
}
```

---

## @inject : Comment ca marche ?

`@inject` est un raccourci pour l'injection par propriete :

```csharp
// Equivalent C# de @inject ITacheService TacheService
[Inject]
public ITacheService TacheService { get; set; } = default!;
```

Le conteneur DI resout automatiquement le service au moment du rendu du composant.

---

## Injection par Constructeur (Services)

Dans les services non-Razor, on utilise le **constructeur** :

```csharp
public class TacheServiceEfCore : ITacheService
{
    private readonly AppDbContext _context;
    private readonly ILogger<TacheServiceEfCore> _logger;

    public TacheServiceEfCore(
        AppDbContext context,
        ILogger<TacheServiceEfCore> logger)
    {
        _context = context;
        _logger = logger;
    }

    public async Task<List<Tache>> ObtenirToutesAsync()
    {
        _logger.LogInformation("Recuperation des taches");
        return await _context.Taches.ToListAsync();
    }
}
```

---

## Changer d'implementation facilement

```csharp
// Developpement : service en memoire
if (builder.Environment.IsDevelopment())
{
    builder.Services.AddScoped<ITacheService, TacheServiceMemoire>();
}
// Production : service avec base de donnees
else
{
    builder.Services.AddScoped<ITacheService, TacheServiceEfCore>();
}
```

**Aucun changement** dans les composants ou les autres services !

---

## Enregistrer plusieurs implementations

```csharp
// Enregistrer plusieurs implementations de la meme interface
builder.Services.AddScoped<IExportService, CsvExportService>();
builder.Services.AddScoped<IExportService, JsonExportService>();
builder.Services.AddScoped<IExportService, PdfExportService>();

// Injecter toutes les implementations
public class ExportManager
{
    private readonly IEnumerable<IExportService> _exporters;

    public ExportManager(IEnumerable<IExportService> exporters)
    {
        _exporters = exporters;
    }
}
```

---

## Piege : Captive Dependency

**Ne jamais** injecter un service Scoped dans un Singleton !

```csharp
// ERREUR : le DbContext Scoped sera "capture" par le Singleton
builder.Services.AddSingleton<IMonSingleton, MonSingleton>();
builder.Services.AddScoped<AppDbContext>();

public class MonSingleton : IMonSingleton
{
    private readonly AppDbContext _db; // Probleme !

    public MonSingleton(AppDbContext db)
    {
        _db = db; // Ce DbContext ne sera jamais libere
    }
}
```

**Regle :** Singleton > Scoped > Transient (ordre de duree de vie decroissant)

---

## Avantage 1 : Testabilite

```csharp
// Test unitaire avec un mock
[Fact]
public async Task ObtenirTaches_RetourneListe()
{
    // Arrange - on cree un faux service
    var mockService = new Mock<ITacheService>();
    mockService.Setup(s => s.ObtenirToutesAsync())
        .ReturnsAsync(new List<Tache>
        {
            new() { Id = 1, Titre = "Test" }
        });

    var composant = new ListeTaches();
    composant.TacheService = mockService.Object;

    // Act
    await composant.OnInitializedAsync();

    // Assert
    Assert.Single(composant.Taches);
}
```

---

## Avantage 2 : Maintenabilite

```
Avant (sans DI) :
┌──────────┐     ┌──────────┐
│ Page A   │────>│ SqlRepo  │  Changement = modifier 5 fichiers
├──────────┤     └──────────┘
│ Page B   │────>│ SqlRepo  │
├──────────┤     └──────────┘
│ Service  │────>│ SqlRepo  │
└──────────┘     └──────────┘

Apres (avec DI) :
┌──────────┐     ┌──────────┐     ┌──────────┐
│ Page A   │────>│  IRepo   │<────│ SqlRepo  │
├──────────┤     │          │     └──────────┘
│ Page B   │────>│          │  Changement = 1 ligne
├──────────┤     │          │  dans Program.cs
│ Service  │────>│          │
└──────────┘     └──────────┘
```

---

## Avantage 3 : Flexibilite

```csharp
// Scenario : envoyer des notifications
public interface INotificationService
{
    Task EnvoyerAsync(string message, string destinataire);
}

// Implementation email
public class EmailNotification : INotificationService { ... }

// Implementation SMS
public class SmsNotification : INotificationService { ... }

// Implementation Push
public class PushNotification : INotificationService { ... }

// Changement dans Program.cs uniquement :
builder.Services.AddScoped<INotificationService, PushNotification>();
```

---

## IServiceProvider - Resolution manuelle

Parfois, on a besoin de resoudre un service manuellement :

```csharp
public class MonService
{
    private readonly IServiceProvider _provider;

    public MonService(IServiceProvider provider)
    {
        _provider = provider;
    }

    public void FaireQuelqueChose()
    {
        // Resolution manuelle (a eviter si possible)
        using var scope = _provider.CreateScope();
        var tacheService = scope.ServiceProvider
            .GetRequiredService<ITacheService>();

        // Utiliser tacheService...
    }
}
```

---

## Services integres de .NET

ASP.NET Core enregistre automatiquement de nombreux services :

```csharp
// Deja disponibles sans configuration
@inject NavigationManager Navigation
@inject ILogger<MonComposant> Logger
@inject IJSRuntime JS
@inject IConfiguration Config
@inject IWebHostEnvironment Env
```

```razor
@code {
    protected override void OnInitialized()
    {
        Logger.LogInformation("Composant initialise");
        var url = Navigation.Uri;
        var env = Config["MonParametre"];
    }
}
```

---

## Pattern : Service avec ILogger

```csharp
public class TacheService : ITacheService
{
    private readonly ILogger<TacheService> _logger;

    public TacheService(ILogger<TacheService> logger)
    {
        _logger = logger;
    }

    public async Task AjouterAsync(Tache tache)
    {
        _logger.LogInformation(
            "Ajout tache: {Titre}, Priorite: {Priorite}",
            tache.Titre, tache.Priorite);

        // ... logique d'ajout

        _logger.LogDebug("Tache {Id} ajoutee avec succes", tache.Id);
    }
}
```

---

## Schema recapitulatif

```
┌────────────────────────────────────────────┐
│              Program.cs                     │
│  builder.Services.AddScoped<ITacheService,  │
│                             TacheService>() │
└──────────────────┬─────────────────────────┘
                   │ enregistre
                   v
┌────────────────────────────────────────────┐
│          Conteneur DI .NET                  │
│  ┌───────────────┐  ┌──────────────────┐   │
│  │ ITacheService  │->│ TacheService     │   │
│  │ IExportService │->│ ExportService    │   │
│  └───────────────┘  └──────────────────┘   │
└──────────────────┬─────────────────────────┘
                   │ injecte
                   v
┌────────────────────────────────────────────┐
│         Composant Razor                     │
│  @inject ITacheService TacheService         │
└────────────────────────────────────────────┘
```

---

## Exercice pratique

1. Creer l'interface `ITacheService` avec les methodes CRUD
2. Creer l'interface `IExportService`
3. Implementer `TacheService` (en memoire)
4. Implementer `ExportService` (CSV)
5. Enregistrer les services dans `Program.cs` avec `AddScoped`
6. Utiliser `@inject` dans un composant pour afficher les taches

**Bonus :** Creer une deuxieme implementation de `ITacheService` et basculer entre les deux dans `Program.cs`.

---

## Resume du Module 6

- L'**injection de dependances** decouple les classes de leurs implementations
- Les **interfaces** definissent des contrats clairs
- **Singleton** : une instance pour toute l'app
- **Scoped** : une instance par requete (le plus courant)
- **Transient** : une nouvelle instance a chaque injection
- `@inject` permet d'utiliser les services dans Razor
- La DI ameliore la **testabilite**, la **maintenabilite** et la **flexibilite**
