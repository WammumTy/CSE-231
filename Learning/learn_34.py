messy = [" alice ", "BOB", "  ", "charLie", "   daisy"]

def clean_names(names_list):
    clean = []
    for name in names_list:
        strip = name.strip()
        if strip:
            clean.append(strip.capitalize())
    names_list[:] = clean

        

clean_names(messy)
print(messy)