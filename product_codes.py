number_of_codes = int(input())

def remove(code:str) -> str:
    chars = list(code)
    numbers = ""
    final_code = ""

    for i in range(len(chars)):
        char = chars[i]

        if char.isupper():
            final_code += char
        elif char == "-":
            numbers += char
        elif char.isnumeric():
            if not chars[i-1].isnumeric():
                numbers += "+"
            numbers += char

        print(numbers)
    
    final_code += str(eval(numbers))
    return final_code

if number_of_codes > 0:
    for i in range(number_of_codes):
        code = input()
        final_code = remove(code)
        print(final_code)