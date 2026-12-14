"""
Script de diagnóstico para verificar la estructura de kerykeion
"""
from kerykeion import AstrologicalSubject
from datetime import datetime

# Crear sujeto de prueba
subject = AstrologicalSubject(
    name="Test",
    year=1986,
    month=9,
    day=16,
    hour=17,
    minute=55,
    lat=19.3889,
    lng=-99.2222,
    tz_str="America/Mexico_City"
)

print("=== ESTRUCTURA DE subject.sun ===")
print(f"Type: {type(subject.sun)}")
print(f"Value: {subject.sun}")
print(f"Dir: {[x for x in dir(subject.sun) if not x.startswith('_')]}")

if hasattr(subject.sun, '__dict__'):
    print(f"Dict: {subject.sun.__dict__}")

print("\n=== ESTRUCTURA DE subject.first_house ===")
print(f"Type: {type(subject.first_house)}")
print(f"Value: {subject.first_house}")

print("\n=== ESTRUCTURA DE subject.aspects_list ===")
print(f"Has aspects_list: {hasattr(subject, 'aspects_list')}")
if hasattr(subject, 'aspects_list'):
    print(f"Type: {type(subject.aspects_list)}")
    if subject.aspects_list:
        print(f"First aspect: {subject.aspects_list[0]}")
        
print("\n=== OTROS ATRIBUTOS ===")
attrs = [x for x in dir(subject) if not x.startswith('_') and not callable(getattr(subject, x))]
print("Primeros 30 atributos:")
for attr in attrs[:30]:
    try:
        val = getattr(subject, attr)
        print(f"{attr}: {type(val).__name__}")
    except:
        pass
