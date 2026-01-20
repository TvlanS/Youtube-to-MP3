from pyprojroot import here
from pathlib import Path

pr = here()


data_path = here("data")
config_path = here("config")
utils_path = here("utils")

print(f"Project root: {pr}")
print(f"Data path: {data_path}")