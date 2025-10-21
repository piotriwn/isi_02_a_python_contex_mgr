from context_managers import FileWriter2


with FileWriter2("plik.txt") as plik:
    print("Plik otwarty wewnatrz kontekstu.")
    raise ValueError("Rzucam value error!")

print("Czy to sie wyswietli?")  # nie, poniewaz wyjatek jest propagowany
