class Logger:
    def __enter__(self):
        print("Start sekcji logowania.")

    def __exit__(self, exc_type, exc_value, exc_tb):
        print("Koniec sekcji logowania.")


class FileWriter:
    def __init__(self, sciezka):
        self.sciezka = sciezka

    def __enter__(self):
        print("Otwieram plik.")
        self.plik = open(self.sciezka, "w")
        return self.plik

    def __exit__(self, exc_type, exc_value, exc_tb):
        print("Zamykam plik.")
        self.plik.close()
        # gdy odkomentujemy 2 linijki nizej:
        # - tresc bledu bedzie wyswietlona
        # - ale wciaz blad nie bedzie propagowany i interpretacja kodu bedzie kontynuowana
        # if exc_type:
        #     print(f"Błąd podczas zapisu: {exc_value}")
        return True  # nie propagujemy wyjątku dalej


class FileWriter2:
    def __init__(self, sciezka):
        self.sciezka = sciezka

    def __enter__(self):
        print("Otwieram plik.")
        self.plik = open(self.sciezka, "w")
        return self.plik

    def __exit__(self, exc_type, exc_value, exc_tb):
        print("Zamykam plik.")
        self.plik.close()
        if exc_type:
            print(f"Błąd podczas zapisu: {exc_value}")
        return False  # propagujemy wyjątek


class SafeDivision:
    def __enter__(self):
        print("Kontekst bezpiecznego dzielenia przez 0.")
        return self

    def divide(self, a, b):
        return a / b

    def __exit__(self, exc_type, exc_value, exc_tb):
        if exc_type and exc_type is ZeroDivisionError:
            print(f"Nie mozna dzielic przez 0")
            return True  # nie propaguj wyjatku dalej
        return False  # propaguj inne wyjatki
