from context_managers import SafeDivision

print("\n--- Pierwszy test SafeDivision ---\n")
with SafeDivision() as sd:
    print("Próba podzielenia 10 przez 2:")
    wynik1 = sd.divide(10, 2)
    print(f"Wynik: {wynik1}")

    print("\nPróba podzielenia 10 przez 0:")
    wynik2 = sd.divide(10, 0)
    print(f"Wynik: {wynik2}")

# wyswietli sie, bo nie propagujemy wyjatku ZeroDivisionError
print("\nKoniec testu SafeDivision.")


print("\n --- Drugi test SafeDivision ---\n")
with SafeDivision() as sd:
    print("\nPróba podzielenia 10 przez 0:")
    wynik2 = sd.divide(10, 0)
    print(f"Wynik: {wynik2}")

    # kontekst zostanie opusciony przed tym wyjatkiem
    raise ValueError("Rzucam value error!")

print("\nKoniec testu 2 SafeDivision.")


print("\n--- Trzeci test SafeDivision ---\n")
with SafeDivision() as sd:
    print("\nPróba podzielenia 10 przez 3:")
    wynik2 = sd.divide(10, 3)
    print(f"Wynik: {wynik2}")

    raise ValueError("Rzucam value error!")  # ten wyjatek bedzie propagowany

# nie wyswietli sie, bo wyjatek jest propagowany
print("\nKoniec testu 3 SafeDivision.")
