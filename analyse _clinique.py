# Projet : Analyse Clinique Haiti
# Auteur : Haram-data
# Date   : 2026

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Créer la base de données
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Créer la table patients
cursor.execute("""
    CREATE TABLE patients (
        id INTEGER, nom TEXT, age INTEGER,
        ville TEXT, maladie TEXT,
        tension INTEGER
    )
""")

# Ajouter les patients
cursor.executemany("INSERT INTO patients VALUES (?,?,?,?,?,?)", [
    (1, "Marie",  35, "Port-au-Prince", "Diabete",      120),
    (2, "Jean",   52, "Cap-Haitien",    "Hypertension", 155),
    (3, "Pierre", 28, "Port-au-Prince", "Grippe",       110),
    (4, "Rose",   61, "Gonaives",       "Hypertension", 165),
    (5, "Claude", 44, "Cap-Haitien",    "Diabete",      135),
])

conn.commit()

# Analyse patients a risque
print("=== PATIENTS A RISQUE ===")
df = pd.read_sql("""
    SELECT nom, age, maladie, tension,
           CASE
               WHEN tension > 150 THEN 'Critique'
               WHEN tension > 130 THEN 'Elevee'
               ELSE 'Normale'
           END as statut
    FROM patients
    ORDER BY tension DESC
""", conn)
print(df)

print("")
print("Patient le plus a risque :", df.iloc[0]["nom"])
print("Sa tension
