import string as st
import numpy as np

letras = st.ascii_letters
numeros = st.digits
especial = st.punctuation
algarismos = letras + numeros + especial
senha = np.random.choice(list(algarismos), 10)

print("=" * 40)
print("🔐 GERADOR DE SENHAS")
print("=" * 40)

print("\nSua senha segura é:\n")

print("👉 " + "".join(senha))

print("\n" + "=" * 40)