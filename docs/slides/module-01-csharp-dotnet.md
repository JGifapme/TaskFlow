# Module 1 : Introduction a C# et .NET 8
## Workshop TaskFlow - Blazor .NET 8
### Formateur : [Votre nom]

---

# Objectifs du Module

- Comprendre l'ecosysteme .NET 8 et le langage C#
- Installer et configurer l'environnement de developpement
- Maitriser les bases du langage : types, variables, operateurs
- Ecrire des programmes console fonctionnels
- Preparer les fondations pour le projet TaskFlow

---

# Qu'est-ce que .NET ?

- **Plateforme de developpement open source** creee par Microsoft
- Permet de creer des applications : Web, Desktop, Mobile, Cloud, IoT
- **.NET 8** : version LTS (Long Term Support) - support jusqu'en 2026
- Multiplateforme : Windows, macOS, Linux

### Composants cles
| Composant | Role |
|-----------|------|
| **CLR** | Execution du code (Common Language Runtime) |
| **BCL** | Bibliotheque de classes de base |
| **SDK** | Outils de compilation et creation de projets |

---

# Qu'est-ce que C# ?

- Langage **oriente objet**, **type-safe**, **moderne**
- Cree par **Anders Hejlsberg** (Microsoft) en 2000
- Version actuelle : **C# 12** (avec .NET 8)
- Syntaxe inspiree de C/C++ et Java

### Pourquoi C# ?
- Fortement type = moins de bugs
- Excellente integration avec l'ecosysteme Microsoft
- Communaute active et documentation riche
- Ideal pour Blazor, ASP.NET, MAUI, Unity

---

# Installation du SDK .NET 8

### Etape 1 : Telecharger le SDK
Rendez-vous sur **https://dotnet.microsoft.com/download/dotnet/8.0**

### Etape 2 : Verifier l'installation
```bash
dotnet --version
# 8.0.xxx

dotnet --list-sdks
# 8.0.xxx [C:\Program Files\dotnet\sdk]
```

### Etape 3 : Installer un IDE
- **Visual Studio 2022** (Community - gratuit)
- **Visual Studio Code** + extension C# Dev Kit
- **JetBrains Rider**

---

# Creer un premier projet

```bash
# Creer un nouveau projet console
dotnet new console -n HelloWorld

# Se deplacer dans le dossier
cd HelloWorld

# Executer le projet
dotnet run
```

### Structure du projet
```
HelloWorld/
  |-- HelloWorld.csproj    # Fichier de configuration du projet
  |-- Program.cs           # Point d'entree du programme
  |-- obj/                 # Fichiers intermediaires
  |-- bin/                 # Fichiers compiles
```

---

# Structure d'un programme C#

```csharp
// Program.cs (.NET 8 - Top-level statements)
Console.WriteLine("Bonjour, TaskFlow !");
```

### Equivalent classique (avant .NET 6)
```csharp
using System;

namespace HelloWorld
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("Bonjour, TaskFlow !");
        }
    }
}
```

> .NET 8 utilise les **top-level statements** : plus simple, moins de code !

---

# Console.WriteLine et Console.ReadLine

```csharp
// Afficher du texte dans la console
Console.WriteLine("Bienvenue dans TaskFlow !");
Console.Write("Ceci reste sur la meme ligne ");
Console.WriteLine("et ceci passe a la ligne.");

// Lire une saisie utilisateur
Console.Write("Entrez votre nom : ");
string nom = Console.ReadLine()!;

Console.WriteLine("Bonjour, " + nom + " !");
```

### Difference Write vs WriteLine
| Methode | Comportement |
|---------|-------------|
| `Write` | Ecrit sans retour a la ligne |
| `WriteLine` | Ecrit avec retour a la ligne |

---

# Types de base en C#

| Type | Description | Exemple |
|------|------------|---------|
| `int` | Entier 32 bits | `42` |
| `long` | Entier 64 bits | `9999999999L` |
| `double` | Decimal 64 bits | `3.14` |
| `decimal` | Decimal haute precision | `19.99m` |
| `bool` | Booleen | `true` / `false` |
| `char` | Caractere unique | `'A'` |
| `string` | Chaine de caracteres | `"Bonjour"` |
| `DateTime` | Date et heure | `DateTime.Now` |

---

# Variables et declarations

```csharp
// Declaration explicite
int age = 25;
string prenom = "Marie";
bool estActif = true;
double prix = 29.99;
DateTime dateCreation = DateTime.Now;

// Declaration avec var (type infere)
var nom = "Dupont";        // string
var quantite = 10;         // int
var total = 199.50;        // double

// Constantes (valeur immuable)
const string APP_NAME = "TaskFlow";
const int VERSION = 1;
```

> **Bonne pratique** : utilisez `var` quand le type est evident a droite.

---

# String interpolation

```csharp
string prenom = "Marie";
int age = 28;
DateTime today = DateTime.Now;

// Concatenation classique (a eviter)
string msg1 = "Bonjour " + prenom + ", vous avez " + age + " ans.";

// String interpolation (recommande)
string msg2 = $"Bonjour {prenom}, vous avez {age} ans.";

// Avec formatage
string msg3 = $"Date : {today:dd/MM/yyyy}";
string msg4 = $"Prix : {29.99m:C2}";  // "Prix : 29,99 EUR"

// Multi-lignes avec verbatim
string msg5 = $"""
    Nom : {prenom}
    Age : {age}
    Date : {today:dd MMMM yyyy}
    """;
```

---

# Operateurs arithmetiques

```csharp
int a = 10, b = 3;

Console.WriteLine($"Addition :       {a} + {b} = {a + b}");   // 13
Console.WriteLine($"Soustraction :   {a} - {b} = {a - b}");   // 7
Console.WriteLine($"Multiplication : {a} * {b} = {a * b}");   // 30
Console.WriteLine($"Division :       {a} / {b} = {a / b}");   // 3 (entiere!)
Console.WriteLine($"Modulo :         {a} % {b} = {a % b}");   // 1

// Division decimale
double resultat = (double)a / b;  // 3.333...

// Operateurs d'affectation
int score = 0;
score += 10;   // score = 10
score -= 3;    // score = 7
score *= 2;    // score = 14
score++;       // score = 15
```

---

# Operateurs de comparaison et logiques

```csharp
int x = 10, y = 20;

// Comparaison
bool egal = (x == y);        // false
bool different = (x != y);   // true
bool plusGrand = (x > y);    // false
bool plusPetit = (x < y);    // true
bool supEgal = (x >= 10);   // true

// Operateurs logiques
bool a = true, b = false;

bool et = a && b;     // false (ET logique)
bool ou = a || b;     // true  (OU logique)
bool non = !a;        // false (NON logique)

// Exemple concret
int age = 25;
bool estAdulte = age >= 18 && age < 65;  // true
```

---

# Conditions : if / else if / else

```csharp
Console.Write("Entrez une note (0-20) : ");
int note = int.Parse(Console.ReadLine()!);

if (note >= 16)
{
    Console.WriteLine("Tres bien !");
}
else if (note >= 14)
{
    Console.WriteLine("Bien !");
}
else if (note >= 10)
{
    Console.WriteLine("Passable.");
}
else
{
    Console.WriteLine("Insuffisant.");
}

// Operateur ternaire
string resultat = note >= 10 ? "Admis" : "Refuse";
Console.WriteLine(resultat);
```

---

# Conditions : switch

```csharp
Console.Write("Priorite (1-3) : ");
int priorite = int.Parse(Console.ReadLine()!);

switch (priorite)
{
    case 1:
        Console.WriteLine("Basse");
        break;
    case 2:
        Console.WriteLine("Moyenne");
        break;
    case 3:
        Console.WriteLine("Haute");
        break;
    default:
        Console.WriteLine("Priorite inconnue");
        break;
}

// Switch expression (C# 8+) - plus concis
string label = priorite switch
{
    1 => "Basse",
    2 => "Moyenne",
    3 => "Haute",
    _ => "Inconnue"
};
```

---

# Boucle for

```csharp
// Boucle for classique
for (int i = 0; i < 5; i++)
{
    Console.WriteLine($"Iteration {i}");
}
// Affiche : 0, 1, 2, 3, 4

// Compte a rebours
for (int i = 10; i >= 0; i--)
{
    Console.WriteLine(i);
}

// Table de multiplication
int nombre = 7;
for (int i = 1; i <= 10; i++)
{
    Console.WriteLine($"{nombre} x {i} = {nombre * i}");
}
```

---

# Boucle foreach

```csharp
// Parcourir un tableau
string[] taches = { "Design", "Developpement", "Tests", "Deploiement" };

foreach (string tache in taches)
{
    Console.WriteLine($"- {tache}");
}

// Avec index (methode alternative)
for (int i = 0; i < taches.Length; i++)
{
    Console.WriteLine($"{i + 1}. {taches[i]}");
}
```

### Quand utiliser quoi ?
| Boucle | Utilisation |
|--------|------------|
| `for` | Quand on a besoin de l'index |
| `foreach` | Parcourir une collection |

---

# Boucle while et do-while

```csharp
// while : verifie la condition AVANT
string commande = "";
while (commande != "quitter")
{
    Console.Write("Commande > ");
    commande = Console.ReadLine()!.ToLower();
    Console.WriteLine($"Vous avez saisi : {commande}");
}

// do-while : execute AU MOINS une fois
int choix;
do
{
    Console.WriteLine("1. Ajouter une tache");
    Console.WriteLine("2. Lister les taches");
    Console.WriteLine("0. Quitter");
    Console.Write("Choix : ");
    choix = int.Parse(Console.ReadLine()!);
} while (choix != 0);
```

---

# Tableaux (arrays)

```csharp
// Declaration et initialisation
int[] notes = { 15, 12, 18, 9, 14 };
string[] jours = new string[7];

// Acces par index (commence a 0)
Console.WriteLine(notes[0]);     // 15
Console.WriteLine(notes[^1]);    // 14 (dernier element)

// Modification
jours[0] = "Lundi";
jours[1] = "Mardi";

// Proprietes utiles
Console.WriteLine($"Nombre d'elements : {notes.Length}");

// Attention : taille fixe !
// Pour une taille variable, utilisez List<T> (Module 2)
```

---

# Methodes (fonctions)

```csharp
// Methode sans retour (void)
void AfficherBienvenue(string nom)
{
    Console.WriteLine($"Bienvenue, {nom} !");
}

// Methode avec retour
int Additionner(int a, int b)
{
    return a + b;
}

// Methode avec parametre optionnel
string FormatTache(string titre, string priorite = "Moyenne")
{
    return $"[{priorite}] {titre}";
}

// Appels
AfficherBienvenue("Marie");
int somme = Additionner(5, 3);
string tache1 = FormatTache("Corriger bug");
string tache2 = FormatTache("Deployer", "Haute");
```

---

# Methodes : surcharge et expression-bodied

```csharp
// Surcharge : meme nom, parametres differents
double Calculer(double a, double b)
    => a + b;

double Calculer(double a, double b, string operation) => operation switch
{
    "+" => a + b,
    "-" => a - b,
    "*" => a * b,
    "/" => b != 0 ? a / b : throw new DivideByZeroException(),
    _ => throw new ArgumentException($"Operation inconnue : {operation}")
};

// Expression-bodied members (methodes courtes)
bool EstPositif(int nombre) => nombre > 0;
string Saluer(string nom) => $"Bonjour {nom}";

// Utilisation
Console.WriteLine(Calculer(10, 5));          // 15
Console.WriteLine(Calculer(10, 5, "*"));     // 50
Console.WriteLine(EstPositif(-3));           // false
```

---

# Classes : introduction

```csharp
// Definition d'une classe
class Tache
{
    // Proprietes
    public string Titre { get; set; } = "";
    public string Description { get; set; } = "";
    public bool EstTerminee { get; set; } = false;
    public DateTime DateCreation { get; set; } = DateTime.Now;

    // Methode
    public void Afficher()
    {
        string statut = EstTerminee ? "[X]" : "[ ]";
        Console.WriteLine($"{statut} {Titre} (cree le {DateCreation:dd/MM/yyyy})");
    }

    public void Terminer()
    {
        EstTerminee = true;
        Console.WriteLine($"Tache '{Titre}' terminee !");
    }
}
```

---

# Classes : utilisation

```csharp
// Creer une instance (un objet)
var tache1 = new Tache
{
    Titre = "Apprendre C#",
    Description = "Suivre le module 1 du workshop"
};

var tache2 = new Tache
{
    Titre = "Installer .NET 8",
    Description = "Telecharger et installer le SDK"
};

// Utiliser les methodes
tache1.Afficher();        // [ ] Apprendre C# (cree le 30/03/2026)
tache2.Afficher();        // [ ] Installer .NET 8 (cree le 30/03/2026)

tache2.Terminer();        // Tache 'Installer .NET 8' terminee !
tache2.Afficher();        // [X] Installer .NET 8 (cree le 30/03/2026)
```

---

# Constructeurs

```csharp
class Tache
{
    public string Titre { get; set; }
    public string Description { get; set; }
    public DateTime DateCreation { get; set; }

    // Constructeur par defaut
    public Tache()
    {
        Titre = "Sans titre";
        Description = "";
        DateCreation = DateTime.Now;
    }

    // Constructeur avec parametres
    public Tache(string titre, string description = "")
    {
        Titre = titre;
        Description = description;
        DateCreation = DateTime.Now;
    }
}

// Utilisation
var t1 = new Tache();
var t2 = new Tache("Deployer l'application");
var t3 = new Tache("Corriger le bug #42", "Bug critique en production");
```

---

# Namespaces

```csharp
// Organisation du code en espaces de noms
namespace TaskFlow.Domain;

class Tache
{
    public string Titre { get; set; } = "";
    public bool EstTerminee { get; set; }
}

// Dans un autre fichier
namespace TaskFlow.Services;

using TaskFlow.Domain;

class TacheService
{
    public void Afficher(Tache tache)
    {
        Console.WriteLine(tache.Titre);
    }
}
```

### Convention de nommage
```
MonProjet.Domain       -> Classes metier
MonProjet.Services     -> Logique metier
MonProjet.Console      -> Interface utilisateur
```

---

# Conversions de types

```csharp
// Parse : conversion string -> type
int age = int.Parse("25");
double prix = double.Parse("19.99");
bool actif = bool.Parse("true");

// TryParse : conversion securisee (pas d'exception)
Console.Write("Entrez un nombre : ");
string saisie = Console.ReadLine()!;

if (int.TryParse(saisie, out int nombre))
{
    Console.WriteLine($"Nombre valide : {nombre}");
}
else
{
    Console.WriteLine("Ce n'est pas un nombre valide !");
}

// Cast explicite
double d = 9.7;
int entier = (int)d;  // 9 (troncature)

// ToString
string texte = age.ToString();
string dateFormatee = DateTime.Now.ToString("dd/MM/yyyy HH:mm");
```

---

# Gestion des erreurs : try-catch

```csharp
try
{
    Console.Write("Entrez un nombre : ");
    int nombre = int.Parse(Console.ReadLine()!);

    int resultat = 100 / nombre;
    Console.WriteLine($"100 / {nombre} = {resultat}");
}
catch (FormatException)
{
    Console.WriteLine("Erreur : veuillez entrer un nombre valide.");
}
catch (DivideByZeroException)
{
    Console.WriteLine("Erreur : division par zero impossible.");
}
catch (Exception ex)
{
    Console.WriteLine($"Erreur inattendue : {ex.Message}");
}
finally
{
    Console.WriteLine("Fin du calcul.");
}
```

---

# Exercice 1 : HelloWorld ameliore

### Consigne
Creez un programme qui :
1. Demande le prenom de l'utilisateur
2. Demande son age
3. Affiche un message de bienvenue personnalise
4. Calcule et affiche son annee de naissance

### Resultat attendu
```
=== Bienvenue dans TaskFlow ===
Quel est votre prenom ? Marie
Quel est votre age ? 28

Bonjour Marie !
Vous etes nee en 1998.
Vous pourrez utiliser TaskFlow pendant encore 37 ans
avant la retraite !
```

---

# Exercice 1 : Solution

```csharp
Console.WriteLine("=== Bienvenue dans TaskFlow ===");

Console.Write("Quel est votre prenom ? ");
string prenom = Console.ReadLine()!;

Console.Write("Quel est votre age ? ");
int age = int.Parse(Console.ReadLine()!);

int anneeNaissance = DateTime.Now.Year - age;
int anneesAvantRetraite = 65 - age;

Console.WriteLine();
Console.WriteLine($"Bonjour {prenom} !");
Console.WriteLine($"Vous etes ne(e) en {anneeNaissance}.");

if (anneesAvantRetraite > 0)
    Console.WriteLine(
        $"Vous pourrez utiliser TaskFlow pendant encore " +
        $"{anneesAvantRetraite} ans avant la retraite !");
else
    Console.WriteLine("Vous pouvez utiliser TaskFlow a la retraite aussi !");
```

---

# Exercice 2 : Carte de visite

### Consigne
Creez un programme qui demande les informations suivantes et affiche une carte de visite formatee :
- Nom complet
- Poste
- Entreprise
- Email

### Resultat attendu
```
+------------------------------------+
|         CARTE DE VISITE            |
+------------------------------------+
|  Nom   : Marie Dupont             |
|  Poste : Developpeur .NET         |
|  Ent.  : TechCorp                 |
|  Email : marie@techcorp.fr        |
+------------------------------------+
```

---

# Exercice 2 : Solution

```csharp
Console.Write("Nom complet : ");
string nom = Console.ReadLine()!;

Console.Write("Poste : ");
string poste = Console.ReadLine()!;

Console.Write("Entreprise : ");
string entreprise = Console.ReadLine()!;

Console.Write("Email : ");
string email = Console.ReadLine()!;

string ligne = new string('-', 40);

Console.WriteLine($"""

    +{ligne}+
    |{"CARTE DE VISITE",28}{"",12}|
    +{ligne}+
    |  Nom   : {nom,-30}|
    |  Poste : {poste,-30}|
    |  Ent.  : {entreprise,-30}|
    |  Email : {email,-30}|
    +{ligne}+
    """);
```

---

# Exercice 3 : Calculatrice

### Consigne
Creez une calculatrice interactive qui :
1. Demande deux nombres
2. Demande l'operation (+, -, *, /)
3. Affiche le resultat
4. Gere la division par zero
5. Propose de recommencer

---

# Exercice 3 : Solution

```csharp
bool continuer = true;

while (continuer)
{
    Console.WriteLine("\n=== CALCULATRICE TASKFLOW ===");

    Console.Write("Premier nombre : ");
    if (!double.TryParse(Console.ReadLine(), out double a))
    {
        Console.WriteLine("Nombre invalide !"); continue;
    }

    Console.Write("Operation (+, -, *, /) : ");
    string op = Console.ReadLine()!;

    Console.Write("Deuxieme nombre : ");
    if (!double.TryParse(Console.ReadLine(), out double b))
    {
        Console.WriteLine("Nombre invalide !"); continue;
    }

    string resultat = op switch
    {
        "+" => $"{a} + {b} = {a + b}",
        "-" => $"{a} - {b} = {a - b}",
        "*" => $"{a} * {b} = {a * b}",
        "/" => b != 0 ? $"{a} / {b} = {a / b:F2}" : "Erreur : division par zero !",
        _   => $"Operation '{op}' non reconnue"
    };

    Console.WriteLine($"Resultat : {resultat}");
    Console.Write("Continuer ? (o/n) : ");
    continuer = Console.ReadLine()?.ToLower() == "o";
}
```

---

# Exercice Bonus : Mini gestionnaire de taches

### Consigne
Creez un programme console avec un menu :
1. Ajouter une tache (stocker dans un tableau ou une liste)
2. Lister les taches
3. Marquer une tache comme terminee
4. Quitter

> Cet exercice est un avant-gout du projet TaskFlow !

---

# Exercice Bonus : Solution (1/2)

```csharp
string[] taches = new string[100];
bool[] terminees = new bool[100];
int compteur = 0;

int choix;
do
{
    Console.WriteLine("\n=== TASKFLOW MINI ===");
    Console.WriteLine("1. Ajouter une tache");
    Console.WriteLine("2. Lister les taches");
    Console.WriteLine("3. Terminer une tache");
    Console.WriteLine("0. Quitter");
    Console.Write("Choix : ");
    choix = int.TryParse(Console.ReadLine(), out int c) ? c : -1;

    switch (choix)
    {
        case 1:
            Console.Write("Titre de la tache : ");
            taches[compteur] = Console.ReadLine()!;
            terminees[compteur] = false;
            compteur++;
            Console.WriteLine("Tache ajoutee !");
            break;
```

---

# Exercice Bonus : Solution (2/2)

```csharp
        case 2:
            Console.WriteLine("\n--- Liste des taches ---");
            if (compteur == 0)
            {
                Console.WriteLine("Aucune tache.");
            }
            for (int i = 0; i < compteur; i++)
            {
                string statut = terminees[i] ? "[X]" : "[ ]";
                Console.WriteLine($"  {i + 1}. {statut} {taches[i]}");
            }
            break;

        case 3:
            Console.Write("Numero de la tache a terminer : ");
            if (int.TryParse(Console.ReadLine(), out int num)
                && num >= 1 && num <= compteur)
            {
                terminees[num - 1] = true;
                Console.WriteLine($"Tache '{taches[num - 1]}' terminee !");
            }
            else Console.WriteLine("Numero invalide.");
            break;
    }
} while (choix != 0);

Console.WriteLine("A bientot sur TaskFlow !");
```

---

# Recapitulatif du Module 1

### Ce que vous avez appris :
- **Ecosysteme .NET 8** : SDK, CLI, structure de projet
- **Types de base** : int, string, bool, double, DateTime
- **Variables** et **string interpolation**
- **Operateurs** : arithmetiques, comparaison, logiques
- **Conditions** : if/else, switch, switch expression
- **Boucles** : for, foreach, while, do-while
- **Methodes** : parametres, retour, surcharge
- **Classes** : proprietes, methodes, constructeurs
- **Namespaces** : organisation du code

### Prochain module :
**Module 2** - POO Avancee et Collections : heritage, polymorphisme, List, Dictionary, LINQ

---

# Questions ?

### Ressources supplementaires
- Documentation officielle : **https://learn.microsoft.com/dotnet/csharp/**
- C# Interactive : **dotnet script** ou **LINQPad**
- Exercices en ligne : **https://exercism.org/tracks/csharp**

### Commandes utiles
```bash
dotnet new console -n MonProjet   # Creer un projet
dotnet run                        # Executer
dotnet build                      # Compiler
```
