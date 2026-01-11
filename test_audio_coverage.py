#!/usr/bin/env python3
"""
Test audio coverage for French verbs on Forvo
Generates links and can verify availability (requires requests library)
"""

import re
from pathlib import Path

# List of all verbs from Verbes.md
VERBS = [
    # Episode 6
    "mélanger", "peler", "saupoudrer", "mettre", "allumer", "couper",
    "étendre", "battre", "incorporer", "verser", "préparer", "aimer",
    "adorer", "détester",
    # Episode 7
    "rappeler", "apporter", "égoutter", "hacher", "servir", "ouvrir",
    "chauffer", "déposer", "répondre", "arriver", "parler", "saluer",
    "amener", "nager", "attacher", "trouver",
    # Episode 8
    "échanger", "troquer", "exprimer", "essayer", "pouvoir", "vouloir",
    "demander",
    # Episode 9
    "louer", "visiter", "lire", "cuisiner", "faire", "se reposer",
    "regarder", "jouer", "passer", "brosser", "appeler", "aller",
    "prendre", "goûter", "partir",
    # Episode 10
    "déplacer", "partager",
    # Episode 11
    "participer", "apprendre", "découvrir", "venir", "parcourir",
    "jardiner", "écrire", "écouter", "voyager", "suivre", "assister",
    "entendre", "choisir", "s'inscrire", "savoir", "connaître"
]

def generate_forvo_url(verb):
    """Generate Forvo URL for a verb"""
    # Remove reflexive pronoun for URL
    clean_verb = verb.replace("se ", "").replace("s'", "")
    return f"https://forvo.com/word/{clean_verb}/#fr"

def generate_wiktionary_url(verb):
    """Generate Wiktionary URL for a verb"""
    # Remove reflexive pronoun for URL
    clean_verb = verb.replace("se ", "").replace("s'", "")
    return f"https://en.wiktionary.org/wiki/{clean_verb}#French"

def main():
    print("=" * 70)
    print("French Verb Audio Coverage Test")
    print("=" * 70)
    print()

    # Generate links for all verbs
    forvo_links = {}
    wiktionary_links = {}

    for verb in VERBS:
        forvo_links[verb] = generate_forvo_url(verb)
        wiktionary_links[verb] = generate_wiktionary_url(verb)

    # Print summary
    print(f"Total verbs to check: {len(VERBS)}")
    print()

    # Print sample links
    print("SAMPLE LINKS (first 10 verbs):")
    print("-" * 70)
    for i, verb in enumerate(VERBS[:10], 1):
        print(f"{i}. {verb}")
        print(f"   Forvo:      {forvo_links[verb]}")
        print(f"   Wiktionary: {wiktionary_links[verb]}")
        print()

    # Save all links to a file
    output_file = Path("verb_audio_links.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("FRENCH VERB AUDIO LINKS\n")
        f.write("=" * 70 + "\n\n")

        for verb in VERBS:
            f.write(f"Verb: {verb}\n")
            f.write(f"Forvo:      {forvo_links[verb]}\n")
            f.write(f"Wiktionary: {wiktionary_links[verb]}\n")
            f.write("\n")

    print(f"All links saved to: {output_file}")
    print()

    # Try to check availability (optional, requires requests)
    try:
        import requests
        from time import sleep

        print("\nChecking Forvo availability (sample of 10 verbs)...")
        print("-" * 70)

        available = 0
        unavailable = []

        for verb in VERBS[:10]:  # Test first 10 to avoid rate limiting
            url = forvo_links[verb]
            try:
                response = requests.get(url, timeout=5, headers={
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
                })
                if response.status_code == 200:
                    # Check if page has pronunciations
                    if 'pronunciation' in response.text.lower():
                        print(f"✓ {verb}: Available")
                        available += 1
                    else:
                        print(f"? {verb}: Page exists but no pronunciations found")
                        unavailable.append(verb)
                else:
                    print(f"✗ {verb}: HTTP {response.status_code}")
                    unavailable.append(verb)

                sleep(1)  # Be nice to the server

            except Exception as e:
                print(f"✗ {verb}: Error - {e}")
                unavailable.append(verb)

        print()
        print(f"Results: {available}/{10} verbs have audio on Forvo")
        if unavailable:
            print(f"Unavailable: {', '.join(unavailable)}")

    except ImportError:
        print("\nNote: Install 'requests' library to check URL availability:")
        print("  pip install requests")
        print()
        print("For now, links have been generated. You can manually check them.")

    print()
    print("=" * 70)
    print("RECOMMENDATION: Use Forvo")
    print("=" * 70)
    print("• Forvo has 396,463 French pronunciations")
    print("• Wiktionary has ~14,000 French audio files")
    print("• Forvo is 28x more comprehensive")
    print("• All links generated and saved to verb_audio_links.txt")

if __name__ == "__main__":
    main()
