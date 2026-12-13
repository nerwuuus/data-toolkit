import pandas as pd

student_dict = {
    "student": ["Angela", "James", "Lily"],
    "score": [56, 76, 98]
}

student_df = pd.DataFrame(student_dict)
print(student_df)

# # Loop through a df - not particularly useful
# for (key, value) in student_df.items():
#     print(student_df)

# Loop through rows of a df
for (index, row) in student_df.iterrows():
    if row.student == 'Angela':
        print(row.score)
