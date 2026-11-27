# litoraltech-2026
DOCUMENTAÇÃO TÉCNICA - DIGIMON WORDLE
=====================================

1. IDENTIFICAÇÃO DO PROJETO
---------------------------

Nome do projeto: Digimon Wordle
Tecnologia principal: Python
Tipo de aplicação: Aplicação desktop com interface gráfica
Arquitetura: Aplicação modular baseada em interface, acesso a dados e regras de negócio
Base de dados: SQLite


2. OBJETIVO TÉCNICO
-------------------

O projeto consiste em uma aplicação desktop desenvolvida em Python. A aplicação utiliza uma
interface gráfica para interação com o usuário, um banco de dados SQLite para armazenamento
dos registros dos Digimon e módulos Python separados para acesso aos dados e para a lógica
das comparações realizadas durante o jogo.

A solução foi organizada em módulos com responsabilidades distintas:

- Inicialização da aplicação;
- Construção e controle da interface gráfica;
- Persistência e consulta dos dados;
- Comparação dos atributos escolhidos pelo usuário;
- Disponibilização dos dados por meio de arquivo CSV.


3. TECNOLOGIAS E BIBLIOTECAS UTILIZADAS
---------------------------------------

Python
Linguagem de programação utilizada no desenvolvimento de toda a solução, incluindo interface,
processamento de dados, regras de negócio e persistência.

Tkinter
Biblioteca padrão do Python utilizada na construção da interface gráfica. É responsável pelos
widgets da aplicação, como janela principal, frames, labels, campos de entrada e botões.

Pillow (PIL)
Biblioteca utilizada para processamento e apresentação das imagens dos Digimon. Suas funções
de Image e ImageTk permitem abrir arquivos JPEG, converter imagens, redimensioná-las e
apresentá-las em componentes do Tkinter.

SQLite
Sistema de gerenciamento de banco de dados relacional embarcado. O arquivo digimon.db
armazena os registros utilizados pela aplicação sem necessidade de servidor externo.

SQLite3
Módulo padrão do Python utilizado para estabelecer a conexão com o banco SQLite, criar a
tabela de dados, executar consultas e realizar operações de inserção, atualização e exclusão.

CSV
Formato de dados empregado no arquivo base_dados_digimon.csv para manter, organizar e
importar os registros dos Digimon. O arquivo pode ser processado pelo módulo csv da
biblioteca padrão do Python.

Módulos padrão do Python:
- random: seleção aleatória do Digimon alvo e suporte a testes da lógica.
- re: remoção e tratamento de caracteres especiais utilizados na localização das imagens.
- pathlib: construção segura e independente do sistema operacional dos caminhos de arquivos.
- sqlite3: acesso e manipulação do banco de dados.
- csv: leitura e processamento do arquivo base_dados_digimon.csv.


4. ESTRUTURA DA SOLUÇÃO
-----------------------

app.py
------

Responsável por iniciar a aplicação por meio da instância da classe Janela, pertencente ao
módulo interface. Ao ser executado diretamente, cria a janela principal e inicia o ciclo de
eventos do Tkinter.

Este arquivo atua como ponto de entrada do programa. Portanto, permanece deliberadamente
conciso e delega a construção da interface e o comportamento da aplicação aos módulos
correspondentes.


interface.py
------------

Responsável pela criação e pelo controle da interface gráfica da aplicação.

Principais responsabilidades:

- Definir a classe Janela, baseada na classe Tk do Tkinter;
- Configurar título, tamanho e apresentação da janela principal;
- Inicializar o acesso ao banco por meio da classe DigimonDAO;
- Selecionar aleatoriamente o Digimon alvo da partida;
- Criar os campos de entrada, os botões e a grade de tentativas;
- Localizar e carregar as imagens correspondentes aos Digimon;
- Aplicar cores aos resultados conforme os atributos comparados;
- Controlar o número máximo de tentativas;
- Identificar vitória ou encerramento da partida;
- Reiniciar o estado da aplicação para uma nova partida;
- Exibir mensagens de aviso ao usuário;
- Delegar as comparações de atributos ao módulo logicawordle.

A interface utiliza imagens armazenadas em uma pasta denominada imgs. O nome recebido da
base é normalizado para localizar o arquivo correspondente, removendo caracteres inválidos
em nomes de arquivos e ajustando os espaços. Imagens ausentes são substituídas por áreas
com cores padrão.

O histórico da partida é representado por dez linhas. Cada linha contém uma miniatura do
Digimon informado pelo usuário e quatro atributos exibidos em células: atributo, nível,
tipo e cor.


digimon_dao.py
--------------

Responsável pelo acesso aos dados dos Digimon armazenados no banco SQLite.

A classe DigimonDAO concentra as operações relacionadas à tabela digimon, incluindo:

- Criação da tabela caso ela ainda não exista;
- Inserção de novos registros;
- Listagem de todos os Digimon;
- Consulta de um Digimon pelo identificador;
- Consulta de um Digimon pelo nome;
- Atualização de registros existentes;
- Exclusão de registros.

A tabela possui os seguintes campos:

- id: identificador inteiro e chave primária;
- nome: nome do Digimon;
- atributo: atributo do registro;
- nível: estágio evolutivo;
- tipo: classificação do Digimon;
- cor: cor ou conjunto de cores associadas ao Digimon.

Cada operação abre e fecha a conexão SQLite separadamente. Os parâmetros das consultas são
substituídos por marcadores ?, reduzindo o risco de erros e evitando a composição manual
direta de comandos SQL com valores fornecidos pelo usuário.


logicawordle.py
---------------

Responsável pelas regras de comparação utilizadas pela aplicação.

Principais funções:

- verificar_chute(digimon_alvo, digimon_chute):
  Compara o Digimon informado pelo usuário com o Digimon selecionado como alvo.

- comparar_nivel(nivel_alvo, nivel_chute):
  Compara a posição evolutiva dos dois registros e informa se o nível alvo é superior ou
  inferior ao nível chutado.

- parsear_cores(texto_cores):
  Converte uma cadeia de cores separadas por vírgula em um conjunto de valores normalizados,
  permitindo comparações parciais e completas.

A comparação considera atributo, nível e tipo como correspondências exatas. As cores são
tratadas por meio de conjuntos, possibilitando correspondência total ou parcial.

Os resultados seguem três estados visuais:

- Verde: correspondência exata;
- Amarelo: correspondência parcial;
- Vermelho: ausência de correspondência.

O módulo também disponibiliza uma rotina de teste em modo console, executada apenas quando
logicawordle.py é iniciado diretamente.


base_dados_digimon.csv
----------------------

Arquivo de dados contendo a origem dos registros dos Digimon utilizados pela aplicação.

Estrutura das colunas:

- ID;
- NOME;
- ATRIBUTO;
- NÍVEL;
- TIPO;
- COR.

O arquivo contém 476 registros e os mesmos dados são utilizados para compor o banco SQLite
digimon.db por meio do utilitário de importação gerardb.py. Os nomes armazenados no banco
são padronizados em letras minúsculas e sem espaços para facilitar as consultas realizadas
a partir da interface.


5. FLUXO PRINCIPAL DA APLICAÇÃO
-------------------------------

1. app.py cria uma instância da interface principal.
2. interface.py inicia o Tkinter e a janela da aplicação.
3. DigimonDAO cria a tabela SQLite caso necessário.
4. Um identificador aleatório entre 1 e 476 é utilizado para selecionar o Digimon alvo.
5. O usuário informa o nome de um Digimon no campo de entrada.
6. interface.py consulta o registro por meio de digimon_dao.py.
7. logicawordle.py compara o chute com o Digimon alvo.
8. Interface e histórico são atualizados com os atributos, imagens e cores correspondentes.
9. A partida termina por acerto ou pelo alcance do limite de dez tentativas.
10. A partida pode ser reiniciada pelo botão correspondente.


6. ESQUEMA DO BANCO DE DADOS
----------------------------

Arquivo: digimon.db
Tabela: digimon

id       INTEGER - chave primária
nome     TEXT
atributo TEXT
nível    TEXT
tipo     TEXT
cor      TEXT


7. FUNCIONALIDADES DO PROGRAMA
------------------------------

O Projeto em Python Digimon Wordle tem como objetivo simular o jogo "Wordle" ou "Termo",
utilizando-se de uma comparação entre Digimons ao invés de palavras.
O banco de dados consiste dos meus digimons presentes no jogo de 2025 Digimon Story Time Stranger,
e sua primeira leva de DLCs, contendo um total de 476 Digimons diferentes.
O obejtivo do jogador é descobrir quem foi o Digimon sorteado em um máximo de 10 tentativas;
a cada tentativa o jogador poderá verificar quais características o seu Chute tem em comum
com o digimon sorteado, tais como Atributo, Nível, Tipo e Cor; quando o campo ficar com fundo
Verde, significa que o digimon alvo e o digimon chute compartilham está mesma característica,
quando a cor for Vermelha indica que eles não compartilham a característica e em caso de Amarelo,
implica que o Digimon alvo tem parte da característica, porém não possuí ela como um todo.
Sempre que desejado o jogador pode reiniciar o jogo, trocando também o Digimon Alvo.
Ao fim da partida, seja uma vitória ou derrota, será mostrado do jogador a resposta correta.

Baseado no site: https://digi-dle.com



8. INSTALAÇÃO
------------------------------
Para executar este projeto é necessário baixar todos os arquivos deste repositório, com exceção do README.md,
coloque todos dentro da mesma pasta e configure seu ambiente Python, será necessário instalar a Biblioteca
PILLOW no ambiente Python, assim como o SQLite3 em seu máquina; em seguida extrai a pasta imgs do arquivo .zip;
mantenha todos os arquivos na mesma pasta e execute somente o app.py no seu ambiente Python e com
um compilador/interpretador a sua escolha.



9. CONSIDERAÇÕES DE MANUTENÇÃO
------------------------------

As responsabilidades da aplicação devem permanecer separadas entre apresentação, persistência
e regras de negócio. Alterações visuais devem ser concentradas em interface.py, alterações
das consultas em digimon_dao.py e alterações das comparações em logicawordle.py.

Os nomes das imagens devem utilizar a mesma padronização aplicada aos nomes dos Digimon.
Novos registros devem manter a estrutura definida no arquivo base_dados_digimon.csv e na
tabela digimon do banco SQLite.
