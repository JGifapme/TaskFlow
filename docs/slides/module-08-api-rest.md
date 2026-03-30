# Module 8 : API REST avec ASP.NET Core

## Workshop TaskFlow - Blazor .NET 8

---

## Objectifs du Module

- Comprendre les principes d'une API REST
- Connaitre les verbes HTTP et codes de retour
- Creer des controleurs API avec ASP.NET Core
- Utiliser les attributs de routage
- Configurer Swagger/OpenAPI
- Appeler l'API depuis Blazor avec HttpClient
- Implementer le pattern Repository/Service

---

## Qu'est-ce qu'une API REST ?

> **REST** = Representational State Transfer

Une API REST expose des **ressources** accessibles via des **URL** et manipulees avec des **verbes HTTP**.

```
Client (Blazor)  ──HTTP──>  Serveur (API)  ──>  Base de donnees

GET /api/taches          →  Liste des taches
GET /api/taches/5        →  Tache avec Id=5
POST /api/taches         →  Creer une tache
PUT /api/taches/5        →  Modifier la tache 5
DELETE /api/taches/5     →  Supprimer la tache 5
```

---

## Les verbes HTTP

| Verbe | Action | Idempotent | Corps |
|-------|--------|------------|-------|
| **GET** | Lire | Oui | Non |
| **POST** | Creer | Non | Oui |
| **PUT** | Remplacer | Oui | Oui |
| **PATCH** | Modifier partiellement | Non | Oui |
| **DELETE** | Supprimer | Oui | Non |

**Idempotent** = meme resultat si on repete l'appel.

---

## Codes de retour HTTP

| Code | Signification | Utilisation |
|------|--------------|-------------|
| **200** | OK | GET, PUT, DELETE reussis |
| **201** | Created | POST reussi |
| **204** | No Content | DELETE reussi (sans corps) |
| **400** | Bad Request | Donnees invalides |
| **401** | Unauthorized | Non authentifie |
| **403** | Forbidden | Non autorise |
| **404** | Not Found | Ressource inexistante |
| **500** | Server Error | Erreur interne |

---

## Structure d'un projet API

```
TaskFlow.Api/
├── Controllers/
│   ├── TachesController.cs
│   └── CategoriesController.cs
├── Data/
│   └── AppDbContext.cs
├── Models/
│   ├── Tache.cs
│   └── Categorie.cs
├── Services/
│   ├── ITacheService.cs
│   └── TacheService.cs
├── Program.cs
└── appsettings.json
```

---

## [ApiController] et [Route]

```csharp
using Microsoft.AspNetCore.Mvc;

[ApiController]                    // Active la validation automatique
[Route("api/[controller]")]       // Route : /api/taches
public class TachesController : ControllerBase
{
    private readonly ITacheService _service;

    public TachesController(ITacheService service)
    {
        _service = service;
    }
}
```

- `[ApiController]` : validation du modele automatique, reponses 400 auto
- `[Route]` : definit le prefixe de route
- `ControllerBase` : classe de base sans support des vues (pas `Controller`)

---

## ActionResult<T>

`ActionResult<T>` permet de retourner soit un **resultat** soit un **code d'erreur** :

```csharp
// Peut retourner : Ok(tache) OU NotFound()
public async Task<ActionResult<Tache>> Get(int id)
{
    var tache = await _service.ObtenirParIdAsync(id);
    if (tache == null)
        return NotFound();       // 404
    return Ok(tache);            // 200 + JSON
}
```

Methodes helper de `ControllerBase` :
- `Ok(data)` → 200
- `Created(uri, data)` → 201
- `NoContent()` → 204
- `BadRequest(errors)` → 400
- `NotFound()` → 404

---

## [HttpGet] - Lire toutes les taches

```csharp
[HttpGet]                          // GET /api/taches
public async Task<ActionResult<List<Tache>>> GetAll()
{
    var taches = await _service.ObtenirToutesAsync();
    return Ok(taches);
}

[HttpGet("{id}")]                  // GET /api/taches/5
public async Task<ActionResult<Tache>> GetById(int id)
{
    var tache = await _service.ObtenirParIdAsync(id);
    if (tache == null)
        return NotFound();
    return Ok(tache);
}
```

---

## [HttpGet] avec parametres de requete

```csharp
// GET /api/taches/rechercher?terme=blazor&priorite=Haute
[HttpGet("rechercher")]
public async Task<ActionResult<List<Tache>>> Rechercher(
    [FromQuery] string? terme,
    [FromQuery] Priorite? priorite)
{
    var taches = await _service.RechercherAsync(terme, priorite);
    return Ok(taches);
}

// GET /api/taches/paginee?page=1&taille=10
[HttpGet("paginee")]
public async Task<ActionResult<PageResult<Tache>>> GetPaginee(
    [FromQuery] int page = 1,
    [FromQuery] int taille = 10)
{
    var resultat = await _service.ObtenirPagineeAsync(page, taille);
    return Ok(resultat);
}
```

---

## [HttpPost] - Creer une tache

```csharp
[HttpPost]                         // POST /api/taches
public async Task<ActionResult<Tache>> Create(
    [FromBody] Tache tache)
{
    // La validation est automatique grace a [ApiController]
    await _service.AjouterAsync(tache);

    // Retourne 201 Created avec l'URL de la nouvelle ressource
    return CreatedAtAction(
        nameof(GetById),           // Action pour obtenir la ressource
        new { id = tache.Id },     // Parametres de route
        tache);                    // Corps de la reponse
}
```

**Reponse :**
```
HTTP 201 Created
Location: /api/taches/42
Body: { "id": 42, "titre": "Ma tache", ... }
```

---

## [HttpPut] - Modifier une tache

```csharp
[HttpPut("{id}")]                  // PUT /api/taches/5
public async Task<ActionResult> Update(
    int id,
    [FromBody] Tache tache)
{
    if (id != tache.Id)
        return BadRequest("L'Id ne correspond pas");

    var existante = await _service.ObtenirParIdAsync(id);
    if (existante == null)
        return NotFound();

    await _service.MettreAJourAsync(tache);
    return NoContent();            // 204
}
```

---

## [HttpDelete] - Supprimer une tache

```csharp
[HttpDelete("{id}")]               // DELETE /api/taches/5
public async Task<ActionResult> Delete(int id)
{
    var tache = await _service.ObtenirParIdAsync(id);
    if (tache == null)
        return NotFound();

    await _service.SupprimerAsync(id);
    return NoContent();            // 204
}
```

---

## Controleur complet : CategoriesController

```csharp
[ApiController]
[Route("api/[controller]")]
public class CategoriesController : ControllerBase
{
    private readonly AppDbContext _context;

    public CategoriesController(AppDbContext context)
    {
        _context = context;
    }

    [HttpGet]
    public async Task<ActionResult<List<Categorie>>> GetAll()
    {
        return Ok(await _context.Categories
            .Include(c => c.Taches)
            .ToListAsync());
    }

    [HttpGet("{id}")]
    public async Task<ActionResult<Categorie>> GetById(int id)
    {
        var cat = await _context.Categories.FindAsync(id);
        return cat == null ? NotFound() : Ok(cat);
    }
}
```

---

## Validation du modele

```csharp
using System.ComponentModel.DataAnnotations;

public class TacheCreateDto
{
    [Required(ErrorMessage = "Le titre est obligatoire")]
    [StringLength(200, MinimumLength = 3)]
    public string Titre { get; set; } = string.Empty;

    [StringLength(1000)]
    public string? Description { get; set; }

    [Range(0, 2, ErrorMessage = "Priorite invalide")]
    public Priorite Priorite { get; set; }

    [Required]
    public int CategorieId { get; set; }
}
```

Avec `[ApiController]`, si le modele est invalide, ASP.NET retourne automatiquement un **400 Bad Request**.

---

## DTOs : Data Transfer Objects

```csharp
// Ne pas exposer les entites directement !
// Utiliser des DTOs

public class TacheDto
{
    public int Id { get; set; }
    public string Titre { get; set; } = string.Empty;
    public string? Description { get; set; }
    public string Priorite { get; set; } = string.Empty;
    public bool EstTerminee { get; set; }
    public string NomCategorie { get; set; } = string.Empty;
}

// Mapping dans le controleur
var dto = new TacheDto
{
    Id = tache.Id,
    Titre = tache.Titre,
    Priorite = tache.Priorite.ToString(),
    NomCategorie = tache.Categorie.Nom
};
```

---

## Swagger / OpenAPI

Swagger genere une **documentation interactive** de votre API.

```csharp
// Program.cs
var builder = WebApplication.CreateBuilder(args);

builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();

var app = builder.Build();

if (app.Environment.IsDevelopment())
{
    app.UseSwagger();
    app.UseSwaggerUI();   // Accessible a /swagger
}

app.MapControllers();
app.Run();
```

Naviguez vers `https://localhost:5001/swagger` pour tester votre API.

---

## Swagger : Personnalisation

```csharp
builder.Services.AddSwaggerGen(options =>
{
    options.SwaggerDoc("v1", new OpenApiInfo
    {
        Title = "TaskFlow API",
        Version = "v1",
        Description = "API de gestion de taches pour le workshop Blazor",
        Contact = new OpenApiContact
        {
            Name = "Equipe TaskFlow"
        }
    });
});
```

Ajoutez des commentaires XML pour enrichir la documentation :

```csharp
/// <summary>
/// Recupere toutes les taches.
/// </summary>
/// <returns>Liste des taches</returns>
[HttpGet]
public async Task<ActionResult<List<TacheDto>>> GetAll() { ... }
```

---

## CORS : Cross-Origin Resource Sharing

Si le frontend Blazor et l'API sont sur des ports differents :

```csharp
// Program.cs
builder.Services.AddCors(options =>
{
    options.AddPolicy("AllowBlazor", policy =>
    {
        policy.WithOrigins("https://localhost:5002")
              .AllowAnyHeader()
              .AllowAnyMethod();
    });
});

var app = builder.Build();

app.UseCors("AllowBlazor");  // Avant MapControllers
app.MapControllers();
```

**CORS** autorise le navigateur a appeler une API sur un domaine different.

---

## HttpClient dans Blazor

```csharp
// Program.cs (Blazor Client)
builder.Services.AddScoped(sp =>
    new HttpClient
    {
        BaseAddress = new Uri("https://localhost:5001")
    });
```

```razor
@page "/taches"
@inject HttpClient Http

@code {
    private List<TacheDto> taches = new();

    protected override async Task OnInitializedAsync()
    {
        taches = await Http.GetFromJsonAsync<List<TacheDto>>(
            "api/taches") ?? new();
    }
}
```

---

## HttpClient : Operations CRUD

```csharp
// GET - Lire
var taches = await Http.GetFromJsonAsync<List<TacheDto>>("api/taches");

// GET par Id
var tache = await Http.GetFromJsonAsync<TacheDto>("api/taches/5");

// POST - Creer
var response = await Http.PostAsJsonAsync("api/taches", nouvelleTache);
if (response.IsSuccessStatusCode)
{
    var creee = await response.Content.ReadFromJsonAsync<TacheDto>();
}

// PUT - Modifier
await Http.PutAsJsonAsync($"api/taches/{tache.Id}", tache);

// DELETE - Supprimer
await Http.DeleteAsync($"api/taches/{tache.Id}");
```

---

## Gestion des erreurs HttpClient

```csharp
try
{
    var response = await Http.GetAsync("api/taches/999");

    if (response.IsSuccessStatusCode)
    {
        var tache = await response.Content
            .ReadFromJsonAsync<TacheDto>();
        // Traiter la tache
    }
    else if (response.StatusCode == HttpStatusCode.NotFound)
    {
        message = "Tache non trouvee";
    }
    else
    {
        message = $"Erreur : {response.StatusCode}";
    }
}
catch (HttpRequestException ex)
{
    message = $"Erreur reseau : {ex.Message}";
}
```

---

## Pattern Repository

```csharp
// Repositories/ITacheRepository.cs
public interface ITacheRepository
{
    Task<List<Tache>> ObtenirToutesAsync();
    Task<Tache?> ObtenirParIdAsync(int id);
    Task AjouterAsync(Tache tache);
    Task MettreAJourAsync(Tache tache);
    Task SupprimerAsync(int id);
}

// Repositories/TacheRepository.cs
public class TacheRepository : ITacheRepository
{
    private readonly AppDbContext _context;

    public TacheRepository(AppDbContext context)
    {
        _context = context;
    }

    public async Task<List<Tache>> ObtenirToutesAsync()
    {
        return await _context.Taches
            .Include(t => t.Categorie)
            .ToListAsync();
    }
    // ... autres methodes
}
```

---

## Pattern Service (au-dessus du Repository)

```csharp
// Services/TacheService.cs
public class TacheService : ITacheService
{
    private readonly ITacheRepository _repo;
    private readonly ILogger<TacheService> _logger;

    public TacheService(ITacheRepository repo,
                        ILogger<TacheService> logger)
    {
        _repo = repo;
        _logger = logger;
    }

    public async Task AjouterAsync(Tache tache)
    {
        // Logique metier
        tache.DateCreation = DateTime.UtcNow;

        if (string.IsNullOrWhiteSpace(tache.Titre))
            throw new ArgumentException("Le titre est requis");

        _logger.LogInformation("Ajout tache: {Titre}", tache.Titre);
        await _repo.AjouterAsync(tache);
    }
}
```

---

## Architecture en couches

```
┌──────────────────────┐
│     Controleur       │  Recoit les requetes HTTP
│  TachesController    │  Valide, retourne les reponses
└──────────┬───────────┘
           │
┌──────────▼───────────┐
│      Service         │  Logique metier
│   TacheService       │  Validation, transformation
└──────────┬───────────┘
           │
┌──────────▼───────────┐
│    Repository        │  Acces aux donnees
│  TacheRepository     │  Requetes EF Core
└──────────┬───────────┘
           │
┌──────────▼───────────┐
│     DbContext        │  Base de donnees
│   AppDbContext       │
└──────────────────────┘
```

---

## Enregistrement dans Program.cs

```csharp
var builder = WebApplication.CreateBuilder(args);

// Base de donnees
builder.Services.AddDbContext<AppDbContext>(options =>
    options.UseSqlite("Data Source=taskflow.db"));

// Repositories
builder.Services.AddScoped<ITacheRepository, TacheRepository>();

// Services
builder.Services.AddScoped<ITacheService, TacheService>();

// API
builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();
builder.Services.AddCors(/* ... */);

var app = builder.Build();
app.UseCors("AllowBlazor");
app.MapControllers();
app.Run();
```

---

## Minimal APIs (alternative)

ASP.NET Core 8 offre aussi les **Minimal APIs** :

```csharp
// Program.cs - sans controleur !
var app = builder.Build();

app.MapGet("/api/taches", async (ITacheService service) =>
    Results.Ok(await service.ObtenirToutesAsync()));

app.MapGet("/api/taches/{id}", async (int id, ITacheService service) =>
{
    var tache = await service.ObtenirParIdAsync(id);
    return tache is not null ? Results.Ok(tache) : Results.NotFound();
});

app.MapPost("/api/taches", async (Tache tache, ITacheService service) =>
{
    await service.AjouterAsync(tache);
    return Results.Created($"/api/taches/{tache.Id}", tache);
});

app.Run();
```

Plus concis, ideal pour les petites APIs.

---

## Tester l'API avec curl

```bash
# GET toutes les taches
curl https://localhost:5001/api/taches

# GET une tache par Id
curl https://localhost:5001/api/taches/1

# POST creer une tache
curl -X POST https://localhost:5001/api/taches \
  -H "Content-Type: application/json" \
  -d '{"titre":"Nouvelle tache","priorite":1,"categorieId":1}'

# PUT modifier
curl -X PUT https://localhost:5001/api/taches/1 \
  -H "Content-Type: application/json" \
  -d '{"id":1,"titre":"Tache modifiee","priorite":2}'

# DELETE supprimer
curl -X DELETE https://localhost:5001/api/taches/1
```

---

## Exercice pratique

1. Creer un projet API ASP.NET Core
2. Implementer `TachesController` avec les 5 endpoints CRUD
3. Configurer Swagger et tester les endpoints
4. Ajouter CORS pour autoriser les appels depuis Blazor
5. Creer un service Blazor qui utilise `HttpClient` pour appeler l'API
6. Afficher les taches dans un composant Blazor via l'API

**Bonus :** Implementer la pagination et la recherche dans l'API.

---

## Resume du Module 8

- Une **API REST** expose des ressources via HTTP
- Les **verbes HTTP** (GET, POST, PUT, DELETE) correspondent aux operations CRUD
- Les **codes de retour** indiquent le resultat de l'operation
- `[ApiController]` et `ControllerBase` simplifient la creation d'APIs
- **Swagger** genere une documentation interactive
- **CORS** autorise les appels cross-origin
- **HttpClient** dans Blazor consomme l'API
- Le pattern **Repository/Service** separe les responsabilites
