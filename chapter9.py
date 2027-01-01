# def is_phone_number(text):
#     if len(text) != 12:  # Phone numbers have exactly 12 characters.
#         return False
#     for i in range(0, 3):  # The first three characters must be numbers.
#         if not text[i].isdecimal():
#             return False
#     if text[3] != '-':  # The fourth character must be a dash.
#         return False
#     for i in range(4, 7): # The next three characters must be numbers.
#         if not text[i].isdecimal():
#             return False
#     if text[7] != '-':  # The eighth character must be a dash.
#         return False
#     for i in range(8, 12):  # The next four characters must be numbers.
#         if not text[i].isdecimal():
#             return False
#     return True

# print('Is 415-555-4242 a phone number?', is_phone_number('415-555-4242'))
# print(is_phone_number('415-555-4242'))
# print('Is Moshi moshi a phone number?', is_phone_number('Moshi moshi'))
# print(is_phone_number('Moshi moshi'))


# # Regular Expressions
# import re
# phone_num_pattern_obj = re.compile(r'\d{3}-\d{3}-\d{4}')
# match_obj = phone_num_pattern_obj.search('My number is 415-555-4242.')
# print(match_obj.group(0))



# # import re
# # phone_re = re.compile(r'(\d\d\d)-(\d\d\d-\d\d\d\d)')
# # mo = phone_re.search('My number is 415-555-4242.')
# # print(mo.group(1))  # Returns the first group of the matched text
# # print(mo.group(2))  # Returns the second group of the matched text
# # print(mo.group(0))  # Also returns the full matched text

# # Using Escape Characters
# phone_re = re.compile(r'(\(\d\d\d\))-(\d\d\d-\d\d\d\d)')
# mo = phone_re.search('My number is (415)-555-4242.')
# print(mo.group(1))  # Returns the first group of the matched text
# print(mo.group(2))  # Returns the second group of the matched text
# print(mo.group(0))  # Also returns the full matched text


# # Check the vowel
# import re
# pattern = re.compile(r'[aeiouAEIOU]')
# print(pattern.findall("Hello its me sujan"))
# Check the vowel
import re
# pattern = re.compile(r'[aeiou]', re.IGNORECASE)
# print(pattern.findall("HELLO its me sujan"))

pattern = re.compile(r'\d')
print(pattern.findall("Hello its me sujan and iam 22 years old"))

pattern = re.compile(r'\d{2}')
print(pattern.findall("Hello its me sujan and iam 22 years old"))
