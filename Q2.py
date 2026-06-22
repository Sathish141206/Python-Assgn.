def calculate_raw_materials(item, quantity, recipes):
    # Base case: item has no recipe, it's a raw material
    if item not in recipes:
        return {item: quantity}
    
    result = {}
    
    # Recurse into each component needed for this item
    for component, amount_needed in recipes[item].items():
        sub_materials = calculate_raw_materials(component, amount_needed * quantity, recipes)
        
        # Computing result
        for material, amount in sub_materials.items():
            if material in result:
                result[material] += amount
            else:
                result[material] = amount
    
    return result

# Testing
# recipes = {
#     'SteelSword':  {'SteelIngot': 2, 'LeatherGrip': 1},
#     'SteelIngot':  {'IronOre': 3, 'Coal': 2},
#     'LeatherGrip': {'Leather': 1, 'String': 2},
#     'String':      {'PlantFibers': 3}
# }

# print(calculate_raw_materials('SteelSword', 5, recipes))