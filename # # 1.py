# # 1. Skapa en lista med namn och skriv ut med for-loop
# names = ["Anna", "Erik", "Sara", "Ali"]

# print("1. Ursprunglig lista:")
# for name in names:
#     print(name)

# # 2. Ändra ett namn
# names[0] = "Anne Onym"

# print("\n2. Efter att första namnet ändrats:")
# for name in names:
#     print(name)

# # 3. Lägg till ett nytt namn med append()
# names.append("Mohammed")

# print("\n3. Efter att ett nytt namn lagts till:")
# for name in names:
#     print(name)

# # 4. Skriv ut hur många namn som finns i listan
# print("\n4. Antal namn i listan:", len(names))

# # 5. Ta bort ett namn med pop()
# borttaget_namn = names.pop()

# print("\n5. Tog bort sista namnet:", borttaget_namn)
# print("Lista nu:")
# for name in names:
#     print(name)

# # 6. While-loop där användaren kan skriva in hur många namn som helst
# print("\n6. Lägg till valfritt antal namn (skriv 'stop' för att avsluta):")

# while True:
#     nytt_namn = input("Skriv ett namn: ")
#     if nytt_namn.lower() == "stop":
#         break
#     names.append(nytt_namn)

# print("\nLista efter while-loopen:")
# for name in names:
#     print(name)

# # 7. Möjlighet att ta bort ett namn med pop()
# if len(names) > 0:
#     bort_index = int(input("\n7. Skriv vilket index du vill ta bort (0, 1, 2...): "))
#     if 0 <= bort_index < len(names):
#         borttaget = names.pop(bort_index)
#         print("Tog bort:", borttaget)
#     else:
#         print("Fel index!")

# print("\nLista efter borttagning:")
# for name in names:
#     print(name)

# # 8. EXTRA: remove() – tar bort ett specifikt namn
# ta_bort = input("\n8. Skriv ett namn du vill ta bort med remove(): ")

# if ta_bort in names:
#     names.remove(ta_bort)
#     print("Tog bort:", ta_bort)
# else:
#     print("Namnet fanns inte i listan.")

# print("\nSlutlig lista:")
# for name in names:
#     print(name)