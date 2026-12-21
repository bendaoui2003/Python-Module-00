def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    a = "available"
    b = "total"
    c = "square meters"
    d = "covers"
    if seed_type == "tomato":
        if unit == "packets":
            print(seed_type.capitalize(), "seeds:", quantity, unit, a)
        else:
            print("Unknown unit type")
    elif seed_type == "carrot":
        if unit == "grams":
            print(seed_type.capitalize(), "seeds:", quantity, unit, b)
        else:
            print("Unknown unit type")
    elif seed_type == "lettuce":
        if unit == "area":
            print(seed_type.capitalize(), "seeds:", d, quantity, c)
        else:
            print("Unknown unit type")
    else:
        print("Unknown seed type")
