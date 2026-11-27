import digimon_dao
import random

def verificar_chute(digimon_alvo, digimon_chute):


    _, nome_alvo, attr_alvo, nivel_alvo, tipo_alvo, cor_alvo = digimon_alvo
    _, nome_chute, attr_chute, nivel_chute, tipo_chute, cor_chute = digimon_chute

    # "Teste de preguiçoso", se acertou o nome, já venceu!
    if nome_alvo.strip().lower().replace(" ","") == nome_chute.strip().lower().replace(" ",""):
        return ["Verde", "Verde", "Verde", "Verde", True]

    resultados = []

    #Se errou o nome, compara Atributo, Nível e Tipo, adiciona a lista "Verde"
    #quando forem iguais ou "Vermelho" quando forem diferentes
    pares_digimon = [
        (attr_alvo, attr_chute),
        (nivel_alvo, nivel_chute),
        (tipo_alvo, tipo_chute)
    ]

    for alvo, chute in pares_digimon:
        if alvo.strip().lower() == chute.strip().lower():
            resultados.append("Verde")
        else:
            resultados.append("Vermelho")

    #compara dois sets de strings de cores
    set_alvo = parsear_cores(cor_alvo)
    set_chute = parsear_cores(cor_chute)

    #se forem iguais, retorna "Verde"
    if set_chute == set_alvo:
        resultados.append("Verde") 
    #se algo do chute estiver contido no alvo, retorna "Amarelo"/parcial
    elif set_chute & set_alvo:
        resultados.append("Amarelo")
    #se não, retorna "Vermelho"
    else:
        resultados.append("Vermelho")

    resultados.append(False)
    #retorna uma lista de cores a serem informadas para a interface e True ou False
    #True, jogador acertou o digimon
    #False, jogador errou e o jogo continua
    return resultados

def comparar_nivel(nivel_alvo, nivel_chute):
    #Gera um dicionário de hierarquia de nível evolutivo
    #no programa principal, adiciona setas indicando se o nível
    #do alvo é maior ou menor que do chute
    #Armadura e Híbrido não possuem posição específica
    #nem número definido
    hierarquia = {
        "bebê": 1,
        "treinamento": 2,
        "novato": 3,
        "campeão": 4,
        "perfeito": 5,
        "extremo": 6,
        "extremo +": 7
    }

    n_alvo = nivel_alvo.strip().lower()
    n_chute = nivel_chute.strip().lower()

    # Se forem iguais, ou se algum deles for Armadura/Híbrido (não está no dicionário)
    if (n_alvo == n_chute) or (n_alvo not in hierarquia) or (n_chute not in hierarquia):
        return ""

    # Compara os pesos numéricos
    if hierarquia[n_alvo] > hierarquia[n_chute]:
        return " ↑"
    else:
        return " ↓"

#gera um set de string para se comparado na função principal
def parsear_cores(texto_cores: str) -> set[str]:
    if not texto_cores:
        return set()
    return {cor.strip().lower() for cor in texto_cores.split(",") if cor.strip()}

#função base de testes da lógica, roda apenas quando logicawordle for rodado
#roda de forma infinita para verificação das cores sendo recebidas
if __name__ == "__main__":
    dao = digimon_dao.DigimonDAO()
    alvo = dao.buscar_por_id(random.randint(1,476))

    while True:
        chute = input("Advinhar: ").strip().lower().replace(" ","")
        digimon = dao.buscar_por_nome(chute)
        if digimon == None:
            print("Informe um nome válido")
            continue
        lista = verificar_chute(alvo, digimon)
        print(alvo)
        print(digimon)
        print(lista)
        print("\n\n\n")
