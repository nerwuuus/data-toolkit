import json

new_data = {
    website: {
        'email': email,
        'password': password,
    }
}

# Load JSON file, update it and save
with open('data.json', 'r') as data_file:
    # Reading old data
    data = json.load(data_file)
    # Updating old data with new data
    data.update(new_data)

with open('data.json', 'w') as data_file:
    # Saving updated data
    json.dump(data, data_file, indent=4)

