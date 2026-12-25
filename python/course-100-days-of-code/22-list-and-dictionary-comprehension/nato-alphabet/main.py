import pandas as pd

#TODO 1. Create a dictionary in this format:
{"A": "Alfa", "B": "Bravo"}

df_raw = pd.read_csv(
    r"22-list-and-dictionary-comprehension\nato-alphabet\nato_phonetic_alphabet.csv"
)

# df_raw structure: letter, code
nato = {}
for (index, row) in df_raw.iterrows():
    nato[row.letter] = row.code


#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
user_input = input('Type in any word to transform it to the phonetic code words: ').upper()

def match_letter():
    word = []

    for letter in user_input:
        alphabet = nato[letter]
        word.append(alphabet)

    return word

keep_asking = True
while keep_asking:
    try:
        word = match_letter()
        keep_asking = False
    except KeyError:
        user_input = input('Sorry. Only letters or alphabet please. \n' \
        'Enter a word: ').upper()
print(word)
