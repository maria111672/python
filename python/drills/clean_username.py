def clean_username(value):
    value = value.strip()
    value = value.lower()
    value = value.replace(" ", "_")

    return value
print (clean_username( " maria        adams "))