# Guide de Contribution — TaskFlow Pro

## Conventions Git

### Branches

- `main` : branche protegee, production
- `develop` : branche d'integration
- `feature/module{N}-{description}` : fonctionnalites
- `hotfix/{description}` : corrections urgentes

### Messages de Commit

Format : `type(scope): description`

Types :
- `feat` : nouvelle fonctionnalite
- `fix` : correction de bug
- `docs` : documentation
- `style` : formatage (pas de changement de code)
- `refactor` : refactoring
- `test` : ajout ou modification de tests

Exemples :
```
feat(domain): ajout classe Tache avec proprietes
fix(console): correction validation email
docs(readme): mise a jour instructions installation
```

### Pull Requests

1. Creer une branche depuis `develop`
2. Coder et commiter regulierement
3. Pousser la branche
4. Creer une Pull Request vers `develop`
5. Assigner un reviewer (jamais soi-meme)
6. Attendre l'approbation avant de merger

### Code Review

Avant d'approuver, verifier :
- Le code compile sans erreur
- Les conventions de nommage sont respectees (PascalCase)
- Pas de code duplique
- Messages de commit clairs

## Conventions C#

- **Methodes et Proprietes** : PascalCase (`MaMethode`, `MonPropriete`)
- **Variables locales et parametres** : camelCase (`maVariable`, `monParametre`)
- **Constantes** : PascalCase (`MaxRetries`)
- **Champs prives** : _camelCase (`_monChamp`)
- **Interfaces** : I + PascalCase (`IMonInterface`)
- **Indentation** : 4 espaces
