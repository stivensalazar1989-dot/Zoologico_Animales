import os

def limpiar():
    os.system("cls" if os.name == "nt" else "clear")


def titulo(texto):
    print("\n" + "🟦" * 50)
    print(f"   {texto.upper()}")
    print("🟦" * 50 + "\n")
