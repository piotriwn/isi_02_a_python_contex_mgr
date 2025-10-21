from context_managers import Logger

with Logger() as log:
    print("Jestem w kontekscie.")

# Start sekcji logowania.
# Jestem w kontekscie.
# Koniec sekcji logowania.
