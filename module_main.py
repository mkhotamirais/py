import module_ref_1 as mr1
# from module_ref_1 import var_name
# built-in module
import platform
import datetime
import math
import json

mr1_name = mr1.var_name
platform_name = platform.system()
dir_platform = dir(platform)
dir_mr1 = dir(mr1)

# datetime
date_now = datetime.datetime.now()
date_year = date_now.year
date_formatted = date_now.strftime("%a")
date_create = datetime.datetime(2023, 9, 7)

# math
math_pi = math.pi
math_sqrt = math.sqrt(9)
math_ceil = math.ceil(9.1)
math_floor = math.floor(9.1)

# json to python
json_person = '{"name": "John", "age": 30, "city": "New York"}'
json_to_python = json.loads(json_person)

# python to json
python_person = {"name": "John", "age": 30, "city": "New York"}
python_to_json = json.dumps(python_person)
python_to_json_indent = json.dumps(python_person, indent=4)
python_to_json_indent_separator = json.dumps(python_person, indent=4, separators=(".", "=")) # defaultnya (", ", ": ")
python_to_json_indent_shortkey = json.dumps(python_person, indent=4, sort_keys=True)
# python to json: dict -> Object | list -> Array | str -> String | int -> Number | float -> Number | True -> true | False -> false | None -> null
print(python_to_json_indent_shortkey)