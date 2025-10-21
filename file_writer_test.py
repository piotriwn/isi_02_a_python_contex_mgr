from context_managers import FileWriter

print("\n--- Test bez wyjatku ---\n")
with FileWriter("plik.txt") as plik:
    print("Plik otwarty wewnatrz kontekstu.")
    plik.write("Hello, World!")
    print("Zapisano do pliku.")


print("\n--- Test z wyjatkiem ---\n")
with FileWriter("plik2.txt") as plik:
    print("Plik otwarty wewnatrz kontekstu.")
    # informacja o tym wyjatku NIE JEST w stdout/err
    raise ValueError("Rzucam value error!")

# tak, poniewaz wyjatek nie jest propagowany
print("\nPo kontekście z wyjatkiem: Czy to się wyswietli?")
