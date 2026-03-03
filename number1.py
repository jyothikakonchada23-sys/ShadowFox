def format_number(num, fmt):
   
    formatted = format(num, fmt)
    return formatted

result = format_number(145, 'o')
print("Formatted result:", result)