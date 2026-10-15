from encodings import utf_8

# Ble ikke helt ferdig med denne, men legger ved det jeg fikk gjort.

import json
def write_list_to_file(list_name, file_name):
    with open(file_name, 'w', encoding='utf-8') as file:
        for elements in list_name:
            file.write(elements)
            file.write('\n')


empty_list = []

def read_from_file_add_to_list(file_name, list_to_append):
    with open(file_name, 'r') as file:
        for elements in file:
            list_to_append.append(elements.removesuffix('\n'))


def write_dictionary_to_file_json(file_name, dictionary_name):
    with open(file_name, 'w', encoding='utf-8') as file:
        json.dump(dictionary_name, file)


# Denne fungerer ikke som den skal enda
empty_dict = {}
def read_from_json_add_to_dict(file_name, dict_name, key_name, key_value):
    with open(file_name, 'r'):
        dict_name.update({key_name: key_value})
