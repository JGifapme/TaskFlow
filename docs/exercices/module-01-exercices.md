# Module 1 : C# et .NET 8 - Exercices

## Preparation

```bash
git checkout starter/module-01
git checkout -b travail/module-01
```

## Exercice 1 : Hello World

**Objectif** : Creer et executer un premier projet console .NET 8.

### Etape 1 : Creer le projet

```bash
dotnet new console -n HelloWorld -o src/HelloWorld
```

### Etape 2 : Modifier Program.cs

```csharp
Console.WriteLine("Bienvenue dans TaskFlow Pro !");
Console.Write("Entrez votre nom : ");
string nom = Console.ReadLine()!;
Console.WriteLine($"Bonjour {nom}, pret a gerer vos taches ?");
```

### Etape 3 : Executer

```bash
dotnet run --project src/HelloWorld
```

**Resultat** : Le programme affiche un message personnalise avec le nom saisi.

## Exercice 2 : Carte de visite

**Objectif** : Utiliser variables, types et interpolation de chaines.

### Etape 1 : Creer le projet

```bash
dotnet new console -n CarteVisite -o src/CarteVisite
```

### Etape 2 : Modifier Program.cs

```csharp
Console.Write("Nom : ");
string nom = Console.ReadLine()!;
Console.Write("Poste : ");
string poste = Console.ReadLine()!;
Console.Write("Annees d'experience : ");
int experience = int.Parse(Console.ReadLine()!);

Console.WriteLine("\n=== CARTE DE VISITE ===");
Console.WriteLine($"Nom    : {nom}");
Console.WriteLine($"Poste  : {poste}");
Console.WriteLine($"Exp.   : {experience} ans");
Console.WriteLine($"Niveau : {(experience >= 5 ? "Senior" : "Junior")}");
```

**Resultat** : Affiche une carte formatee avec le niveau calcule.

## Exercice 3 : Calculatrice avec classes

**Objectif** : Creer une classe avec des methodes et un menu interactif.

### Etape 1 : Creer le projet

```bash
dotnet new console -n Calculatrice -o src/Calculatrice
```

### Etape 2 : Creer Calculatrice.cs

```csharp
namespace Calculatrice;

public class Calculatrice
{
    public double Additionner(double a, double b) => a + b;
    public double Soustraire(double a, double b) => a - b;
    public double Multiplier(double a, double b) => a * b;
    public double Diviser(double a, double b) =>
        b != 0 ? a / b : throw new DivideByZeroException();
}
```

### Etape 3 : Menu dans Program.cs

```csharp
using Calculatrice;

var calc = new Calculatrice.Calculatrice();
bool continuer = true;

while (continuer)
{
    Console.WriteLine("\n1-Additionner 2-Soustraire 3-Multiplier 4-Diviser 5-Quitter");
    Console.Write("Choix : ");
    string choix = Console.ReadLine()!;

    if (choix == "5") { continuer = false; continue; }

    Console.Write("Nombre 1 : ");
    double a = double.Parse(Console.ReadLine()!);
    Console.Write("Nombre 2 : ");
    double b = double.Parse(Console.ReadLine()!);

    double resultat = choix switch
    {
        "1" => calc.Additionner(a, b),
        "2" => calc.Soustraire(a, b),
        "3" => calc.Multiplier(a, b),
        "4" => calc.Diviser(a, b),
        _ => throw new InvalidOperationException("Choix invalide")
    };
    Console.WriteLine($"Resultat : {resultat}");
}
```

**Resultat** : Menu interactif fonctionnel avec les 4 operations.

## Verification finale

```bash
git add .
git diff module/01-csharp-dotnet
```
