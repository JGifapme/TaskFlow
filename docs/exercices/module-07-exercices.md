# Module 7 : EF Core et SQLite - Exercices

## Preparation

```bash
git checkout starter/module-07
git checkout -b travail/module-07
```

## Exercice 1 : Projet TaskFlow.Data

**Objectif** : Creer la couche d'acces aux donnees avec EF Core.

### Etape 1 : Creer le projet

```bash
dotnet new classlib -n TaskFlow.Data -o src/TaskFlow.Data
dotnet add src/TaskFlow.Data package Microsoft.EntityFrameworkCore.Sqlite
dotnet add src/TaskFlow.Web reference src/TaskFlow.Data
```

### Etape 2 : Creer Entities/Tache.cs

```csharp
namespace TaskFlow.Data.Entities;

public class Tache
{
    public int Id { get; set; }
    public string Titre { get; set; } = string.Empty;
    public string? Description { get; set; }
    public string Priorite { get; set; } = "Moyenne";
    public string Statut { get; set; } = "A faire";
    public DateTime DateCreation { get; set; } = DateTime.Now;
    public DateTime? DateEcheance { get; set; }
}
```

**Resultat** : Projet Data avec entite Tache.

## Exercice 2 : DbContext avec Fluent API

**Objectif** : Configurer le contexte EF Core et le seed data.

### Etape 1 : Creer TaskFlowDbContext.cs

```csharp
using Microsoft.EntityFrameworkCore;
using TaskFlow.Data.Entities;

namespace TaskFlow.Data;

public class TaskFlowDbContext : DbContext
{
    public TaskFlowDbContext(DbContextOptions<TaskFlowDbContext> options) : base(options) { }

    public DbSet<Tache> Taches => Set<Tache>();

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        modelBuilder.Entity<Tache>(entity =>
        {
            entity.HasKey(t => t.Id);
            entity.Property(t => t.Titre).IsRequired().HasMaxLength(100);
            entity.Property(t => t.Description).HasMaxLength(500);
            entity.Property(t => t.Priorite).IsRequired().HasMaxLength(20);
            entity.Property(t => t.Statut).IsRequired().HasMaxLength(20);
        });

        modelBuilder.Entity<Tache>().HasData(
            new Tache { Id = 1, Titre = "Configurer le projet", Priorite = "Haute", Statut = "Terminee", DateCreation = new DateTime(2025, 1, 1) },
            new Tache { Id = 2, Titre = "Creer les composants", Priorite = "Critique", Statut = "En cours", DateCreation = new DateTime(2025, 1, 2) },
            new Tache { Id = 3, Titre = "Ecrire les tests", Priorite = "Moyenne", Statut = "A faire", DateCreation = new DateTime(2025, 1, 3) }
        );
    }
}
```

**Resultat** : Contexte configure avec 3 taches initiales.

## Exercice 3 : Service EF Core

**Objectif** : Implementer ITacheService avec EF Core.

### Etape 1 : Creer Services/TacheServiceEF.cs dans TaskFlow.Web

```csharp
using TaskFlow.Data;
using TaskFlow.Web.Models;

namespace TaskFlow.Web.Services;

public class TacheServiceEF : ITacheService
{
    private readonly TaskFlowDbContext _db;
    public TacheServiceEF(TaskFlowDbContext db) => _db = db;

    public List<TacheModel> ObtenirTout() =>
        _db.Taches.Select(t => ToModel(t)).ToList();

    public TacheModel? ObtenirParId(int id)
    {
        var entity = _db.Taches.Find(id);
        return entity is null ? null : ToModel(entity);
    }

    public void Ajouter(TacheModel t)
    {
        _db.Taches.Add(new() { Titre = t.Titre, Description = t.Description, Priorite = t.Priorite, Statut = t.Statut, DateEcheance = t.DateEcheance });
        _db.SaveChanges();
    }

    public void Modifier(TacheModel t)
    {
        var entity = _db.Taches.Find(t.Id);
        if (entity is null) return;
        entity.Titre = t.Titre; entity.Description = t.Description;
        entity.Priorite = t.Priorite; entity.Statut = t.Statut;
        _db.SaveChanges();
    }

    public bool Supprimer(int id)
    {
        var entity = _db.Taches.Find(id);
        if (entity is null) return false;
        _db.Taches.Remove(entity);
        return _db.SaveChanges() > 0;
    }

    public List<TacheModel> Rechercher(string terme) =>
        _db.Taches.Where(t => t.Titre.Contains(terme)).Select(t => ToModel(t)).ToList();

    private static TacheModel ToModel(Data.Entities.Tache t) =>
        new() { Id = t.Id, Titre = t.Titre, Description = t.Description, Priorite = t.Priorite, Statut = t.Statut, DateEcheance = t.DateEcheance };
}
```

## Exercice 4 : Configurer Program.cs

**Objectif** : Enregistrer EF Core et creer la base au demarrage.

### Etape 1 : Modifier Program.cs

```csharp
using Microsoft.EntityFrameworkCore;
using TaskFlow.Data;

// Ajouter avant builder.Build()
builder.Services.AddDbContext<TaskFlowDbContext>(options =>
    options.UseSqlite("Data Source=taskflow.db"));
builder.Services.AddScoped<ITacheService, TacheServiceEF>();

// Ajouter apres var app = builder.Build()
using (var scope = app.Services.CreateScope())
{
    var db = scope.ServiceProvider.GetRequiredService<TaskFlowDbContext>();
    db.Database.EnsureCreated();
}
```

**Resultat** : L'application utilise SQLite, la base est creee automatiquement.

## Verification finale

```bash
git add .
git diff module/07-efcore-sqlite
```
