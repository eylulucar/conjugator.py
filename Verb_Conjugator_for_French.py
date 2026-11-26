"""Conjugueur français d’Eylül — version 2.0 (indicatif)."""

import argparse
import unicodedata
from pathlib import Path

SUBJECTS = ("je", "tu", "il/elle/on", "nous", "vous", "ils/elles")
TENSES = ("présent", "imparfait", "futur")
ER = "parler aimer trouver donner passer chanter écouter regarder travailler jouer habiter".split()
IR = "finir choisir réussir grandir".split()
# Six present forms followed by the future stem. The imperfect uses the
# first-person plural present stem, except for être and impersonal falloir.
LEXICON = {
    "aller": "vais vas va allons allez vont ir",
    "prendre": "prends prends prend prenons prenez prennent prendr",
    "vivre": "vis vis vit vivons vivez vivent vivr",
    "être": "suis es est sommes êtes sont ser",
    "avoir": "ai as a avons avez ont aur",
    "faire": "fais fais fait faisons faites font fer",
    "dire": "dis dis dit disons dites disent dir",
    "pouvoir": "peux peux peut pouvons pouvez peuvent pourr",
    "savoir": "sais sais sait savons savez savent saur",
    "venir": "viens viens vient venons venez viennent viendr",
    "voir": "vois vois voit voyons voyez voient verr",
    "devoir": "dois dois doit devons devez doivent devr",
    "mettre": "mets mets met mettons mettez mettent mettr",
    "jeter": "jette jettes jette jetons jetez jettent jetter",
    "manger": "mange manges mange mangeons mangez mangent manger",
    "commencer": "commence commences commence commençons commencez commencent commencer",
    "boire": "bois bois boit buvons buvez boivent boir",
    "dormir": "dors dors dort dormons dormez dorment dormir",
    "lire": "lis lis lit lisons lisez lisent lir",
    "écrire": "écris écris écrit écrivons écrivez écrivent écrir",
    "acheter": "achète achètes achète achetons achetez achètent achèter",
    "vendre": "vends vends vend vendons vendez vendent vendr",
}
VERBS = sorted(set(ER + IR + list(LEXICON) + ["falloir"]))


def normalize(text):
    return unicodedata.normalize("NFC", text.strip().lower())


def conjugate_verb(verb, tense="présent"):
    """Return subject -> form. Reject verbs outside the teaching vocabulary."""
    verb, tense = normalize(verb), normalize(tense)
    if verb not in VERBS:
        raise ValueError(f"Verbe hors du répertoire : {verb}. Consultez --list.")
    if tense not in TENSES:
        raise ValueError(f"Temps inconnu : {tense}.")
    if verb == "falloir":
        return {"il": {"présent": "faut", "imparfait": "fallait", "futur": "faudra"}[tense]}
    if verb in LEXICON:
        *present, future = LEXICON[verb].split()
    else:
        endings = "e es e ons ez ent" if verb in ER else "is is it issons issez issent"
        present = [verb[:-2] + ending for ending in endings.split()]
        future = verb
    forms = present
    if tense == "futur":
        forms = [future + ending for ending in "ai as a ons ez ont".split()]
    elif tense == "imparfait":
        stem = "ét" if verb == "être" else present[3][:-3]
        forms = [stem + ending for ending in "ais ais ait ions iez aient".split()]
        if verb in ("manger", "commencer"):
            forms[3:5] = [verb[:-2] + ending for ending in ("ions", "iez")]
    return dict(zip(SUBJECTS, forms))


def table(verb, tense):
    lines = [f"{verb} — {tense} de l’indicatif"]
    for subject, form in conjugate_verb(verb, tense).items():
        if subject == "je" and form[0] in "aeiouhéèê":
            lines.append("j’" + form)
        else:
            lines.append(f"{subject} {form}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("verbe", nargs="*")
    parser.add_argument("--temps", choices=TENSES, default="présent")
    parser.add_argument("--list", action="store_true", help="afficher les infinitifs disponibles")
    parser.add_argument("--all", action="store_true", help="conjuguer tout le répertoire")
    parser.add_argument("--output", type=Path, help="créer un fichier texte UTF-8")
    parser.add_argument("--version", action="version", version="2.0")
    args = parser.parse_args()
    if args.list:
        print(", ".join(VERBS))
        return
    verbs = VERBS if args.all else args.verbe
    try:
        if not verbs:
            verbs = [input("Quel verbe ? ")]
        result = "\n\n".join(table(normalize(v), args.temps) for v in verbs)
        if args.output:
            with args.output.open("x", encoding="utf-8") as file:
                file.write(result + "\n")
        print(result)
    except (ValueError, OSError, EOFError) as error:
        parser.exit(2, f"Erreur : {error}\n")


if __name__ == "__main__":
    main()
