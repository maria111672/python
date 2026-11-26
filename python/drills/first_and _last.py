def first_and_last(value):
    if  value == "":

      return {"first": "", "last": ""}

    return {
        "first":value[0],
        "last":value[-1]
    }
    
print(first_and_last("weather"))     
