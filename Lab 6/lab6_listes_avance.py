
notes = [12, 9, 15, 8, 17, 13, 19, 10]
if not notes:
    print("Aucune note à traiter.")
    exit()
total = 0
nb_notes = len(notes)
for note in notes:
    total += note
moyenne = total / nb_notes
print(f"Moyenne : {moyenne:.2f}")
notes_bonus = [min(note + 1, 20) for note in notes]
print("Notes après bonus :", notes_bonus)
seuil = 12
notes_valides = [note for note in notes if note >= seuil]
print(f"Notes ≥ {seuil} :", notes_valides)