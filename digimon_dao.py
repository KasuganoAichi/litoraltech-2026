import sqlite3
from pathlib import Path

pasta = Path(__file__).parent
caminho_db = pasta / "digimon.db"

if __name__ == "__main__":
    print("Abrindo: ", caminho_db)
    print("Existe? ",caminho_db.exists())

conexao = sqlite3.connect(caminho_db)
cursor = conexao.cursor()

class DigimonDAO:
    def __init__(self, banco="digimon.db"):
        self.banco = banco
        self.criar_tabela()

    def criar_tabela(self):
        conexao = sqlite3.connect(self.banco)
        cursor = conexao.cursor()
        cursor.execute("""
            create table if not exists digimon(
                id integer primary key autoincrement,
                nome text,
                atributo text,
                nível text,
                tipo text,
                cor text
                )
            """)
        conexao.commit()
        conexao.close()

    def inserir(self,nome, atributo, nível, tipo, cor):
        conexao = sqlite3.connect(self.banco)
        cursor = conexao.cursor()
        cursor.execute(
            "insert into digimon (nome, atributo, nível, tipo, cor) values (?,?,?,?,?)",
            (nome, atributo, nível, tipo, cor)
        )
        conexao.commit()
        conexao.close()    

    def listar(self):
        conexao = sqlite3.connect(self.banco)
        cursor = conexao.cursor()
        cursor.execute("select * from digimon")
        digimon = cursor.fetchall()
        conexao.close()
        return digimon

    def buscar_por_id(self, id):
        conexao = sqlite3.connect(self.banco)
        cursor = conexao.cursor()
        cursor.execute("select * from digimon where id = ?", (id,))
        produto = cursor.fetchone()
        conexao.close()
        return produto

    def buscar_por_nome(self, nome):
        conexao = sqlite3.connect(self.banco)
        cursor = conexao.cursor()
        cursor.execute("select * from digimon where nome = ?", (nome,))
        digimon = cursor.fetchone()
        conexao.close()
        return digimon
    
    def atualizar(self, id, nome, atributo, nível, tipo, cor):
        conexao = sqlite3.connect(self.banco)
        cursor = conexao.cursor()
        cursor.execute(
            "update digimon set nome = ?, atributo = ?, nível = ?, tipo = ?, cor = ? where id = ?",
            (nome, atributo, nível, tipo, cor, id)
        )
        conexao.commit()
        conexao.close() 

    def deletar(self,id):
       conexao = sqlite3.connect(self.banco)
       cursor = conexao.cursor()
       cursor.execute("delete from digimon where id = ?",(id,))
       conexao.commit()
       conexao.close()

