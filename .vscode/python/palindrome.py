def check_palindrome(s):
    normalized_str = ''.join(s.split()).lower()
    if normalized_str == normalized_str[::-1]:
        return f'"{s}" is a palindrome.'
    else:
        return f'"{s}" is not a palindrome.'

# Example usage
input_string = input("Enter a string: ")
result = check_palindrome(input_string)
print(result)
# txt=input("")
# if txt==txt[::-1]:
#     print("yes")
# else:
#     print("no")