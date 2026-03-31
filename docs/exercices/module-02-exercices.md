# Module 2 : POO et Collections - Exercices

## Preparation

```bash
git checkout starter/module-02
git checkout -b travail/module-02
```

## Exercice 1 : Modele de domaine

**Objectif** : Creer la classe Tache avec enums et proprietes.

### Etape 1 : Creer l'architecture

```bash
mkdir -p src/TaskFlow.Console/{Domain,Services}
dotnet new console -n TaskFlow.Console -o src/TaskFlow.Console
```

### Etape 2 : Creer Domain/Priorite.cs

```csharp
namespace TaskFlow.Console.Domain;

public enum Priorite { Basse, Moyenne, Haute, Critique }
```

### Etape 3 : Creer Domain/StatutTache.cs

```csharp
namespace TaskFlow.Console.Domain;

public enum StatutTache { AFaire, EnCours, Terminee, Annulee }
```

### Etape 4 : Creer Domain/Tache.cs

```csharp
namespace TaskFlow.Console.Domain;

public class Tache
{
    public int Id { get; set; }
    public string Titre { get; set; } = string.Empty;
    public string? Description { get; set; }
    public Priorite Priorite { get; set; } = Priorite.Moyenne;
    public StatutTache Statut { get; set; } = StatutTache.AFaire;
    public DateTime DateCreation { get; set; } = DateTime.Now;
    public DateTime? DateEcheance { get; set; }

    public override string ToString() =>
        $"[{Id}] {Titre} | {Priorite} | {Statut} | Echeance: {DateEcheance?.ToShortDateString() ?? "Aucune"}";
}
```

**Resultat** : Modele de domaine complet avec enums.

## Exercice 2 : Service CRUD avec LINQ

**Objectif** : Implementer GestionnaireTaches avec List et LINQ.

### Etape 1 : Creer Services/GestionnaireTaches.cs

```csharp
using TaskFlow.Console.Domain;

namespace TaskFlow.Console.Services;

public class GestionnaireTaches
{
    private readonly List<Tache> _taches = new();
    private int _prochainId = 1;

    public void Ajouter(Tache tache) { tache.Id = _prochainId++; _taches.Add(tache); }
    public List<Tache> ObtenirTout() => _taches.ToList();
    public Tache? ObtenirParId(int id) => _taches.FirstOrDefault(t => t.Id == id);
    public bool Supprimer(int id) => _taches.RemoveAll(t => t.Id == id) > 0;
    public List<Tache> FiltrerParPriorite(Priorite p) => _taches.Where(t => t.Priorite == p).ToList();
    public List<Tache> Rechercher(string terme) =>
        _taches.Where(t => t.Titre.Contains(terme, StringComparison.OrdinalIgnoreCase)).ToList();
    public Dictionary<StatutTache, int> Statistiques() =>
        _taches.GroupBy(t => t.Statut).ToDictionary(g => g.Key, g => g.Count());
}
```

**Resultat** : Service fonctionnel avec CRUD et requetes LINQ.

## Exercice 3 : Menu console et export JSON

**Objectif** : Menu interactif et serialisation JSON.

### Etape 1 : Menu dans Program.cs

```csharp
using System.Text.Json;
using TaskFlow.Console.Domain;
using TaskFlow.Console.Services;

var gestionnaire = new GestionnaireTaches();

while (true)
{
    Console.WriteLine("\n1-Ajouter 2-Lister 3-Supprimer 4-Stats 5-Exporter 6-Quitter");
    Console.Write("Choix : ");
    switch (Console.ReadLine())
    {
        case "1":
            Console.Write("Titre : "); var titre = Console.ReadLine()!;
            Console.Write("Priorite (0-Basse 1-Moyenne 2-Haute 3-Critique) : ");
            var priorite = (Priorite)int.Parse(Console.ReadLine()!);
            gestionnaire.Ajouter(new Tache { Titre = titre, Priorite = priorite });
            Console.WriteLine("Tache ajoutee.");
            break;
        case "2":
            gestionnaire.ObtenirTout().ForEach(t => Console.WriteLine(t));
            break;
        case "3":
            Console.Write("Id : "); gestionnaire.Supprimer(int.Parse(Console.ReadLine()!));
            break;
        case "4":
            foreach (var s in gestionnaire.Statistiques()) Console.WriteLine($"{s.Key}: {s.Value}");
            break;
        case "5":
            var json = JsonSerializer.Serialize(gestionnaire.ObtenirTout(), new JsonSerializerOptions { WriteIndented = true });
            File.WriteAllText("taches.json", json);
            Console.WriteLine("Exporte dans taches.json");
            break;
        case "6": return;
    }
}
```

**Resultat** : Application console complete avec export JSON.

## Verification finale

```bash
git add .
git diff module/02-poo-collections
```
