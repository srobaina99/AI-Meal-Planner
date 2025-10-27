"""
Seed the ingredient table with ~95 common Spanish ingredients.
Run this after `reflex db migrate`

Usage:
    python scripts/seed_ingredients.py
"""

import os
import sys
from uuid import uuid4

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
from sqlmodel import Session, create_engine

from app.models.ingredient import Ingredient

# Load environment variables
load_dotenv()

INGREDIENTS = [
    # Verduras (20)
    ("papa", "Verduras", "kg", ["papas", "patata", "patatas"]),
    ("cebolla", "Verduras", "unidades", ["cebollas"]),
    ("tomate", "Verduras", "unidades", ["tomates"]),
    ("ajo", "Verduras", "dientes", ["ajo"]),
    ("zanahoria", "Verduras", "unidades", ["zanahorias"]),
    ("lechuga", "Verduras", "unidades", ["lechugas"]),
    ("pimiento", "Verduras", "unidades", ["pimientos"]),
    ("calabacín", "Verduras", "unidades", ["calabacines"]),
    ("berenjena", "Verduras", "unidades", ["berenjenas"]),
    ("espinaca", "Verduras", "kg", ["espinacas"]),
    ("brócoli", "Verduras", "unidades", ["brócolis"]),
    ("coliflor", "Verduras", "unidades", ["coliflores"]),
    ("pepino", "Verduras", "unidades", ["pepinos"]),
    ("apio", "Verduras", "tallo", ["tallos de apio"]),
    ("remolacha", "Verduras", "unidades", ["remolachas"]),
    ("champiñón", "Verduras", "kg", ["champiñones", "hongos"]),
    ("maíz", "Verduras", "taza", ["choclo", "elote"]),
    ("guisante", "Verduras", "taza", ["arvejas"]),
    ("judía verde", "Verduras", "kg", ["habichuelas verdes"]),
    ("calabaza", "Verduras", "kg", ["zapallo"]),
    
    # Proteínas (15)
    ("pechuga de pollo", "Proteínas", "kg", ["pechuga"]),
    ("muslo de pollo", "Proteínas", "kg", ["muslos"]),
    ("carne de res", "Proteínas", "kg", ["carne molida", "bistec"]),
    ("carne molida", "Proteínas", "kg", ["carne picada"]),
    ("cerdo", "Proteínas", "kg", ["carne de cerdo"]),
    ("pescado", "Proteínas", "kg", ["filete de pescado"]),
    ("salmón", "Proteínas", "kg", ["filete de salmón"]),
    ("atún", "Proteínas", "lata", ["atún enlatado"]),
    ("camarones", "Proteínas", "kg", ["gambas"]),
    ("huevo", "Proteínas", "docena", ["huevos"]),
    ("tofu", "Proteínas", "kg", ["tofu"]),
    ("lentejas", "Proteínas", "kg", ["lenteja"]),
    ("garbanzos", "Proteínas", "kg", ["garbanzo"]),
    ("frijoles negros", "Proteínas", "kg", ["porotos negros", "caraotas"]),
    ("frijoles pintos", "Proteínas", "kg", ["porotos"]),
    
    # Lácteos (9)
    ("leche", "Lácteos", "taza", ["leche"]),
    ("queso", "Lácteos", "kg", ["queso rallado"]),
    ("yogur", "Lácteos", "taza", ["yogurt"]),
    ("mantequilla", "Lácteos", "kg", ["manteca"]),
    ("crema", "Lácteos", "taza", ["crema de leche"]),
    ("queso crema", "Lácteos", "kg", ["queso blanco"]),
    ("queso parmesano", "Lácteos", "kg", ["parmesano"]),
    ("queso mozzarella", "Lácteos", "kg", ["mozzarella"]),
    ("queso cheddar", "Lácteos", "kg", ["cheddar"]),
    
    # Despensa (17)
    ("arroz", "Despensa", "kg", ["arroz blanco"]),
    ("pasta", "Despensa", "kg", ["fideos", "macarrones"]),
    ("harina", "Despensa", "kg", ["harina de trigo"]),
    ("azúcar", "Despensa", "kg", ["azúcar"]),
    ("sal", "Despensa", "kg", ["sal"]),
    ("aceite de oliva", "Despensa", "litro", ["aceite"]),
    ("aceite vegetal", "Despensa", "litro", ["aceite de girasol"]),
    ("vinagre", "Despensa", "litro", ["vinagre blanco"]),
    ("salsa de soja", "Despensa", "litro", ["soya"]),
    ("pan", "Despensa", "unidades", ["pan"]),
    ("tortillas", "Despensa", "unidades", ["tortillas"]),
    ("avena", "Despensa", "kg", ["avena"]),
    ("quinoa", "Despensa", "kg", ["quinua"]),
    ("caldo de pollo", "Despensa", "litro", ["consomé"]),
    ("caldo de verduras", "Despensa", "litro", ["consomé vegetal"]),
    ("tomate enlatado", "Despensa", "lata", ["tomate en lata"]),
    ("atún enlatado", "Despensa", "lata", ["atún en lata"]),
    
    # Especias (14)
    ("pimienta", "Especias", "cucharada", ["pimienta negra"]),
    ("comino", "Especias", "cucharada", ["comino"]),
    ("pimentón", "Especias", "cucharada", ["paprika"]),
    ("orégano", "Especias", "cucharada", ["orégano"]),
    ("albahaca", "Especias", "cucharada", ["basilico"]),
    ("cilantro", "Especias", "cucharada", ["culantro"]),
    ("perejil", "Especias", "cucharada", ["perejil"]),
    ("canela", "Especias", "cucharada", ["canela"]),
    ("jengibre", "Especias", "cucharada", ["gengibre"]),
    ("ajo en polvo", "Especias", "cucharada", ["ajo polvo"]),
    ("cebolla en polvo", "Especias", "cucharada", ["cebolla polvo"]),
    ("chile en polvo", "Especias", "cucharada", ["chile polvo"]),
    ("curry", "Especias", "cucharada", ["curry"]),
    ("mostaza", "Especias", "cucharada", ["mostaza"]),
    
    # Frutas (14)
    ("manzana", "Frutas", "unidades", ["manzanas"]),
    ("plátano", "Frutas", "unidades", ["bananas", "guineo"]),
    ("naranja", "Frutas", "unidades", ["naranjas"]),
    ("limón", "Frutas", "unidades", ["limones"]),
    ("lima", "Frutas", "unidades", ["limas"]),
    ("fresa", "Frutas", "taza", ["fresas"]),
    ("uva", "Frutas", "kg", ["uvas"]),
    ("sandía", "Frutas", "unidades", ["sandías"]),
    ("melón", "Frutas", "unidades", ["melones"]),
    ("piña", "Frutas", "unidades", ["piñas"]),
    ("mango", "Frutas", "unidades", ["mangos"]),
    ("pera", "Frutas", "unidades", ["peras"]),
    ("durazno", "Frutas", "unidades", ["duraznos", "melocotones"]),
    ("kiwi", "Frutas", "unidades", ["kiwis"]),
    
    # Otros (8)
    ("chocolate", "Otros", "kg", ["cacao"]),
    ("café", "Otros", "kg", ["café molido"]),
    ("té", "Otros", "cucharada", ["té"]),
    ("miel", "Otros", "kg", ["miel"]),
    ("mermelada", "Otros", "kg", ["jam"]),
    ("mayonesa", "Otros", "kg", ["mayo"]),
    ("ketchup", "Otros", "botella", ["cátsup"]),
    ("salsa picante", "Otros", "botella", ["salsa"]),
]


def seed_ingredients():
    """Seed ingredient table."""
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        print("ERROR: DATABASE_URL not set in .env")
        sys.exit(1)
    
    engine = create_engine(db_url)
    
    with Session(engine) as session:
        print(f"Seeding {len(INGREDIENTS)} ingredients...")
        
        for name, category, default_unit, aliases in INGREDIENTS:
            # Check if already exists
            existing = session.query(Ingredient).filter(
                Ingredient.name == name
            ).first()
            
            if existing:
                print(f"  ⊘ {name} (already exists)")
                continue
            
            ingredient = Ingredient(
                id=uuid4(),
                name=name,
                category=category,
                default_unit=default_unit,
                aliases=aliases
            )
            session.add(ingredient)
            print(f"  ✓ {name}")
        
        session.commit()
        print(f"\n✅ Seeding complete! {len(INGREDIENTS)} ingredients in database.")


if __name__ == "__main__":
    seed_ingredients()
