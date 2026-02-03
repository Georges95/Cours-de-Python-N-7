import json
from pathlib import Path


DATA_FILE = Path("contacts.json")


def load_contacts() -> list[dict]:
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        if isinstance(data, list):
            return data

        return []
    except Exception:
        return []


def save_contacts(contacts: list[dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensure_ascii=False, indent=2)


def show_contacts(contacts: list[dict]) -> None:
    print()
    print("=== Contacts ===")

    if len(contacts) == 0:
        print("Aucun contact.")
        return

    for i in range(len(contacts)):
        c = contacts[i]
        name = c.get("name", "Sans nom")
        phone = c.get("phone", "Sans téléphone")
        print(f"{i} - {name} ({phone})")


def add_contact(contacts: list[dict]) -> None:
    print()
    name = input("Nom du contact : ").strip()
    phone = input("Téléphone : ").strip()

    if name == "" or phone == "":
        print("Nom ou téléphone vide, ajout annulé.")
        return

    # empêcher doublon exact (simple)
    for c in contacts:
        if c.get("name") == name and c.get("phone") == phone:
            print("Ce contact existe déjà.")
            return

    contacts.append({"name": name, "phone": phone})
    save_contacts(contacts)
    print("Contact ajouté (sauvegardé)")


def remove_contact(contacts: list[dict]) -> None:
    print()
    if len(contacts) == 0:
        print("Aucun contact à supprimer.")
        return

    index_text = input("Index à supprimer : ").strip()

    if not index_text.isdigit():
        print("Erreur : tu dois entrer un numéro.")
        return

    index = int(index_text)

    if index < 0 or index >= len(contacts):
        print("Erreur : index hors limite.")
        return

    removed = contacts.pop(index)
    save_contacts(contacts)
    print(f"Contact supprimé : {removed.get('name')} ({removed.get('phone')})")


def search_contact(contacts: list[dict]) -> None:
    print()
    query = input("Recherche nom : ").strip().lower()

    if query == "":
        print("Recherche vide.")
        return

    found = False
    for i in range(len(contacts)):
        c = contacts[i]
        name = str(c.get("name", "")).lower()

        if query in name:
            print(f"{i} - {c.get('name')} ({c.get('phone')})")
            found = True

    if not found:
        print("Aucun contact trouvé.")


def main() -> None:
    contacts = load_contacts()

    while True:
        print()
        print("=== MENU CONTACTS PRO ===")
        print("1 - Voir les contacts")
        print("2 - Ajouter un contact")
        print("3 - Supprimer un contact")
        print("4 - Rechercher un contact")
        print("5 - Quitter")

        choice = input("Choix : ").strip()

        if choice == "1":
            show_contacts(contacts)

        elif choice == "2":
            add_contact(contacts)

        elif choice == "3":
            remove_contact(contacts)

        elif choice == "4":
            search_contact(contacts)

        elif choice == "5":
            print("Au revoir ")
            break

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
