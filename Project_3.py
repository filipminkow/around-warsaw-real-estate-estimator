import pandas as pd
import numpy as np

# Ustawiamy seed dla reprodukowalności (Twoje ulubione 42!)
np.random.seed(42)
n_samples = 2000

# Generujemy losowe, ale realistyczne cechy mieszkań wokół Warszawy
data = {
    'metraz': np.random.uniform(35, 100, n_samples).round(1),
    'pokoje': np.random.choice([1, 2, 3, 4], n_samples, p=[0.1, 0.4, 0.3, 0.2]),
    'wiek_budynku': np.random.randint(0, 50, n_samples),
    'odleglosc_pkp_km': np.random.uniform(0.1, 5.0, n_samples).round(2),
    'miasto': np.random.choice(['Minsk Mazowiecki', 'Grodzisk Mazowiecki', 'Blonie', 'Pruszkow', 'Piaseczno'], n_samples)
}

df = pd.DataFrame(data)

# Prosty wzór na cenę z "szumem", żeby model miał co zgadywać
cena_bazowa = 400000
df['cena_pln'] = (
    cena_bazowa 
    + (df['metraz'] * 6000) 
    + (df['pokoje'] * 20000) 
    - (df['wiek_budynku'] * 2500) 
    - (df['odleglosc_pkp_km'] * 30000)
    + np.random.normal(0, 30000, n_samples) # Losowy szum rynkowy
).round(0)

# Zapisujemy nasz własny dataset do pliku CSV
df.to_csv('mieszkania_okolice_warszawy.csv', index=False)
print("Sukces! Twój własny zbiór danych został wygenerowany i zapisany jako 'mieszkania_okolice_warszawy.csv'")
