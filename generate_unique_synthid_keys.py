from pathlib import Path
from secrets import SystemRandom
import json


project_folder = Path(__file__).resolve().parent

config_folder = project_folder / "config"
config_folder.mkdir(exist_ok=True)

key_file = config_folder / "synthid_keyset_01.json"

#synthID key configuration - final
KEY_COUNT = 30
KEY_MIN = 1
KEY_MAX = 999_999
KEY_SET_ID = "key_set_01"
NGRAM_LENGTHS = [5,10] 

#to prevent any duplication or unintentional replacement of the frozen key set
if key_file.exists():
    raise FileExistsError("The key file already exists")

secure_random = SystemRandom() #to generate random integer keys

synthid_keys = secure_random.sample(range(KEY_MIN, KEY_MAX + 1), k=KEY_COUNT) 

#data validation checks
assert len(synthid_keys) == KEY_COUNT
assert len(set(synthid_keys)) == KEY_COUNT
assert all(isinstance(Key, int) for Key in synthid_keys)

#store the watermark configuration
Key_configuration = {
    "key_set_id" : KEY_SET_ID,
    "model_ID" : "meta-llama/Llama-3.2-3B-Instruct",
    "number_of_Keys" : KEY_COUNT,
    "ngram_length" : NGRAM_LENGTHS,
    "keys": synthid_keys
}

with open(key_file, "w", encoding="utf-8") as file:
    json.dump(Key_configuration,file,indent = 4)
           

print("SynthID key set generated successfully.")
print("Key set ID:", KEY_SET_ID)
print("Number of keys:", len(set(synthid_keys)))
print("n-gram lengths:", NGRAM_LENGTHS)
print("saved at:", key_file)
print("\nGenerated keys: ")
print(synthid_keys)