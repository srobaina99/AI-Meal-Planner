"""
Unit conversion service for ingredient quantities.
Handles weight, volume, and unit-to-weight conversions.
"""

# Weight conversions - all to kg base
WEIGHT_CONVERSIONS = {
    "kg": 1.0,
    "kilogramo": 1.0,
    "kilogramos": 1.0,
    "g": 0.001,
    "gramo": 0.001,
    "gramos": 0.001,
    "libra": 0.453592,
    "libras": 0.453592,
    "lb": 0.453592,
    "lbs": 0.453592,
    "oz": 0.0283495,
    "onza": 0.0283495,
    "onzas": 0.0283495,
}

# Volume conversions - all to ml base
VOLUME_CONVERSIONS = {
    "litro": 1000.0,
    "litros": 1000.0,
    "l": 1000.0,
    "ml": 1.0,
    "mililitro": 1.0,
    "mililitros": 1.0,
    "taza": 236.588,
    "tazas": 236.588,
    "cucharada": 14.787,
    "cucharadas": 14.787,
    "cucharadita": 4.929,
    "cucharaditas": 4.929,
    "cup": 236.588,
    "cups": 236.588,
    "tbsp": 14.787,
    "tsp": 4.929,
}

# Ingredient-specific weights (1 unit in kg)
# Based on average weights for common Spanish ingredients
INGREDIENT_WEIGHTS = {
    # Verduras
    "papa": 0.15,  # 1 potato ≈ 150g
    "cebolla": 0.15,  # 1 onion ≈ 150g
    "tomate": 0.2,  # 1 tomato ≈ 200g
    "ajo": 0.005,  # 1 clove ≈ 5g
    "zanahoria": 0.1,  # 1 carrot ≈ 100g
    "lechuga": 0.5,  # 1 head ≈ 500g
    "pimiento": 0.15,  # 1 pepper ≈ 150g
    "calabacín": 0.2,  # 1 zucchini ≈ 200g
    "berenjena": 0.3,  # 1 eggplant ≈ 300g
    "brócoli": 0.4,  # 1 head ≈ 400g
    "coliflor": 0.6,  # 1 head ≈ 600g
    "pepino": 0.3,  # 1 cucumber ≈ 300g
    "remolacha": 0.15,  # 1 beet ≈ 150g
    "calabaza": 1.5,  # 1 squash ≈ 1.5kg
    
    # Proteínas
    "huevo": 0.05,  # 1 egg ≈ 50g
    
    # Frutas
    "manzana": 0.18,  # 1 apple ≈ 180g
    "plátano": 0.12,  # 1 banana ≈ 120g
    "naranja": 0.15,  # 1 orange ≈ 150g
    "limón": 0.06,  # 1 lemon ≈ 60g
    "lima": 0.05,  # 1 lime ≈ 50g
    "sandía": 5.0,  # 1 watermelon ≈ 5kg
    "melón": 1.5,  # 1 melon ≈ 1.5kg
    "piña": 1.0,  # 1 pineapple ≈ 1kg
    "mango": 0.3,  # 1 mango ≈ 300g
    "pera": 0.15,  # 1 pear ≈ 150g
    "durazno": 0.15,  # 1 peach ≈ 150g
    "kiwi": 0.08,  # 1 kiwi ≈ 80g
}


def normalize_unit(unit: str) -> str:
    """
    Normalize unit string to lowercase and strip whitespace.
    
    Args:
        unit: Raw unit string from user input
        
    Returns:
        Normalized unit string
    """
    return unit.lower().strip()


def convert_to_standard_unit(
    quantity: float, from_unit: str, ingredient_name: str
) -> tuple[float, str]:
    """
    Convert any unit to a standard unit based on ingredient type.
    
    Args:
        quantity: Amount of ingredient
        from_unit: Original unit (e.g., "g", "taza", "unidades")
        ingredient_name: Name of ingredient for weight lookup
        
    Returns:
        Tuple of (converted_quantity, standard_unit)
        
    Examples:
        >>> convert_to_standard_unit(1, "unidades", "papa")
        (0.15, "kg")
        
        >>> convert_to_standard_unit(500, "g", "pollo")
        (0.5, "kg")
        
        >>> convert_to_standard_unit(2, "taza", "harina")
        (473.176, "ml")
    """
    from_unit_normalized = normalize_unit(from_unit)
    ingredient_name_normalized = ingredient_name.lower().strip()
    
    # Weight units → standardize to kg
    if from_unit_normalized in WEIGHT_CONVERSIONS:
        kg_value = quantity * WEIGHT_CONVERSIONS[from_unit_normalized]
        return (round(kg_value, 3), "kg")
    
    # Volume units → standardize to ml
    if from_unit_normalized in VOLUME_CONVERSIONS:
        ml_value = quantity * VOLUME_CONVERSIONS[from_unit_normalized]
        return (round(ml_value, 2), "ml")
    
    # Units (unidades) → convert to weight if possible
    if from_unit_normalized in ["unidades", "unidad", "unit", "units", "u"]:
        if ingredient_name_normalized in INGREDIENT_WEIGHTS:
            kg_value = quantity * INGREDIENT_WEIGHTS[ingredient_name_normalized]
            return (round(kg_value, 3), "kg")
        else:
            # Can't convert, keep as units
            return (quantity, "unidades")
    
    # Special cases
    if from_unit_normalized in ["dientes", "diente"]:  # garlic cloves
        if ingredient_name_normalized == "ajo":
            kg_value = quantity * 0.005  # 5g per clove
            return (round(kg_value, 3), "kg")
        return (quantity, "dientes")
    
    if from_unit_normalized in ["lata", "latas", "can", "cans"]:
        # Keep as latas (can't convert without knowing can size)
        return (quantity, "lata")
    
    if from_unit_normalized in ["docena", "docenas", "dozen"]:
        # Convert dozen to units
        return (quantity * 12, "unidades")
    
    if from_unit_normalized in ["tallo", "tallos", "stalk", "stalks"]:
        return (quantity, "tallo")
    
    if from_unit_normalized in ["botella", "botellas", "bottle", "bottles"]:
        return (quantity, "botella")
    
    # Unknown unit, return as-is
    return (quantity, from_unit_normalized)


def can_consolidate(unit1: str, unit2: str) -> bool:
    """
    Check if two units can be consolidated together.
    
    Args:
        unit1: First unit
        unit2: Second unit
        
    Returns:
        True if units can be consolidated, False otherwise
    """
    unit1_norm = normalize_unit(unit1)
    unit2_norm = normalize_unit(unit2)
    
    # Same unit
    if unit1_norm == unit2_norm:
        return True
    
    # Both are weight units
    if unit1_norm in WEIGHT_CONVERSIONS and unit2_norm in WEIGHT_CONVERSIONS:
        return True
    
    # Both are volume units
    if unit1_norm in VOLUME_CONVERSIONS and unit2_norm in VOLUME_CONVERSIONS:
        return True
    
    return False


def format_quantity(quantity: float, unit: str) -> str:
    """
    Format quantity and unit for display.
    
    Args:
        quantity: Numeric quantity
        unit: Unit string
        
    Returns:
        Formatted string like "2.5 kg" or "3 unidades"
    """
    # Remove trailing zeros and unnecessary decimals
    if quantity == int(quantity):
        qty_str = str(int(quantity))
    else:
        qty_str = f"{quantity:.2f}".rstrip("0").rstrip(".")
    
    return f"{qty_str} {unit}"

