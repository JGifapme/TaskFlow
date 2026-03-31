# Module 8 : API REST - Exercices

## Preparation

```bash
git checkout starter/module-08
git checkout -b travail/module-08
```

## Exercice 1 : Creer le projet API

**Objectif** : Creer TaskFlow.API avec Swagger.

### Etape 1 : Creer le projet

```bash
dotnet new webapi -n TaskFlow.API -o src/TaskFlow.API
dotnet add src/TaskFlow.API reference src/TaskFlow.Data
dotnet add src/TaskFlow.API package Microsoft.EntityFrameworkCore.Sqlite
dotnet add src/TaskFlow.API package Swashbuckle.AspNetCore
```

### Etape 2 : Configurer Program.cs

```csharp
using Microsoft.EntityFrameworkCore;
using TaskFlow.Data;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();

builder.Services.AddDbContext<TaskFlowDbContext>(options =>
    options.UseSqlite("Data Source=taskflow-api.db"));

var app = builder.Build();

app.UseSwagger();
app.UseSwaggerUI();
app.MapControllers();

using (var scope = app.Services.CreateScope())
{
    var db = scope.ServiceProvider.GetRequiredService<TaskFlowDbContext>();
    db.Database.EnsureCreated();
}

app.Run();
```

**Resultat** : API demarre avec Swagger sur /swagger.

## Exercice 2 : DTO et Controller

**Objectif** : Creer le controller CRUD pour les taches.

### Etape 1 : Creer DTOs/TacheDto.cs

```csharp
namespace TaskFlow.API.DTOs;

public class TacheDto
{
    public int Id { get; set; }
    public string Titre { get; set; } = string.Empty;
    public string? Description { get; set; }
    public string Priorite { get; set; } = "Moyenne";
    public string Statut { get; set; } = "A faire";
    public DateTime? DateEcheance { get; set; }
}

public class CreerTacheDto
{
    public string Titre { get; set; } = string.Empty;
    public string? Description { get; set; }
    public string Priorite { get; set; } = "Moyenne";
    public DateTime? DateEcheance { get; set; }
}
```

### Etape 2 : Creer Controllers/TachesController.cs

```csharp
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using TaskFlow.API.DTOs;
using TaskFlow.Data;
using TaskFlow.Data.Entities;

namespace TaskFlow.API.Controllers;

[ApiController]
[Route("api/[controller]")]
public class TachesController : ControllerBase
{
    private readonly TaskFlowDbContext _db;
    public TachesController(TaskFlowDbContext db) => _db = db;

    [HttpGet]
    public async Task<ActionResult<List<TacheDto>>> GetAll() =>
        await _db.Taches.Select(t => new TacheDto
        {
            Id = t.Id, Titre = t.Titre, Description = t.Description,
            Priorite = t.Priorite, Statut = t.Statut, DateEcheance = t.DateEcheance
        }).ToListAsync();

    [HttpGet("{id}")]
    public async Task<ActionResult<TacheDto>> GetById(int id)
    {
        var tache = await _db.Taches.FindAsync(id);
        if (tache is null) return NotFound();
        return new TacheDto { Id = tache.Id, Titre = tache.Titre, Priorite = tache.Priorite, Statut = tache.Statut };
    }

    [HttpPost]
    public async Task<ActionResult<TacheDto>> Create(CreerTacheDto dto)
    {
        var tache = new Tache { Titre = dto.Titre, Description = dto.Description, Priorite = dto.Priorite, DateEcheance = dto.DateEcheance };
        _db.Taches.Add(tache);
        await _db.SaveChangesAsync();
        return CreatedAtAction(nameof(GetById), new { id = tache.Id }, new TacheDto { Id = tache.Id, Titre = tache.Titre });
    }

    [HttpPut("{id}")]
    public async Task<IActionResult> Update(int id, TacheDto dto)
    {
        var tache = await _db.Taches.FindAsync(id);
        if (tache is null) return NotFound();
        tache.Titre = dto.Titre; tache.Description = dto.Description;
        tache.Priorite = dto.Priorite; tache.Statut = dto.Statut;
        await _db.SaveChangesAsync();
        return NoContent();
    }

    [HttpDelete("{id}")]
    public async Task<IActionResult> Delete(int id)
    {
        var tache = await _db.Taches.FindAsync(id);
        if (tache is null) return NotFound();
        _db.Taches.Remove(tache);
        await _db.SaveChangesAsync();
        return NoContent();
    }
}
```

**Resultat** : CRUD complet testable via Swagger.

## Exercice 3 : Configurer CORS

**Objectif** : Permettre au frontend Blazor d'appeler l'API.

### Etape 1 : Ajouter dans Program.cs (avant builder.Build())

```csharp
builder.Services.AddCors(options =>
    options.AddPolicy("AllowBlazor", policy =>
        policy.WithOrigins("https://localhost:5001")
              .AllowAnyHeader()
              .AllowAnyMethod()));
```

### Etape 2 : Ajouter apres app creation

```csharp
app.UseCors("AllowBlazor");
```

**Resultat** : Le frontend peut appeler l'API sans erreur CORS.

## Exercice 4 : Tester avec Swagger

### Etape 1 : Lancer et tester

```bash
dotnet run --project src/TaskFlow.API
```

Ouvrir https://localhost:5002/swagger et tester chaque endpoint.

## Verification finale

```bash
git add .
git diff module/08-api-rest
```
