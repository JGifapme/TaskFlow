"""
Generateur automatique de presentations Gamma.app
Workshop TaskFlow Pro - IFAPME X75/X77

Usage:
    python generate_slides.py                     # Genere TOUTES les presentations
    python generate_slides.py --list              # Liste les modules disponibles
    python generate_slides.py --id module-01      # Genere un module specifique
    python generate_slides.py --id module-01 module-02  # Plusieurs modules
    python generate_slides.py --themes            # Liste les themes Gamma
    python generate_slides.py --export pptx       # Genere + exporte en PPTX
    python generate_slides.py --dry-run           # Verifie sans envoyer
"""

import os
import sys
import json
import time
import argparse
import requests
from pathlib import Path
from dotenv import load_dotenv

# Charger les variables d'environnement
SCRIPT_DIR = Path(__file__).parent
load_dotenv(SCRIPT_DIR / ".env")

# Configuration API
BASE_URL = "https://public-api.gamma.app/v1.0"
API_KEY = os.getenv("GAMMA_API_KEY")

# Parametres par defaut
DEFAULT_CONFIG = {
    "textMode": os.getenv("GAMMA_TEXT_MODE", "preserve"),
    "format": os.getenv("GAMMA_FORMAT", "presentation"),
    "imageSource": os.getenv("GAMMA_IMAGE_SOURCE", "pictographic"),
    "language": os.getenv("GAMMA_LANGUAGE", "fr"),
    "tone": os.getenv("GAMMA_TONE", "professional"),
    "audience": os.getenv("GAMMA_AUDIENCE", "IFAPME students"),
}

# Dossier des slides (parent du script)
SLIDES_DIR = SCRIPT_DIR.parent

# ====================================================================
# CATALOGUE DES MODULES
# ====================================================================
MODULES = {
    "module-01": {
        "title": "Module 1 : Introduction a C# et .NET 8",
        "file": SLIDES_DIR / "module-01-csharp-dotnet.md",
    },
    "module-02": {
        "title": "Module 2 : POO Avancee et Collections",
        "file": SLIDES_DIR / "module-02-poo-collections.md",
    },
    "module-03": {
        "title": "Module 3 : Introduction a Blazor",
        "file": SLIDES_DIR / "module-03-intro-blazor.md",
    },
    "module-04": {
        "title": "Module 4 : Composants Blazor Avances",
        "file": SLIDES_DIR / "module-04-composants-avances.md",
    },
    "module-05": {
        "title": "Module 5 : Formulaires et Validation",
        "file": SLIDES_DIR / "module-05-formulaires-validation.md",
    },
    "module-06": {
        "title": "Module 6 : Injection de Dependances et Services",
        "file": SLIDES_DIR / "module-06-injection-dependances.md",
    },
    "module-07": {
        "title": "Module 7 : Entity Framework Core et SQLite",
        "file": SLIDES_DIR / "module-07-efcore-sqlite.md",
    },
    "module-08": {
        "title": "Module 8 : API REST avec ASP.NET Core",
        "file": SLIDES_DIR / "module-08-api-rest.md",
    },
    "module-09": {
        "title": "Module 9 : Authentification et Autorisation",
        "file": SLIDES_DIR / "module-09-authentification.md",
    },
    "module-10": {
        "title": "Module 10 : PWA et Deploiement",
        "file": SLIDES_DIR / "module-10-deploiement.md",
    },
}


def check_api_key():
    if not API_KEY or API_KEY == "votre_cle_api_ici":
        print("ERREUR: Cle API Gamma non configuree.")
        print("Modifiez le fichier .env avec votre cle API Gamma.")
        sys.exit(1)


def get_headers():
    return {"X-API-KEY": API_KEY, "Content-Type": "application/json"}


def list_modules():
    print(f"\n{'ID':<15} {'Titre':<55} {'Fichier'}")
    print("-" * 90)
    for mid, m in MODULES.items():
        exists = "OK" if m["file"].exists() else "MANQUANT"
        print(f"{mid:<15} {m['title']:<55} [{exists}]")
    print(f"\nTotal: {len(MODULES)} modules")


def list_themes():
    check_api_key()
    print("Recuperation des themes...")
    resp = requests.get(f"{BASE_URL}/themes", headers=get_headers(), verify=False)
    resp.raise_for_status()
    themes = resp.json()
    print(f"\n{'ID':<40} {'Nom':<30}")
    print("-" * 70)
    for t in themes:
        print(f"{t.get('id','?'):<40} {t.get('name','?'):<30}")
    print(f"\nTotal: {len(themes)} themes")
    return themes


def read_content(module_id):
    m = MODULES[module_id]
    filepath = m["file"]
    if not filepath.exists():
        print(f"  MANQUANT: {filepath}")
        return None
    with open(filepath, "r", encoding="utf-8") as fh:
        content = fh.read()
    slides = [s.strip() for s in content.split("\n---\n") if s.strip()]
    print(f"  Contenu: {len(slides)} slides, {len(content)} caracteres")
    return content


def create_generation(module_id, export_format=None):
    check_api_key()
    content = read_content(module_id)
    if not content:
        return None

    body = {
        "inputText": content,
        "textMode": DEFAULT_CONFIG["textMode"],
        "format": DEFAULT_CONFIG["format"],
        "cardSplit": "inputTextBreaks",
        "imageOptions": {"source": DEFAULT_CONFIG["imageSource"]},
    }

    if DEFAULT_CONFIG["textMode"] != "preserve":
        body["textOptions"] = {
            "tone": DEFAULT_CONFIG["tone"],
            "audience": DEFAULT_CONFIG["audience"],
            "language": DEFAULT_CONFIG["language"],
        }

    theme_id = os.getenv("GAMMA_THEME_ID")
    if theme_id:
        body["themeId"] = theme_id

    if export_format:
        body["exportAs"] = export_format

    print(f"  Envoi a Gamma ({DEFAULT_CONFIG['textMode']} mode)...")
    for attempt in range(3):
        try:
            resp = requests.post(
                f"{BASE_URL}/generations",
                headers=get_headers(),
                json=body,
                timeout=60,
                verify=False,
            )
            break
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as e:
            if attempt < 2:
                print(f"  Erreur reseau, retry dans 10s... ({e})")
                time.sleep(10)
            else:
                print(f"  ERREUR RESEAU apres 3 tentatives: {e}")
                return None

    if resp.status_code not in (200, 201):
        print(f"  ERREUR API ({resp.status_code}): {resp.text}")
        return None

    data = resp.json()
    gen_id = data.get("generationId") or data.get("id")
    warnings = data.get("warnings")
    if warnings:
        print(f"  Warning: {warnings}")
    print(f"  Generation lancee: {gen_id}")
    return gen_id


def poll_generation(gen_id, max_wait=600, interval=5, max_retries=5):
    print(f"  Attente (max {max_wait}s)...")
    elapsed = 0
    retries = 0
    while elapsed < max_wait:
        try:
            resp = requests.get(
                f"{BASE_URL}/generations/{gen_id}",
                headers=get_headers(),
                timeout=30,
                verify=False,
            )
            resp.raise_for_status()
            retries = 0
        except (
            requests.exceptions.ConnectionError,
            requests.exceptions.Timeout,
        ) as e:
            retries += 1
            if retries > max_retries:
                print(f"\n  ERREUR RESEAU apres {max_retries} tentatives: {e}")
                return {
                    "status": "network_error",
                    "generationId": gen_id,
                    "error": str(e),
                }
            print(f"\n  Erreur reseau (tentative {retries}/{max_retries}), retry dans 10s...")
            time.sleep(10)
            elapsed += 10
            continue

        data = resp.json()
        status = data.get("status", "unknown")

        if status == "completed":
            gamma_url = data.get("gammaUrl", "")
            export_url = data.get("exportUrl", "")
            credits = data.get("credits", "?")
            print(f"  OK! Credits: {credits}")
            return {
                "status": "completed",
                "gammaUrl": gamma_url,
                "exportUrl": export_url,
                "credits": credits,
            }
        elif status == "failed":
            error = data.get("error", "Erreur inconnue")
            print(f"  ECHEC: {error}")
            return {"status": "failed", "error": error}
        else:
            dots = "." * ((elapsed // interval) % 4 + 1)
            print(f"  {dots} ({elapsed}s)", end="\r")
            time.sleep(interval)
            elapsed += interval

    print(f"\n  TIMEOUT apres {max_wait}s")
    return {"status": "timeout", "generationId": gen_id}


def generate_one(module_id, export_format=None):
    m = MODULES[module_id]
    print(f"\n{'='*70}")
    print(f"[{module_id}] {m['title']}")
    print(f"{'='*70}")

    gen_id = create_generation(module_id, export_format)
    if not gen_id:
        return None

    result = poll_generation(gen_id)
    if result["status"] == "completed":
        print(f"  URL: {result['gammaUrl']}")
        if result.get("exportUrl"):
            print(f"  Export: {result['exportUrl']}")
    return result


def main():
    parser = argparse.ArgumentParser(
        description="Generateur Gamma - Workshop TaskFlow IFAPME"
    )
    parser.add_argument("--id", nargs="+", help="ID(s) de module a generer")
    parser.add_argument("--list", action="store_true", help="Lister les modules")
    parser.add_argument("--themes", action="store_true", help="Lister les themes Gamma")
    parser.add_argument("--export", choices=["pdf", "pptx"], help="Export en PDF ou PPTX")
    parser.add_argument("--dry-run", action="store_true", help="Verifier sans envoyer")

    args = parser.parse_args()

    if args.list:
        list_modules()
        return

    if args.themes:
        list_themes()
        return

    # Determiner les modules a traiter
    if args.id:
        ids = args.id
        for mid in ids:
            if mid not in MODULES:
                print(f"ERREUR: '{mid}' inconnu. Utilisez --list pour voir les IDs.")
                sys.exit(1)
    else:
        ids = list(MODULES.keys())

    # Dry-run
    if args.dry_run:
        print("MODE DRY-RUN\n")
        ok, missing = 0, 0
        for mid in ids:
            m = MODULES[mid]
            print(f"[{mid}] {m['title']}")
            content = read_content(mid)
            if content:
                ok += 1
                print("  OK\n")
            else:
                missing += 1
                print(f"  MANQUANT: {m['file']}\n")
        api_ok = API_KEY and API_KEY != "votre_cle_api_ici"
        print(f"Fichiers: {ok} OK, {missing} manquants")
        print(f"Cle API: {'configuree' if api_ok else 'NON configuree'}")
        return

    # Generation
    results = {}
    for mid in ids:
        result = generate_one(mid, args.export)
        results[mid] = result

    # Resume
    print(f"\n{'='*70}")
    print("RESUME")
    print(f"{'='*70}")
    for mid, result in results.items():
        status = result["status"] if result else "erreur"
        url = result.get("gammaUrl", "-") if result else "-"
        title = MODULES[mid]["title"][:40]
        print(f"  [{mid}] {title}... {status} -> {url}")

    # Sauvegarder les URLs
    output_file = SCRIPT_DIR / "gamma_urls.json"
    serializable = {}
    for mid, result in results.items():
        if result:
            serializable[mid] = {
                k: str(v) if not isinstance(v, (str, int, float, bool, type(None))) else v
                for k, v in result.items()
            }
        else:
            serializable[mid] = None
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(serializable, f, indent=2, ensure_ascii=False)
    print(f"\nResultats sauvegardes: {output_file}")


if __name__ == "__main__":
    main()
