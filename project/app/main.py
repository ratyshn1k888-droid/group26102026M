from utils.string_utils import concatenate_strings

result = concatenate_strings(string_1='2', string_2='2')
print(result)
from utils.decorators import add_prefix


@add_prefix("[INFO] ")
def get_message():
    return "Application started"


print(get_message())