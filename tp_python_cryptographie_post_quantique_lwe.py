# ======================================================
# TP M2 - Cryptographie Post-Quantique
# Implémentation simplifiée du problème LWE (Learning With Errors)
# ======================================================

import numpy as np

# -----------------------------
# 1. Paramètres
# -----------------------------
n = 8   # dimension du secret
q = 97  # modulo (nombre premier)

# -----------------------------
# 2. Génération des clés
# -----------------------------
def keygen():
    s = np.random.randint(0, q, size=(n, 1))  # clé secrète
    A = np.random.randint(0, q, size=(n, n))  # matrice publique
    e = np.random.randint(-1, 2, size=(n, 1)) # petite erreur
    b = (A @ s + e) % q
    return (A, b), s

# -----------------------------
# 3. Chiffrement
# -----------------------------
def encrypt(public_key, message):
    A, b = public_key
    r = np.random.randint(0, 2, size=(n, 1))
    u = (A.T @ r) % q
    v = (b.T @ r + message * (q // 2)) % q
    return u, v

# -----------------------------
# 4. Déchiffrement
# -----------------------------
def decrypt(secret_key, ciphertext):
    u, v = ciphertext
    s = secret_key
    x = (v - (s.T @ u)) % q
    return int(x > q // 4)

# -----------------------------
# 5. Test
# -----------------------------
if __name__ == "__main__":
    public_key, secret_key = keygen()

    message = 1  # bit à chiffrer (0 ou 1)
    print("Message original:", message)

    ciphertext = encrypt(public_key, message)
    print("Chiffre:", ciphertext)

    decrypted = decrypt(secret_key, ciphertext)
    print("Message déchiffré:", decrypted)

# -----------------------------
# 6. Questions (à faire)
# -----------------------------
# 1. Augmenter n et observer l'impact
# 2. Modifier la distribution de l'erreur
# 3. Implémenter un schéma avec plusieurs bits
# 4. Étudier le taux d'erreur de déchiffrement
# 5. Lien avec les réseaux euclidiens (lattices)
