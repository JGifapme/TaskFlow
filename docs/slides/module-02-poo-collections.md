# Module 2 : POO Avancee et Collections
## Workshop TaskFlow - Blazor .NET 8
### Maitrisez l'Oriente Objet et les collections .NET

---

# Objectifs du Module

- Approfondir les 4 piliers de la POO
- Maitriser les proprietes, constructeurs et enums
- Utiliser les collections generiques : `List<T>`, `Dictionary<K,V>`, `HashSet<T>`
- Ecrire des requetes LINQ puissantes
- Structurer un projet en architecture 3 couches
- Serialiser/deserialiser des donnees (JSON, CSV)

---

# Les 4 piliers de la POO

| Pilier | Description |
|--------|------------|
| **Encapsulation** | Cacher les details internes, exposer une interface claire |
| **Heritage** | Une classe enfant herite des membres de la classe parent |
| **Polymorphisme** | Un meme appel peut avoir des comportements differents |
| **Abstraction** | Definir un contrat sans implementation concrete |

> Ces principes sont au coeur du developpement Blazor avec les composants et services.

---

# Encapsulation

```csharp
class Tache
{
    // Champ prive - inaccessible de l'exterieur
    private string _titre = "";

    // Propriete publique - acces controle
    public string Titre
    {
        get => _titre;
        set
        {
            if (string.IsNullOrWhiteSpace(value))
                throw new ArgumentException("Le titre ne peut pas etre vide.");
            _titre = value.Trim();
        }
    }

    // Propriete en lecture seule
    public DateTime DateCreation { get; } = DateTime.Now;

    // Propriete avec setter prive
    public bool EstTerminee { get; private set; }

    public void Terminer() => EstTerminee = true;
}
```

---

# Proprietes auto vs manuelles

```csharp
class Tache
{
    // Propriete automatique (auto-property)
    public string Titre { get; set; } = "";
    public int Priorite { get; set; }

    // Propriete avec logique (manuelle)
    private string _description = "";
    public string Description
    {
        get => _description;
        set => _description = value?.Trim() ?? "";
    }

    // Propriete calculee (read-only)
    public bool EstEnRetard => DateEcheance.HasValue
        && !EstTerminee
        && DateEcheance.Value < DateTime.Now;

    public DateTime? DateEcheance { get; set; }
    public bool EstTerminee { get; set; }

    // Init-only (C# 9+) : modifiable uniquement a l'initialisation
    public int Id { get; init; }
}
```

---

# Constructeurs avances

```csharp
class Tache
{
    public int Id { get; init; }
    public string Titre { get; set; }
    public Priorite Priorite { get; set; }
    public DateTime DateCreation { get; }

    // Constructeur principal
    public Tache(string titre, Priorite priorite = Priorite.Moyenne)
    {
        Titre = titre ?? throw new ArgumentNullException(nameof(titre));
        Priorite = priorite;
        DateCreation = DateTime.Now;
    }

    // Constructeur secondaire (chainage)
    public Tache(int id, string titre, Priorite priorite)
        : this(titre, priorite)
    {
        Id = id;
    }
}

// Utilisation
var t1 = new Tache("Apprendre Blazor");
var t2 = new Tache(1, "Deployer l'app", Priorite.Haute);
```

---

# Enums (enumerations)

```csharp
// Declaration d'un enum
enum Priorite
{
    Basse = 1,
    Moyenne = 2,
    Haute = 3,
    Critique = 4
}

enum StatutTache
{
    ADecouvrir,
    EnCours,
    EnRevue,
    Terminee,
    Annulee
}

// Utilisation
var tache = new Tache("Corriger bug")
{
    Priorite = Priorite.Haute
};

// Conversion
string nom = Priorite.Haute.ToString();      // "Haute"
Priorite p = Enum.Parse<Priorite>("Moyenne"); // Priorite.Moyenne
int valeur = (int)Priorite.Critique;          // 4
```

---

# Heritage

```csharp
// Classe de base
class Element
{
    public int Id { get; init; }
    public string Titre { get; set; } = "";
    public DateTime DateCreation { get; } = DateTime.Now;

    public virtual string Afficher()
        => $"[{Id}] {Titre}";
}

// Classe derivee
class Tache : Element
{
    public Priorite Priorite { get; set; }
    public bool EstTerminee { get; set; }

    public override string Afficher()
        => $"[{Id}] {(EstTerminee ? "X" : " ")} {Titre} ({Priorite})";
}

// Classe derivee 2
class Note : Element
{
    public string Contenu { get; set; } = "";

    public override string Afficher()
        => $"[{Id}] NOTE: {Titre} - {Contenu[..Math.Min(50, Contenu.Length)]}...";
}
```

---

# Polymorphisme

```csharp
// Le meme appel, des comportements differents
List<Element> elements = new()
{
    new Tache { Id = 1, Titre = "Coder le formulaire", Priorite = Priorite.Haute },
    new Note  { Id = 2, Titre = "Idee", Contenu = "Ajouter un mode sombre" },
    new Tache { Id = 3, Titre = "Ecrire les tests", Priorite = Priorite.Moyenne }
};

// Polymorphisme en action
foreach (var element in elements)
{
    // Appelle la version Afficher() de chaque type concret
    Console.WriteLine(element.Afficher());
}

// Resultat :
// [1] [ ] Coder le formulaire (Haute)
// [2] NOTE: Idee - Ajouter un mode sombre...
// [3] [ ] Ecrire les tests (Moyenne)
```

---

# Abstraction : classes abstraites

```csharp
// Classe abstraite : ne peut pas etre instanciee
abstract class Element
{
    public int Id { get; init; }
    public string Titre { get; set; } = "";

    // Methode abstraite : DOIT etre implementee par les enfants
    public abstract string GetIcone();

    // Methode concrète : partagee par tous les enfants
    public string Afficher()
        => $"{GetIcone()} [{Id}] {Titre}";
}

class Tache : Element
{
    public bool EstTerminee { get; set; }
    public override string GetIcone() => EstTerminee ? "V" : "O";
}

class Note : Element
{
    public override string GetIcone() => "#";
}
```

---

# Abstraction : interfaces

```csharp
// Interface : contrat pur (pas d'implementation)
interface IAffichable
{
    string Afficher();
}

interface IExportable
{
    string ExporterCsv();
    string ExporterJson();
}

// Une classe peut implementer plusieurs interfaces
class Tache : IAffichable, IExportable
{
    public string Titre { get; set; } = "";
    public Priorite Priorite { get; set; }

    public string Afficher()
        => $"[{Priorite}] {Titre}";

    public string ExporterCsv()
        => $"{Titre},{Priorite}";

    public string ExporterJson()
        => $$"""{"titre":"{{Titre}}","priorite":"{{Priorite}}"}""";
}
```

---

# List&lt;T&gt; - Liste generique

```csharp
// Creation
List<string> categories = new() { "Travail", "Personnel", "Urgent" };

// Ajout
categories.Add("Maison");
categories.AddRange(new[] { "Sport", "Etudes" });

// Acces
string premier = categories[0];          // "Travail"
string dernier = categories[^1];         // "Etudes"

// Suppression
categories.Remove("Urgent");             // Par valeur
categories.RemoveAt(0);                  // Par index

// Recherche
bool existe = categories.Contains("Maison");  // true
int index = categories.IndexOf("Sport");       // index ou -1

// Proprietes
int total = categories.Count;

// Tri
categories.Sort();

// Parcours
foreach (var cat in categories)
    Console.WriteLine($"- {cat}");
```

---

# List&lt;T&gt; avec des objets

```csharp
List<Tache> taches = new();

// Ajout d'objets
taches.Add(new Tache("Installer .NET 8", Priorite.Haute));
taches.Add(new Tache("Lire la documentation", Priorite.Basse));
taches.Add(new Tache("Creer le projet Blazor", Priorite.Haute));

// Recherche avec Find / FindAll
Tache? premiere = taches.Find(t => t.Priorite == Priorite.Haute);
List<Tache> urgentes = taches.FindAll(t => t.Priorite == Priorite.Haute);

// Supprimer avec condition
taches.RemoveAll(t => t.EstTerminee);

// Verifier si un element existe
bool aDesTachesHautes = taches.Exists(t => t.Priorite == Priorite.Haute);

// Trier
taches.Sort((a, b) => b.Priorite.CompareTo(a.Priorite));
```

---

# Dictionary&lt;TKey, TValue&gt;

```csharp
// Dictionnaire : paires cle-valeur
Dictionary<string, int> compteurs = new()
{
    ["Basse"] = 0,
    ["Moyenne"] = 0,
    ["Haute"] = 0
};

// Ajout / modification
compteurs["Critique"] = 0;
compteurs["Haute"] = 5;

// Acces securise
if (compteurs.TryGetValue("Haute", out int count))
    Console.WriteLine($"Taches haute priorite : {count}");

// Parcours
foreach (var (cle, valeur) in compteurs)
    Console.WriteLine($"{cle} : {valeur}");

// Suppression
compteurs.Remove("Basse");

// Verification
bool existe = compteurs.ContainsKey("Moyenne");   // true
int total = compteurs.Count;                        // nombre d'entrees
```

---

# Dictionary - Exemple pratique

```csharp
// Regrouper les taches par categorie
Dictionary<string, List<Tache>> parCategorie = new();

void AjouterTache(string categorie, Tache tache)
{
    if (!parCategorie.ContainsKey(categorie))
        parCategorie[categorie] = new List<Tache>();

    parCategorie[categorie].Add(tache);
}

AjouterTache("Developpement", new Tache("Creer le formulaire"));
AjouterTache("Developpement", new Tache("Ajouter la validation"));
AjouterTache("Design", new Tache("Maquette page d'accueil"));

foreach (var (categorie, liste) in parCategorie)
{
    Console.WriteLine($"\n=== {categorie} ({liste.Count} taches) ===");
    foreach (var tache in liste)
        Console.WriteLine($"  - {tache.Titre}");
}
```

---

# HashSet&lt;T&gt;

```csharp
// HashSet : collection sans doublons
HashSet<string> tags = new() { "blazor", "csharp", "dotnet" };

// Ajout (retourne false si deja present)
bool ajoute1 = tags.Add("web");       // true
bool ajoute2 = tags.Add("blazor");    // false (doublon)

Console.WriteLine($"Nombre de tags : {tags.Count}");  // 4

// Operations ensemblistes
HashSet<string> tagsTache1 = new() { "blazor", "web", "frontend" };
HashSet<string> tagsTache2 = new() { "blazor", "api", "backend" };

// Intersection : elements communs
var communs = new HashSet<string>(tagsTache1);
communs.IntersectWith(tagsTache2);
// communs = { "blazor" }

// Union : tous les elements
var tous = new HashSet<string>(tagsTache1);
tous.UnionWith(tagsTache2);
// tous = { "blazor", "web", "frontend", "api", "backend" }
```

---

# Introduction a LINQ

**LINQ** = Language Integrated Query

Permet d'interroger des collections avec une syntaxe expressive.

```csharp
using System.Linq;

List<Tache> taches = ObtenirTaches();

// Syntaxe methode (la plus courante)
var urgentes = taches
    .Where(t => t.Priorite == Priorite.Haute)
    .OrderBy(t => t.Titre)
    .ToList();

// Syntaxe requete (style SQL)
var urgentes2 = (
    from t in taches
    where t.Priorite == Priorite.Haute
    orderby t.Titre
    select t
).ToList();
```

> On utilise generalement la **syntaxe methode** en Blazor.

---

# LINQ : Where et Select

```csharp
List<Tache> taches = new()
{
    new("Installer SDK", Priorite.Haute) { EstTerminee = true },
    new("Creer le projet", Priorite.Haute),
    new("Ecrire les tests", Priorite.Moyenne),
    new("Documenter", Priorite.Basse),
    new("Deployer", Priorite.Critique)
};

// Where : filtrer
var enCours = taches.Where(t => !t.EstTerminee);
var hautes = taches.Where(t => t.Priorite >= Priorite.Haute);

// Select : projeter (transformer)
var titres = taches.Select(t => t.Titre);
// ["Installer SDK", "Creer le projet", ...]

// Select avec objet anonyme
var resume = taches.Select(t => new
{
    t.Titre,
    Statut = t.EstTerminee ? "Terminee" : "En cours",
    Priorite = t.Priorite.ToString()
});
```

---

# LINQ : OrderBy et GroupBy

```csharp
// OrderBy : trier
var triParPriorite = taches
    .OrderByDescending(t => t.Priorite)
    .ThenBy(t => t.Titre)
    .ToList();

// GroupBy : regrouper
var parPriorite = taches.GroupBy(t => t.Priorite);

foreach (var groupe in parPriorite)
{
    Console.WriteLine($"\n--- Priorite : {groupe.Key} ---");
    foreach (var tache in groupe)
        Console.WriteLine($"  - {tache.Titre}");
}

// GroupBy avec projection
var stats = taches
    .GroupBy(t => t.Priorite)
    .Select(g => new
    {
        Priorite = g.Key,
        Nombre = g.Count(),
        Terminees = g.Count(t => t.EstTerminee)
    });
```

---

# LINQ : Any, Count, First, Sum

```csharp
List<Tache> taches = ObtenirTaches();

// Any : au moins un element correspond ?
bool aDesUrgentes = taches.Any(t => t.Priorite == Priorite.Critique);

// Count : nombre d'elements
int nbTerminees = taches.Count(t => t.EstTerminee);
int total = taches.Count;

// First / FirstOrDefault
Tache premiere = taches.First(t => t.Priorite == Priorite.Haute);
Tache? premiereOuNull = taches.FirstOrDefault(t => t.Priorite == Priorite.Critique);

// Single : exactement un element (exception sinon)
// Tache unique = taches.Single(t => t.Id == 42);

// Sum / Average / Min / Max
var scores = new List<int> { 15, 18, 12, 20, 9 };
double moyenne = scores.Average();   // 14.8
int somme = scores.Sum();            // 74
int max = scores.Max();              // 20

// Chainer les operations
int nbEnCoursHaute = taches
    .Where(t => !t.EstTerminee)
    .Count(t => t.Priorite >= Priorite.Haute);
```

---

# LINQ : Exemple complet TaskFlow

```csharp
// Tableau de bord des taches
void AfficherTableauDeBord(List<Tache> taches)
{
    Console.WriteLine("=== TABLEAU DE BORD TASKFLOW ===\n");

    Console.WriteLine($"Total des taches : {taches.Count}");
    Console.WriteLine($"Terminees : {taches.Count(t => t.EstTerminee)}");
    Console.WriteLine($"En cours : {taches.Count(t => !t.EstTerminee)}");

    Console.WriteLine("\n--- Repartition par priorite ---");
    foreach (var grp in taches.GroupBy(t => t.Priorite)
                               .OrderByDescending(g => g.Key))
    {
        int pct = grp.Count() * 100 / taches.Count;
        Console.WriteLine($"  {grp.Key,-10} : {grp.Count()} ({pct}%)");
    }

    Console.WriteLine("\n--- Top 3 taches urgentes non terminees ---");
    var top3 = taches
        .Where(t => !t.EstTerminee)
        .OrderByDescending(t => t.Priorite)
        .Take(3);

    foreach (var t in top3)
        Console.WriteLine($"  [{t.Priorite}] {t.Titre}");
}
```

---

# Architecture 3 couches

```
TaskFlow/
  |-- TaskFlow.Domain/         # Couche Domaine (modeles)
  |   |-- Tache.cs
  |   |-- Priorite.cs
  |   |-- StatutTache.cs
  |
  |-- TaskFlow.Services/       # Couche Services (logique metier)
  |   |-- ITacheService.cs     # Interface
  |   |-- TacheService.cs      # Implementation
  |
  |-- TaskFlow.Console/        # Couche Presentation (UI)
  |   |-- Program.cs
  |   |-- MenuPrincipal.cs
```

### Pourquoi 3 couches ?
- **Separation des responsabilites** : chaque couche a un role precis
- **Reutilisabilite** : le domaine et les services sont independants de l'UI
- **Testabilite** : on peut tester les services sans l'UI
- **Migration facile** : passer de Console a Blazor sans toucher la logique

---

# Couche Domain

```csharp
// TaskFlow.Domain/Priorite.cs
namespace TaskFlow.Domain;

public enum Priorite { Basse = 1, Moyenne = 2, Haute = 3, Critique = 4 }

// TaskFlow.Domain/Tache.cs
namespace TaskFlow.Domain;

public class Tache
{
    public int Id { get; set; }
    public string Titre { get; set; } = "";
    public string Description { get; set; } = "";
    public Priorite Priorite { get; set; } = Priorite.Moyenne;
    public bool EstTerminee { get; set; }
    public DateTime DateCreation { get; set; } = DateTime.Now;
    public DateTime? DateEcheance { get; set; }

    public bool EstEnRetard =>
        DateEcheance.HasValue && !EstTerminee && DateEcheance.Value < DateTime.Now;

    public override string ToString()
        => $"[{(EstTerminee ? "X" : " ")}] ({Priorite}) {Titre}";
}
```

---

# Couche Services : interface

```csharp
// TaskFlow.Services/ITacheService.cs
namespace TaskFlow.Services;

using TaskFlow.Domain;

public interface ITacheService
{
    // CRUD
    void Ajouter(Tache tache);
    List<Tache> ObtenirTout();
    Tache? ObtenirParId(int id);
    void Modifier(Tache tache);
    void Supprimer(int id);

    // Requetes
    List<Tache> ObtenirParPriorite(Priorite priorite);
    List<Tache> Rechercher(string terme);
    int CompterParStatut(bool terminee);

    // Persistence
    void Sauvegarder();
    void Charger();
}
```

---

# Couche Services : implementation

```csharp
// TaskFlow.Services/TacheService.cs
namespace TaskFlow.Services;
using TaskFlow.Domain;

public class TacheService : ITacheService
{
    private List<Tache> _taches = new();
    private int _prochainId = 1;

    public void Ajouter(Tache tache)
    {
        tache.Id = _prochainId++;
        tache.DateCreation = DateTime.Now;
        _taches.Add(tache);
    }

    public List<Tache> ObtenirTout()
        => _taches.OrderByDescending(t => t.Priorite)
                  .ThenBy(t => t.Titre)
                  .ToList();

    public Tache? ObtenirParId(int id)
        => _taches.FirstOrDefault(t => t.Id == id);

    public void Supprimer(int id)
        => _taches.RemoveAll(t => t.Id == id);

    public List<Tache> Rechercher(string terme)
        => _taches.Where(t => t.Titre.Contains(terme,
            StringComparison.OrdinalIgnoreCase)).ToList();

    // ... autres methodes
}
```

---

# Serialisation JSON

```csharp
using System.Text.Json;

// Options de serialisation
var options = new JsonSerializerOptions
{
    WriteIndented = true,
    PropertyNamingPolicy = JsonNamingPolicy.CamelCase
};

// Serialiser (objet -> JSON)
List<Tache> taches = ObtenirTaches();
string json = JsonSerializer.Serialize(taches, options);
File.WriteAllText("taches.json", json);

// Deserialiser (JSON -> objet)
string jsonLu = File.ReadAllText("taches.json");
List<Tache> tachesChargees =
    JsonSerializer.Deserialize<List<Tache>>(jsonLu, options) ?? new();
```

### Fichier genere (taches.json)
```json
[
  {
    "id": 1,
    "titre": "Apprendre Blazor",
    "priorite": 3,
    "estTerminee": false
  }
]
```

---

# Serialisation CSV

```csharp
class CsvService
{
    public void Exporter(List<Tache> taches, string fichier)
    {
        var lignes = new List<string>
        {
            "Id;Titre;Priorite;EstTerminee;DateCreation"  // En-tete
        };

        foreach (var t in taches)
        {
            lignes.Add($"{t.Id};{t.Titre};{t.Priorite};" +
                       $"{t.EstTerminee};{t.DateCreation:yyyy-MM-dd}");
        }

        File.WriteAllLines(fichier, lignes);
    }

    public List<Tache> Importer(string fichier)
    {
        return File.ReadAllLines(fichier)
            .Skip(1)  // Ignorer l'en-tete
            .Select(ligne =>
            {
                var cols = ligne.Split(';');
                return new Tache
                {
                    Id = int.Parse(cols[0]),
                    Titre = cols[1],
                    Priorite = Enum.Parse<Priorite>(cols[2]),
                    EstTerminee = bool.Parse(cols[3])
                };
            }).ToList();
    }
}
```

---

# Pattern CRUD complet

```csharp
// Programme principal avec menu CRUD
var service = new TacheService();

while (true)
{
    Console.WriteLine("\n=== TASKFLOW ===");
    Console.WriteLine("1. Creer une tache");
    Console.WriteLine("2. Lister les taches");
    Console.WriteLine("3. Modifier une tache");
    Console.WriteLine("4. Supprimer une tache");
    Console.WriteLine("5. Rechercher");
    Console.WriteLine("0. Quitter");

    switch (Console.ReadLine())
    {
        case "1": // CREATE
            Console.Write("Titre : ");
            var titre = Console.ReadLine()!;
            service.Ajouter(new Tache(titre));
            Console.WriteLine("Tache creee !");
            break;
        case "2": // READ
            foreach (var t in service.ObtenirTout())
                Console.WriteLine($"  {t}");
            break;
        // ... UPDATE, DELETE, SEARCH
        case "0": return;
    }
}
```

---

# Exercice : TaskFlow Console complet

### Consigne
Creez un projet console avec l'architecture 3 couches :

1. **Domain** : classe `Tache` avec Id, Titre, Description, Priorite, EstTerminee, DateCreation
2. **Services** : `TacheService` avec CRUD + sauvegarde JSON
3. **Console** : menu interactif avec les options :
   - Ajouter / Lister / Modifier / Supprimer
   - Filtrer par priorite
   - Rechercher par titre
   - Sauvegarder / Charger depuis un fichier JSON

### Commandes pour creer le projet
```bash
dotnet new sln -n TaskFlow
dotnet new classlib -n TaskFlow.Domain
dotnet new classlib -n TaskFlow.Services
dotnet new console -n TaskFlow.Console
dotnet sln add TaskFlow.Domain TaskFlow.Services TaskFlow.Console
dotnet add TaskFlow.Services reference TaskFlow.Domain
dotnet add TaskFlow.Console reference TaskFlow.Services TaskFlow.Domain
```

---

# Recapitulatif du Module 2

### Ce que vous avez appris :
- **Encapsulation** : proprietes auto/manuelles, acces controles
- **Heritage** : classes de base, `virtual`/`override`
- **Polymorphisme** : un appel, plusieurs comportements
- **Abstraction** : classes abstraites et interfaces
- **Enums** : types enumeres pour les valeurs fixes
- **Collections** : `List<T>`, `Dictionary<K,V>`, `HashSet<T>`
- **LINQ** : Where, Select, OrderBy, GroupBy, Any, Count
- **Architecture 3 couches** : Domain / Services / Console
- **Serialisation** : JSON et CSV

### Prochain module :
**Module 3** - Introduction a Blazor : composants, syntaxe Razor, data binding

---

# Questions ?

### Points cles a retenir
- **LINQ** est votre meilleur allie pour manipuler les donnees
- L'**architecture 3 couches** facilite la migration Console -> Blazor
- La **serialisation JSON** sera reutilisee avec les API Blazor
- Les **interfaces** sont essentielles pour l'injection de dependances en Blazor

### Preparation Module 3
```bash
# Verifiez que vous pouvez creer un projet Blazor
dotnet new blazor -n TestBlazor
cd TestBlazor
dotnet run
```
