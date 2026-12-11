# Zé Gotinha - A Caminho da UPA

Grupo:

    Carlos Henrique da Silva Cunha <chsc>
    Júlia Santos Xavier <jsx>
    Lívia Clarissa Gonçalves Alexandrino <lcga>
    Lucas Matheus do Carmo <lmc8>
    Vinicius Luiz da Fonseca Santos <vlfs2>


- Contextualização

    O movimento antivacina esteve na lista das dez ameaças globais à saúde, publicada pela Organização Mundial da Saúde (OMS) em 2019. Sendo assim uma ameaça social presente nos dias atuais, visto o crescimento de casos de doenças que antes estavam sob o controle global e, com isso, estão voltando a representar uma ameaça.

    No Brasil, a figura do Zé Gotinha, desde a sua criação na década de 80, teve um papel-chave na convocação da população brasileira para o compromisso com a vacinação. Contribuindo assim para o aumento das coberturas vacinais, que atingiram seu ápice entre os anos de 2000 e 2015.

    Contudo, a partir de 2016, inicia-se um processo de queda acentuada da cobertura, especialmente na imunização infantil: a taxa de cobertura da tríplice viral, por exemplo, que alcançava 96% das crianças em 2015, baixou para 84% em 2017, abrindo assim uma brecha para novas janelas infecciosas no país. 

    Nesse cenário, o jogo “Zé Gotinha - A Caminho da UPA” surge como uma forma lúdica de aproximar o usuário da temática da vacinação. 

- Descrição

    Consiste em um jogo de plataforma (runner) feito em Python com `pygame-ce`. Dividido em 3 níveis, nos quais o usuário tem como missão fazer o Zé Gotinha chegar com vida até a UPA e coletar o máximo de vacinas possível.

    Em cada nível o Zé gotinha possuí 5 vidas que são subtraídas à medida que o player colida com um bloco do cenário ou seja atingido por um vírus. Logo para chegar à UPA e passar de nível é necessário pular dos blocos que aparecem no meio do caminho, pular em cima das fileiras de blocos enquanto os vírus passam por baixo, coletar as vacinas que aparecem no caminho e jogar as vacinas para matar os vírus.

    No primeiro nível apenas o Coronavírus aparece como enemy, para matá-lo é necessário lançar uma vacina.

    No segundo nível aparece o Cononavírus e o Zika Vírus, para matá-lo é necessário lançar 2 vacinas.

    No terceiro nível aparece o Coronavírus, o Zika Vírus  e o Mosquito da dengue, para matá-lo é necessário lançar uma vacina.

    Independente do nível, caso as vidas do Zé gotinha sejam zeradas, o jogo volta para o nível 1. E, no final, é estabelecido um Ranking para mostrar quais usuários coletaram mais vacinas.

**Controles:** `ESPAÇO` pula, `X` joga vacina. Na tela inicial, digite seu nome e clique em **JOGAR**.


## Como rodar o jogo

Primeiro, instale as dependências do projeto:

```bash
pip install -r requirements.txt
```

Depois, execute o arquivo principal:

```bash
python main.py
```

## Arquitetura do projeto

O jogo é organizado em camadas, cada uma com sua devida função:

- **`main.py`**: ponto de entrada. Contém o loop principal e uma máquina de
  estados (`menu`, `level_intro`, `playing`, `level_won`, `game_over`,
  `finished`) que decide o que é atualizado e desenhado a cada frame.
- **`constants.py`**: configurações do jogo (tela, física, jogador, vírus,
  itens, fases e textos de introdução). Para mudar balanceamento ou
  conteúdo, só este arquivo precisa ser editado.
- **`classes/`**: os objetos e telas do jogo, cada uma em seu arquivo.
  - `GameObject` é a classe base (posição, tamanho, retângulo de colisão);
    `Player`, `Item` e os inimigos herdam dela.
  - `Level` é o núcleo do jogo: gera obstáculos, vírus e itens,
    atualiza o cenário e controla vitória e derrota.
  - `Menu`, `LevelIntro` e `Victory` são telas com a mesma interface:
    `handle_event(event)` e `draw(screen)`.
  - `Hud` desenha vidas, munição e tempo; `Text` desenha textos.
- **`utils/`**: funções de apoio sem estado do jogo, como carregar imagens,
  tocar sons e músicas, carregar quadros de vídeo e gravar o ranking.
- **`assets/`**: imagens, sons, músicas e vídeos.

### Fluxo do jogo

Menu → introdução da fase → fase → tela de vitória → próxima fase
(ou fim do jogo e ranking). Se o jogador perde, aparece o Game Over e ele
volta ao menu.

### Decisões de projeto

- **Dados separados da lógica**: fases, inimigos e itens são descritos em
  dicionários no `constants.py`, e as classes apenas leem esses dados.
- **Telas com interface comum**: novas telas seguem o padrão
  `handle_event` / `draw`, o que as torna fáceis de adicionar ao `main.py`.
- **Imagens são opcionais**: quando um arquivo de imagem não existe, o jogo
  desenha uma forma colorida no lugar, o que evita falha ao rodar o jogo caso a imagem não seja localizada.


## Tecnologias utilizadas

### Linguagem e biblioteca principal

| Tecnologia | Versão | Uso no projeto | Justificativa |
|---|---|---|---|
| Python | 3.13 | Linguagem de todo o jogo | Utilizada durante toda a disciplina e proposta para o desenvolvimento do projeto. |
| pygame-ce | 2.5.8 | Janela, loop do jogo, eventos, desenho, imagens, sons e música | Biblioteca indicada para o desenvolvimento do projeto, por ser consolidada para jogos 2D. |

### Biblioteca padrão do Python

| Módulo | Uso | Justificativa |
|---|---|---|
| `os` | Verificar se arquivos existem | Evita que o jogo quebre quando falta uma imagem. |
| `math` | Cálculos de animação e tempo | Simplifica a realização de operações matemáticas. |

### Ferramentas de desenvolvimento

| Ferramenta | Uso | Justificativa |
|---|---|---|
| Visual Studio Code | Editor e terminal integrado | Gratuito, com extensão Python, depurador e controle de versão integrados. |
| Git e GitHub | Versionamento, branches e Pull Requests | Permite que várias pessoas trabalhem em paralelo, com revisão antes de juntar o código na `main`. |

### Recursos do jogo (assets)

| Recurso | Formato | Justificativa |
|---|---|---|
| Imagens | PNG | Suporta transparência, necessária para sprites sobre o cenário. |
| Sons e músicas | WAV, OGG e MP3 | Efeitos sonoros e músicas do menu, das fases e das telas de vitória. |
| Animações de vitória | Sequência de imagens em `assets/videos/` | Evita depender de bibliotecas de vídeo; o jogo apenas troca os quadros no tempo. |


## Divisão do Trabalho

### Código
| Integrante | Responsabilidades |
|---|---|
| **Lívia Clarissa** (`lcga`) | Desenvolvimento da estrutura do código<br>Desenvolvimento do projeto piloto<br>Desenvolvimento do coletável (vacina)<br>Gerenciamento do código |
| **Carlos Henrique** (`chsc`) | Correção de bugs físicos<br>Adição do pause<br>Desenvolvimento dos coletáveis (coração e jaleco) |
| **Júlia Xavier** (`jsx`) | Desenvolvimento das páginas entre os níveis |
| **L. Matheus Carmo** (`lmc8`) | Implementação de atalhos  |
| **Vinicius Fonseca** (`vlfs2`) | Implementação dos sons no código |

### Design
| Integrante | Responsabilidades |
|---|---|
| **Júlia Xavier** (`jsx`) | Design do player, dos inimigos e dos itens |
| **L. Matheus Carmo** (`lmc8`) | Design do background e dos itens que envolvem o cenário |

### Áudio
| Integrante | Responsabilidades |
|---|---|
| **Vinicius Fonseca** (`vlfs2`) | Pesquisa dos sons<br>Organização dos sons<br>Implementação dos sons no código |

### Gestão e Documentação
| Integrante | Responsabilidades |
|---|---|
| **L. Matheus Carmo** (`lmc8`) | Criação do canal de comunicação principal (WhatsApp)<br>Gerenciamento do projeto<br>Organização dos slides |
| **Júlia Xavier** (`jsx`) | Criação do canal de comunicação secundário (Discord)<br>Organização da página do Trello do projeto em geral<br>Organização do README<br>Organização do relatório |
| **Carlos Henrique** (`chsc`) | Organização da página do Trello para tarefas específicas |


## Conceitos Apresentados Durante a Disciplina e Utilizados no Projeto

| Conceito | Exemplo (arquivo) | Justificativa |
|---|---|---|
| **Variáveis** | `total_score = 0`, `state = "menu"` e `level_number = 0` (`main.py`); `SCREEN_WIDTH = 960` (`constants.py`) | Guardam o estado atual do jogo (pontuação, tela ativa e fase) e as configurações fixas, que ficam todas em um só lugar para facilitar mudanças. |
| **Condicionais** | `if state == "menu": ... elif state == "playing": ...` (`main.py`); `if self.name.strip():` (`menu.py`) | Decidem o que o jogo faz a cada momento: qual tela atualizar e desenhar, e se o jogador pode começar. |
| **Loopings** | `while running:` e `for event in pygame.event.get():` (`main.py`); `for enemy in self.enemies[:]:` (`level.py`) | O loop principal mantém o jogo rodando a 60 quadros por segundo e lê os eventos; os `for` percorrem inimigos, itens e obstáculos para atualizá-los e checar colisões. |
| **Listas** | `VICTORY_VIDEOS = ["danca1", "danca2", "danca3"]` e `LEVELS = [...]` (`constants.py`); `self.enemies = []` (`level.py`) | Guardam grupos de elementos que mudam durante o jogo (inimigos, itens, projéteis) e sequências de dados, como as fases e os vídeos de vitória. |
| **Tuplas** | `WHITE = (255, 255, 255)` e `"gap": (220, 420)` (`constants.py`); `(1, pygame.Rect(...), SILVER)` (`menu.py`) | Representam valores que não mudam. |
| **Dicionários** | `ENEMY_KINDS`, `ITEM_KINDS` e `LEVELS` (`constants.py`); `entry["name"]` (`menu.py`) | Associam um nome aos seus dados (por exemplo, o vírus "zika" com cor, tamanho e vida). Assim, criar um novo vírus ou item é só adicionar uma entrada, sem mexer na lógica. |
| **Funções** | `main()` e `draw_message(screen, title, lines)` (`main.py`); `pick_item_kind()` (`level.py`) | Dividem o código em partes com uma única tarefa, são reaproveitáveis e mais fáceis de testar, como sortear o tipo de item ou desenhar a mensagem de Game Over. |


### Arquivos do jogo

```txt
assets/images/            sprites (Zé, vírus, itens, blocos, UPA, bandeira, chão, corações)
assets/images/backgrounds/  camadas dos cenários (entardecer, dia, noite)
assets/sounds/            efeitos sonoros (WAV/MP3) e voz do menu (OGG)
assets/music/             músicas do menu, das fases e das telas de vitória (WAV/OGG/MP3)
assets/videos/            quadros dos vídeos do Zé dançando (um por fase)
classes/player.py         Zé Gotinha (pulo, gravidade, plataformas)
classes/enemy.py          vírus (corona, zika, aedes)
classes/coin.py           itens coletáveis (vacina, seringa, gotinha)
classes/platform.py       blocos suspensos e bloco "?"
classes/obstacle.py       blocos no chão
classes/projectile.py     vacina arremessada
classes/goal.py           UPA 24h (fim da fase)
classes/levelintro.py     Páginas introdutórias de cada fase
classes/level.py          monta a fase, tempo e velocidade
classes/hud.py            barra de vida, vacinas e tempo
classes/menu.py           tela inicial: nome, botão JOGAR e pódio
classes/victory.py        tela de vitória: vídeo do Zé dançando + botão próxima fase
classes/popup.py          vacina que sobe do bloco "?"
classes/text.py           textos na tela
utils/ranking.py          salva e lê os recordes (ranking.json)
utils/collision.py        colisão
utils/helpers.py          carregar imagens, clamp
constants.py              valores do jogo (tempo da fase, velocidades, fases...)
main.py                   ponto de entrada e telas do jogo
```

---

## Estrutura do Projeto

```txt
python-game-template/
│
├── assets/
│   ├── images/
│   │   ├── player.png
│   │   ├── enemy.png
│   │   └── background.png
│   │
│   ├── sounds/
│   │   ├── jump.wav
│   │   └── collision.wav
│   │
│   └── music/
│       └── theme.mp3
│
├── classes/
│   ├── player.py
│   ├── coin.py
│   ├── text.py
│   ├── enemy.py
│   └── game_object.py
│
├── utils/
│   ├── helpers.py
│   └── collision.py
│
├── constants.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```


## Explicação da Estrutura

### `assets/`

A pasta `assets` guarda todos os arquivos externos usados no jogo, como imagens, efeitos sonoros e músicas.

Separar esses arquivos do código deixa o projeto mais limpo e facilita alterações futuras. Por exemplo, é possível trocar uma imagem ou música sem precisar modificar a lógica principal do jogo.

A pasta pode ser dividida em três partes principais:

#### `assets/images/`

Guarda as imagens usadas no jogo.

Exemplos:

```txt
player.png
enemy.png
background.png
button_start.png
```

Essa pasta pode conter imagens de personagens, inimigos, cenários, botões, telas de menu, itens e obstáculos.

#### `assets/sounds/`

Guarda efeitos sonoros curtos.

Exemplos:

```txt
jump.wav
collision.wav
game_over.wav
collect_item.wav
```

Essa pasta pode conter sons de pulo, colisão, dano, vitória, derrota ou coleta de itens.

#### `assets/music/`

Guarda músicas de fundo.

Exemplos:

```txt
theme.mp3
menu_music.mp3
level_music.mp3
```

Essa pasta pode conter músicas para o menu, fases, tela final ou momentos específicos do jogo.

---

### `classes/`

A pasta `classes` guarda os arquivos que representam os principais objetos do jogo.

Cada arquivo deve conter uma classe relacionada ao seu nome. Isso ajuda a separar responsabilidades e evita que diferentes partes do jogo fiquem misturadas no mesmo lugar.

Exemplos:

```txt
player.py
enemy.py
coin.py
text.py
game_object.py
```

Possíveis classes do jogo:

* jogador;
* inimigo;
* personagem;
* item;
* obstáculo;
* projétil;
* objeto genérico do jogo.

Exemplo de classe:

```python
class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def move(self):
        pass
```

A classe `Player`, por exemplo, pode concentrar informações e comportamentos relacionados ao jogador, como posição, velocidade, vida, movimentação e desenho na tela.

---

### `utils/`

A pasta `utils` guarda funções auxiliares do projeto.

Essas funções não pertencem diretamente a uma classe principal, mas ajudam em tarefas usadas em diferentes partes do jogo.

Exemplos:

```txt
helpers.py
collision.py
```

Possíveis usos da pasta `utils`:

* verificar colisões;
* carregar imagens;
* carregar sons;
* centralizar textos na tela;
* formatar pontuação;
* calcular distância entre objetos;
* reutilizar funções comuns.

Exemplo:

```python
def check_collision(object_a, object_b):
    return object_a.rect.colliderect(object_b.rect)
```

Separar funções auxiliares evita repetição de código e deixa os arquivos principais mais simples.

---

### `constants.py`

O arquivo `constants.py` guarda valores fixos usados em diferentes partes do projeto.

Exemplos:

```python
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

WINDOW_TITLE = "My Game"

IMAGES_PATH = "assets/images"
SOUNDS_PATH = "assets/sounds"
MUSIC_PATH = "assets/music"
```

Esse arquivo evita que números, textos e caminhos fiquem espalhados pelo código.

Por exemplo, em vez de repetir `800`, `600` ou `"assets/images"` em vários arquivos, esses valores ficam centralizados em um único lugar.

Isso facilita alterações futuras. Caso o tamanho da tela precise mudar, basta alterar em `constants.py`.

---

### `main.py`

O arquivo `main.py` é o ponto de entrada do projeto.

É por ele que o jogo começa a ser executado.

Normalmente, esse arquivo contém:

* inicialização do jogo;
* criação da janela;
* configuração inicial;
* loop principal;
* leitura de eventos;
* atualização dos objetos;
* desenho dos elementos na tela;
* encerramento do jogo.

Exemplo simples:

```python
def main():
    print("Game started!")


if __name__ == "__main__":
    main()
```

O `main.py` deve organizar o funcionamento geral do jogo, mas não deve concentrar toda a lógica do projeto.

Quando o código cresce, classes, funções auxiliares e constantes devem ser separadas em seus respectivos arquivos.

---

### `requirements.txt`

O arquivo `requirements.txt` lista as bibliotecas necessárias para executar o projeto.

Exemplo:

```txt
pygame
```

Para instalar as dependências, use:

```bash
pip install -r requirements.txt
```

Esse arquivo facilita a configuração do projeto em outro computador, pois todas as bibliotecas necessárias ficam registradas em um único lugar.

---

### `.gitignore`

O arquivo `.gitignore` informa ao Git quais arquivos e pastas não devem ser enviados para o repositório.

Exemplo:

```txt
__pycache__/
*.pyc
.venv/
.env
```

Isso evita enviar arquivos automáticos do Python, ambientes virtuais e configurações locais.

Arquivos como `__pycache__`, `.venv` e `.env` geralmente não devem ser versionados.

---

