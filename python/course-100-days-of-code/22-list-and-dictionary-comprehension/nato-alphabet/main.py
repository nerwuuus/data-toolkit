import pandas as pd

#TODO 1. Create a dictionary in this format:
{"A": "Alfa", "B": "Bravo"}

df_raw = pd.read_csv(
    r"22-list-and-dictionary-comprehension\nato-alphabet\nato_phonetic_alphabet.csv"
)

nato = {}
for (key, value) in df_raw:
    nato.append(key, value)

print(nato)

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

