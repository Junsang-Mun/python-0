import math

def NULL_not_found(object: any) -> int:
    if object is None:
        print(f"Nothing: {object} {type(object)}")
        return 0
    elif isinstance(object, float) and math.isnan(object):
        print(f"Cheese: {object} {type(object)}")
        return 0
    elif object == 0 and isinstance(object, int):
        print(f"Zero: {object} {type(object)}")
        return 0
    elif object == '' and isinstance(object, str):
        print(f"Empty: {type(object)}")
        return 0
    elif object is False and isinstance(object, bool):
        print(f"Fake: {object} {type(object)}")
        return 0
    else:
        print("Type not Found")
        return 1
