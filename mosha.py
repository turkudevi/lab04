
try:
    vitlindja_str = input("Shkruani vitin e lindjes: ")
    vitlindja = int(vitlindja_str)
    mosha = 2025 - vitlindja
    if mosha < 0:
        print('Vit i pavlefshëm')
    else:
        print(f'Je {mosha} vjeç.')
except ValueError:
    print("Ju lutem shkruani një numër të vlefshëm për vitin e lindjes.")
