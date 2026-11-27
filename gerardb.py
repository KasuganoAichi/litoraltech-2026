import sqlite3
import csv
import digimon_dao
from pathlib import Path
#função que gera o banco de dados, sendo usada apenas para tal função
#também usada para atualizar o mesmo por completo quando necessário
#ou refazer o banco de dados caso tenha sido modificado
dao = digimon_dao.DigimonDAO()

with open("base_dados_digimon.csv", "r", encoding="utf-8") as arquivo_csv:
    leitor_csv = csv.reader(arquivo_csv)
    next(leitor_csv)  # Pular o cabeçalho do CSV
    for linha in leitor_csv:
        print(linha)
        id, nome, atributo, nível, tipo, cor = linha
        dao.inserir(nome.lower().replace(" ", ""), atributo, nível, tipo, cor)

print("Finalizado")
