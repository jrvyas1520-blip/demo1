'''input('10')
int_val = int(user_input)
float_val = float(user_input)
bool_val = bool(user_input)

print("Integer:", int_val, "| Type:", type(int_val))
print("Float:", float_val, "| Type:", type(float_val))
print("Boolean:", bool_val, "| Type:", type(bool_val))

user_input = float(input("Enter a floating-point number: "))

int_val = int(user_input)

print("Original floating-point number:", user_input)
print("Converted integer number:", int_val)

print("Difference: int() removes the decimal part without rounding.")

user_input = input("Enter True or False: ")

bool_val = user_input.lower() == "true"

print("Boolean value:", bool_val)
print("Data type:", type(bool_val))'''

user_input = input("Enter True or False: ")

bool_val = user_input.lower() == "true"

int_val = int(bool_val)
str_val = str(bool_val)

print("Boolean value:", bool_val)
print("Integer value:", int_val)
print("String value:", str_val)

print("Boolean type:", type(bool_val))
print("Integer type:", type(int_val))
print("String type:", type(str_val))
