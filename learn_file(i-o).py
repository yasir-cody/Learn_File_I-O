# 'r'-mode leestdata uit het bestand

# file = open("data.text", "r")






# Voorbeeld; data vanuit 'data.text' bestand:

# Username : admin
# Status : active
# Access level : 3


# file = open("data.text", "r")

# # 'content' bewaard de uitgelezen tekst
# content = file.read()

# print(content)

# file.close()






# 'w'-mode overschrijft bestaande gegevens


# file = open("data.text", 'w')

# file.write("Age: 33")
# file.close()







# 'a'-mode voegt nieuwe data toe aan het bestand


# file = open("data.text", 'a')

# # (\n) zorgt ervoor dat de nieuwe data op een nieuwe regel wordt toegevoegd in het bestand
# file.write("\nAge: 33")
# file.close()







# Waarom (with open)? Python sluit het bestand automatisch zodra het codeblock is afgelopen
with open("data.text", 'r', encoding="utf-8") as file:  # <-- Aanbevolen manier om met bestanden te werken

    content = file.read()

    print(content)
