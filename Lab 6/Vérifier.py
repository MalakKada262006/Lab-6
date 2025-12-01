notes = [12, 9, 15, 8, 17, 13, 19, 10]
if not notes:
    print("Aucune note à traiter.")
    exit()

nb_notes = len(notes)

notes_normalisees = [note * 5 for note in notes] 
notes_bonus = [min(note + 1, 20) for note in notes]

moyenne_initiale = sum(notes) / nb_notes
moyenne_bonus = sum(notes_bonus) / len(notes_bonus)

seuil = 12
notes_valides = [note for note in notes_bonus if note >= seuil]

categories = []
for note in notes_bonus:
    if note >= 10:
        categories.append("Validation")
    elif 7 <= note < 10:
        categories.append("Rattrapage")
    else:
        categories.append("Échec")


top3 = sorted(notes, reverse=True)[:3]

lignes = []
lignes.append("=== Rapport des notes ===")
lignes.append(f"Nombre d'étudiants : {nb_notes}")
lignes.append(f"Notes originales : {notes}")
lignes.append(f"Notes normalisées (/100) : {notes_normalisees}")
lignes.append(f"Notes après bonus : {notes_bonus}")
lignes.append(f"Moyenne initiale : {moyenne_initiale:.2f}")
lignes.append(f"Moyenne après bonus : {moyenne_bonus:.2f}")
lignes.append(f"Notes ≥ {seuil} : {notes_valides} (soit {len(notes_valides)} étudiants)")
lignes.append(f"Top 3 des notes : {top3}")
lignes.append("Détails par étudiant :")

for index, note in enumerate(notes, start=1):
    bonus = notes_bonus[index - 1]
    cat = categories[index - 1]
    lignes.append(f"  Étudiant {index:02d} — note {note:>5.2f} → bonus {bonus:>5.2f} → {cat}")

rapport = "\n".join(lignes)
print(rapport)

with open("rapport_notes.txt", "w", encoding="utf-8") as f:
    f.write(rapport)