# Module 7 : Entity Framework Core et SQLite

## Workshop TaskFlow - Blazor .NET 8

---

## Objectifs du Module

- Comprendre le role d'un ORM
- Configurer Entity Framework Core avec SQLite
- Creer un DbContext et des DbSet
- Configurer les entites avec Fluent API
- Gerer les relations entre entites
- Effectuer des operations CRUD avec EF Core
- Remplacer le service en memoire par EF Core

---

## Qu'est-ce qu'un ORM ?

> **ORM** = Object-Relational Mapping

Fait le pont entre le monde **objet** (C#) et le monde **relationnel** (SQL).

```
┌──────────────┐          ┌──────────────┐
│   C# Object  │  <─ORM─> │  Table SQL   │
│              │          │              │
│ class Tache  │          │ CREATE TABLE │
│ {            │          │ Taches (     │
│   int Id     │  ──────> │   Id INT,    │
│   string Titre│          │   Titre TEXT │
│ }            │          │ )            │
└──────────────┘          └──────────────┘
```

Plus besoin d'ecrire du SQL manuellement !

---

## Entity Framework Core

**EF Core** est l'ORM officiel de Microsoft pour .NET.

**Avantages :**
- Requetes en LINQ (pas de SQL brut)
- Migrations automatiques du schema
- Support multi-bases : SQLite, SQL Server, PostgreSQL...
- Suivi des modifications (Change Tracking)
- Chargement paresseux / avide

**Version actuelle :** EF Core 8 (avec .NET 8)

---

## Pourquoi SQLite ?

| SQLite | SQL Server |
|--------|------------|
| Fichier unique | Serveur complet |
| Zero configuration | Installation requise |
| Ideal pour dev/prototype | Ideal pour production |
| Leger et rapide | Robuste et scalable |
| Integre dans .NET | Licence separee |

Parfait pour notre workshop et pour les applications de bureau / mobile.

---

## Installation des packages NuGet

```bash
# Package principal EF Core pour SQLite
dotnet add package Microsoft.EntityFrameworkCore.Sqlite

# Outils pour les migrations
dotnet add package Microsoft.EntityFrameworkCore.Tools

# Package de design (pour les commandes CLI)
dotnet add package Microsoft.EntityFrameworkCore.Design
```

Ou via le fichier `.csproj` :

```xml
<PackageReference Include="Microsoft.EntityFrameworkCore.Sqlite"
                  Version="8.0.0" />
<PackageReference Include="Microsoft.EntityFrameworkCore.Tools"
                  Version="8.0.0" />
```

---

## Les entites du projet TaskFlow

```csharp
// Models/Tache.cs
public class Tache
{
    public int Id { get; set; }
    public string Titre { get; set; } = string.Empty;
    public string? Description { get; set; }
    public Priorite Priorite { get; set; }
    public bool EstTerminee { get; set; }
    public DateTime DateCreation { get; set; }
    public DateTime? DateEcheance { get; set; }

    // Cle etrangere
    public int CategorieId { get; set; }
    // Propriete de navigation
    public Categorie Categorie { get; set; } = null!;

    // Relation many-to-many
    public List<Etiquette> Etiquettes { get; set; } = new();
}
```

---

## Entites complementaires

```csharp
// Models/Categorie.cs
public class Categorie
{
    public int Id { get; set; }
    public string Nom { get; set; } = string.Empty;
    public string? Couleur { get; set; }

    // Navigation inverse (one-to-many)
    public List<Tache> Taches { get; set; } = new();
}

// Models/Etiquette.cs
public class Etiquette
{
    public int Id { get; set; }
    public string Nom { get; set; } = string.Empty;

    // Navigation inverse (many-to-many)
    public List<Tache> Taches { get; set; } = new();
}
```

---

## DbContext : Le coeur d'EF Core

```csharp
// Data/AppDbContext.cs
using Microsoft.EntityFrameworkCore;

public class AppDbContext : DbContext
{
    public AppDbContext(DbContextOptions<AppDbContext> options)
        : base(options)
    {
    }

    // Chaque DbSet = une table dans la base de donnees
    public DbSet<Tache> Taches => Set<Tache>();
    public DbSet<Categorie> Categories => Set<Categorie>();
    public DbSet<Etiquette> Etiquettes => Set<Etiquette>();
}
```

Le `DbContext` gere la connexion, le suivi des entites et les requetes.

---

## Configuration Fluent API

```csharp
// Dans AppDbContext.cs
protected override void OnModelCreating(ModelBuilder modelBuilder)
{
    // Configuration de l'entite Tache
    modelBuilder.Entity<Tache>(entity =>
    {
        entity.HasKey(t => t.Id);

        entity.Property(t => t.Titre)
            .IsRequired()
            .HasMaxLength(200);

        entity.Property(t => t.Description)
            .HasMaxLength(1000);

        entity.Property(t => t.Priorite)
            .HasConversion<string>(); // enum -> string en DB

        entity.Property(t => t.DateCreation)
            .HasDefaultValueSql("datetime('now')");
    });
}
```

---

## Fluent API vs Data Annotations

```csharp
// Approche Data Annotations
public class Tache
{
    [Key]
    public int Id { get; set; }

    [Required]
    [MaxLength(200)]
    public string Titre { get; set; } = string.Empty;
}

// Approche Fluent API (recommandee)
modelBuilder.Entity<Tache>(entity =>
{
    entity.HasKey(t => t.Id);
    entity.Property(t => t.Titre)
        .IsRequired()
        .HasMaxLength(200);
});
```

Fluent API est plus puissant et garde les modeles propres.

---

## Relation One-to-Many

Une **Categorie** a plusieurs **Taches** :

```csharp
modelBuilder.Entity<Tache>(entity =>
{
    entity.HasOne(t => t.Categorie)       // Tache -> 1 Categorie
        .WithMany(c => c.Taches)          // Categorie -> N Taches
        .HasForeignKey(t => t.CategorieId)
        .OnDelete(DeleteBehavior.Cascade);
});
```

```
┌────────────┐       ┌────────────┐
│ Categorie  │ 1───N │   Tache    │
│            │       │            │
│ Id         │       │ Id         │
│ Nom        │       │ CategorieId│ (FK)
└────────────┘       └────────────┘
```

---

## Relation Many-to-Many

Une **Tache** peut avoir plusieurs **Etiquettes** et vice-versa :

```csharp
modelBuilder.Entity<Tache>(entity =>
{
    entity.HasMany(t => t.Etiquettes)
        .WithMany(e => e.Taches)
        .UsingEntity(j => j.ToTable("TacheEtiquettes"));
});
```

```
┌────────┐     ┌──────────────────┐     ┌───────────┐
│ Tache  │ N─N │ TacheEtiquettes  │ N─N │ Etiquette │
│        │     │                  │     │           │
│ Id     │     │ TacheId (FK)     │     │ Id        │
│        │     │ EtiquetteId (FK) │     │ Nom       │
└────────┘     └──────────────────┘     └───────────┘
```

EF Core cree automatiquement la table de jonction.

---

## Migrations : Concept

Les **migrations** synchronisent le schema C# avec la base de donnees.

```
Modele C#  ──migration──>  Script SQL  ──apply──>  Base de donnees
```

```bash
# Creer une migration
dotnet ef migrations add InitialCreate

# Appliquer la migration
dotnet ef database update

# Voir le SQL genere
dotnet ef migrations script
```

Chaque migration est un fichier C# horodate dans le dossier `Migrations/`.

---

## Anatomie d'une Migration

```csharp
// Migrations/20240101120000_InitialCreate.cs
public partial class InitialCreate : Migration
{
    protected override void Up(MigrationBuilder migrationBuilder)
    {
        migrationBuilder.CreateTable(
            name: "Categories",
            columns: table => new
            {
                Id = table.Column<int>(nullable: false)
                    .Annotation("Sqlite:Autoincrement", true),
                Nom = table.Column<string>(maxLength: 100)
            },
            constraints: table =>
            {
                table.PrimaryKey("PK_Categories", x => x.Id);
            });
    }

    protected override void Down(MigrationBuilder migrationBuilder)
    {
        migrationBuilder.DropTable(name: "Categories");
    }
}
```

---

## EnsureCreated vs Migrations

| `EnsureCreated` | Migrations |
|-----------------|------------|
| Cree la DB directement | Genere des scripts incrementaux |
| Pas d'historique | Historique complet |
| Ideal pour prototypage | Ideal pour production |
| Ne peut pas mettre a jour | Met a jour incrementalement |

```csharp
// Prototypage rapide (notre workshop)
using var scope = app.Services.CreateScope();
var db = scope.ServiceProvider.GetRequiredService<AppDbContext>();
db.Database.EnsureCreated();

// Production
// dotnet ef database update
```

---

## Seed Data : Donnees initiales

```csharp
protected override void OnModelCreating(ModelBuilder modelBuilder)
{
    // ... configurations ...

    // Donnees initiales
    modelBuilder.Entity<Categorie>().HasData(
        new Categorie { Id = 1, Nom = "Travail", Couleur = "#FF5733" },
        new Categorie { Id = 2, Nom = "Personnel", Couleur = "#33FF57" },
        new Categorie { Id = 3, Nom = "Urgent", Couleur = "#FF3333" }
    );

    modelBuilder.Entity<Tache>().HasData(
        new Tache
        {
            Id = 1,
            Titre = "Apprendre Blazor",
            CategorieId = 1,
            Priorite = Priorite.Haute,
            DateCreation = new DateTime(2024, 1, 1)
        }
    );
}
```

---

## Connection String SQLite

```csharp
// Program.cs
var builder = WebApplication.CreateBuilder(args);

// Option 1 : directement dans le code
builder.Services.AddDbContext<AppDbContext>(options =>
    options.UseSqlite("Data Source=taskflow.db"));

// Option 2 : depuis appsettings.json (recommande)
builder.Services.AddDbContext<AppDbContext>(options =>
    options.UseSqlite(
        builder.Configuration.GetConnectionString("DefaultConnection")));
```

```json
// appsettings.json
{
  "ConnectionStrings": {
    "DefaultConnection": "Data Source=taskflow.db"
  }
}
```

---

## CRUD : Create (Ajouter)

```csharp
public async Task AjouterAsync(Tache tache)
{
    _context.Taches.Add(tache);
    await _context.SaveChangesAsync();
    // tache.Id est automatiquement rempli apres SaveChanges
}

// Ajouter plusieurs entites
public async Task AjouterPlusieursAsync(List<Tache> taches)
{
    _context.Taches.AddRange(taches);
    await _context.SaveChangesAsync();
}
```

`SaveChangesAsync()` execute le `INSERT` SQL et retourne le nombre de lignes affectees.

---

## CRUD : Read (Lire)

```csharp
// Toutes les taches
public async Task<List<Tache>> ObtenirToutesAsync()
{
    return await _context.Taches.ToListAsync();
}

// Par Id
public async Task<Tache?> ObtenirParIdAsync(int id)
{
    return await _context.Taches.FindAsync(id);
}

// Avec filtre
public async Task<List<Tache>> ObtenirParPrioriteAsync(Priorite p)
{
    return await _context.Taches
        .Where(t => t.Priorite == p)
        .OrderByDescending(t => t.DateCreation)
        .ToListAsync();
}

// Recherche
public async Task<List<Tache>> RechercherAsync(string terme)
{
    return await _context.Taches
        .Where(t => t.Titre.Contains(terme))
        .ToListAsync();
}
```

---

## CRUD : Update (Modifier)

```csharp
public async Task MettreAJourAsync(Tache tache)
{
    // Option 1 : modifier l'entite suivie
    var existante = await _context.Taches.FindAsync(tache.Id);
    if (existante != null)
    {
        existante.Titre = tache.Titre;
        existante.Description = tache.Description;
        existante.Priorite = tache.Priorite;
        existante.EstTerminee = tache.EstTerminee;
        await _context.SaveChangesAsync();
    }
}

public async Task MettreAJourV2Async(Tache tache)
{
    // Option 2 : attacher et marquer comme modifie
    _context.Taches.Update(tache);
    await _context.SaveChangesAsync();
}
```

---

## CRUD : Delete (Supprimer)

```csharp
public async Task SupprimerAsync(int id)
{
    var tache = await _context.Taches.FindAsync(id);
    if (tache != null)
    {
        _context.Taches.Remove(tache);
        await _context.SaveChangesAsync();
    }
}

// EF Core 7+ : suppression sans charger l'entite
public async Task SupprimerEfficaceAsync(int id)
{
    await _context.Taches
        .Where(t => t.Id == id)
        .ExecuteDeleteAsync();
}
```

---

## Include : Eager Loading

Par defaut, les proprietes de navigation ne sont **pas chargees**.

```csharp
// Sans Include : Categorie sera null !
var tache = await _context.Taches.FindAsync(1);
Console.WriteLine(tache.Categorie.Nom); // NullReferenceException !

// Avec Include : Categorie est chargee
var tache = await _context.Taches
    .Include(t => t.Categorie)
    .FirstOrDefaultAsync(t => t.Id == 1);
Console.WriteLine(tache.Categorie.Nom); // "Travail"
```

---

## ThenInclude : Chargement en profondeur

```csharp
// Charger Taches -> Categorie -> (sous-proprietes si existantes)
var taches = await _context.Taches
    .Include(t => t.Categorie)
    .Include(t => t.Etiquettes)
    .ToListAsync();

// Chargement en profondeur
var categories = await _context.Categories
    .Include(c => c.Taches)
        .ThenInclude(t => t.Etiquettes)
    .ToListAsync();
```

**Attention** au chargement excessif : ne charger que ce qui est necessaire !

---

## Requetes avancees avec LINQ

```csharp
// Grouper par categorie
var parCategorie = await _context.Taches
    .GroupBy(t => t.Categorie.Nom)
    .Select(g => new
    {
        Categorie = g.Key,
        NombreTaches = g.Count(),
        Terminees = g.Count(t => t.EstTerminee)
    })
    .ToListAsync();

// Pagination
var page = await _context.Taches
    .OrderBy(t => t.DateCreation)
    .Skip((numeroDePage - 1) * taillePage)
    .Take(taillePage)
    .ToListAsync();
```

---

## Remplacer le service in-memory par EF Core

```csharp
// Services/TacheServiceEfCore.cs
public class TacheServiceEfCore : ITacheService
{
    private readonly AppDbContext _context;

    public TacheServiceEfCore(AppDbContext context)
    {
        _context = context;
    }

    public async Task<List<Tache>> ObtenirToutesAsync()
    {
        return await _context.Taches
            .Include(t => t.Categorie)
            .Include(t => t.Etiquettes)
            .OrderByDescending(t => t.DateCreation)
            .ToListAsync();
    }

    public async Task<Tache?> ObtenirParIdAsync(int id)
    {
        return await _context.Taches
            .Include(t => t.Categorie)
            .FirstOrDefaultAsync(t => t.Id == id);
    }
    // ... autres methodes CRUD
}
```

---

## Mise a jour de Program.cs

```csharp
// Program.cs
var builder = WebApplication.CreateBuilder(args);

// Ajouter le DbContext
builder.Services.AddDbContext<AppDbContext>(options =>
    options.UseSqlite("Data Source=taskflow.db"));

// AVANT : service en memoire
// builder.Services.AddScoped<ITacheService, TacheService>();

// APRES : service avec EF Core
builder.Services.AddScoped<ITacheService, TacheServiceEfCore>();

var app = builder.Build();

// S'assurer que la DB est creee
using (var scope = app.Services.CreateScope())
{
    var db = scope.ServiceProvider.GetRequiredService<AppDbContext>();
    db.Database.EnsureCreated();
}

app.Run();
```

---

## Bonnes pratiques EF Core

1. **Toujours utiliser `async/await`** pour les operations DB
2. **Ne pas reutiliser un DbContext** entre requetes (utiliser Scoped)
3. **Utiliser `AsNoTracking()`** pour les lectures sans modification
4. **Limiter les `Include`** au strict necessaire
5. **Utiliser les migrations** en production (pas `EnsureCreated`)

```csharp
// Lecture optimisee (pas de tracking)
var taches = await _context.Taches
    .AsNoTracking()
    .Where(t => !t.EstTerminee)
    .ToListAsync();
```

---

## Exercice pratique

1. Installer les packages NuGet pour EF Core SQLite
2. Creer `AppDbContext` avec les `DbSet` necessaires
3. Configurer les entites avec Fluent API
4. Ajouter le Seed Data
5. Configurer la connection string dans `Program.cs`
6. Creer `TacheServiceEfCore` implementant `ITacheService`
7. Remplacer l'enregistrement du service dans `Program.cs`
8. Tester les operations CRUD dans l'application

---

## Resume du Module 7

- Un **ORM** fait le lien entre objets C# et tables SQL
- **EF Core** est l'ORM officiel de .NET
- **DbContext** gere la connexion et le suivi des entites
- **Fluent API** configure le schema de maniere propre
- Les **relations** (1-N, N-N) se definissent avec `HasOne`/`HasMany`
- **Include/ThenInclude** pour le chargement des donnees liees
- **SQLite** est ideal pour le developpement et le prototypage
- Le remplacement du service in-memory est transparent grace a la DI
