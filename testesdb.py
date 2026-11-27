import sqlite3
import digimon_dao
from pathlib import Path

dao = digimon_dao.DigimonDAO()

print("Listando todos os Dados: ")

for digimon in dao.listar():
    print(digimon)

print("\n\n\n\n Finalizado")