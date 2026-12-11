
<p align="center">
  <img src="assets/images/menu.png" alt="Zé Gotinha - A Caminho da UPA" width="700">
</p>

<h1 align="center">Zé Gotinha - A Caminho da UPA</h1>

<p align="center">
  Jogo de plataforma 2D feito em Python com pygame-ce.
</p>

Grupo:

    Carlos Henrique da Silva Cunha <chsc>
    Júlia Santos Xavier <jsx>
    Lívia Clarissa Gonçalves Alexandrino <lcga>
    Lucas Matheus do Carmo <lmc8>
    Vinicius Luiz da Fonseca Santos <vlfs2>


## Contextualização

    O movimento antivacina esteve na lista das dez ameaças globais à saúde, publicada pela Organização Mundial da Saúde (OMS) em 2019. Sendo assim uma ameaça social presente nos dias atuais, visto o crescimento de casos de doenças que antes estavam sob o controle global e, com isso, estão voltando a representar uma ameaça.

    No Brasil, a figura do Zé Gotinha, desde a sua criação na década de 80, teve um papel-chave na convocação da população brasileira para o compromisso com a vacinação. Contribuindo assim para o aumento das coberturas vacinais, que atingiram seu ápice entre os anos de 2000 e 2015.

    Contudo, a partir de 2016, inicia-se um processo de queda acentuada da cobertura, especialmente na imunização infantil: a taxa de cobertura da tríplice viral, por exemplo, que alcançava 96% das crianças em 2015, baixou para 84% em 2017, abrindo assim uma brecha para novas janelas infecciosas no país. 

    Nesse cenário, o jogo “Zé Gotinha - A Caminho da UPA” surge como uma forma lúdica de aproximar o usuário da temática da vacinação. 

## Descrição

    Consiste em um jogo de plataforma (runner) feito em Python com `pygame-ce`. Dividido em 3 níveis, nos quais o usuário tem como missão fazer o Zé Gotinha chegar com vida até a UPA e coletar o máximo de vacinas e antibióticos possível.

    Em cada nível o Zé gotinha possuí 5 vidas que são subtraídas à medida que o player colida com um bloco do cenário ou seja atingido por um vírus. Logo para chegar à UPA e passar de nível é necessário pular dos blocos que aparecem no meio do caminho, pular em cima das fileiras de blocos enquanto os vírus passam por baixo, coletar as vacinas (seringas) e os antibióticos (frascos verdes, que também saem dos blocos "?") que aparecem no caminho e jogar as vacinas para matar os vírus.

    No primeiro nível apenas o Coronavírus aparece como enemy, para matá-lo é necessário lançar uma vacina.

    No segundo nível aparece o Cononavírus e o Zika Vírus, para matá-lo é necessário lançar 2 vacinas.

    No terceiro nível aparece o Coronavírus, o Zika Vírus  e o Mosquito da dengue, para matá-lo é necessário lançar uma vacina.

    Independente do nível, caso as vidas do Zé gotinha sejam zeradas, o jogo volta para o nível 1. E, no final, o pódio mostra os 3 jogadores que coletaram mais vacinas (no empate, quem tem mais antibióticos), com quantas vacinas e antibióticos cada um pegou.

**Controles:** `ESPAÇO` pula, `X` joga vacina. Na tela inicial, digite seu nome e clique em **JOGAR**.

## Galeria

| Menu | Fase 1 |
|:---:|:---:|
| ![Menu inicial](assets/images/menu.png) | ![Fase 1: Dia](assets/images/fase_01.png) |

| Fase 2 | Fase 3 |
|:---:|:---:|
| ![Fase 2: Entardecer](assets/images/fase_02.png) | ![Fase 3: Noite](assets/images/fase_03.png) |


## Como rodar o jogo

Primeiro, instale as dependências do projeto:

```bash
pip install -r requirements.txt
```

Depois, execute o arquivo principal:

```bash
python main.py
```

## 1. Arquitetura do projeto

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
    `handle_event(event)` e `draw(screen)`. `LevelIntro` e `Victory` usam
    o mesmo visual da tela inicial, desenhado em `utils/ui.py`.
  - `Hud` desenha vidas, munição e tempo; `Text` desenha textos.
- **`utils/`**: funções de apoio sem estado do jogo, como carregar imagens,
  tocar sons e músicas, carregar quadros de vídeo, gravar o ranking e
  desenhar os elementos visuais das telas.
- **`assets/`**: imagens, sons, músicas e vídeos.

### Estrutura do Projeto

```
zegotinha/
├── assets/
│   ├── images/
│   │   ├── backgrounds/        # fundos das fases (dia, entardecer e noite)
│   │   ├── referencias/        # imagens de referência do visual do jogo
│   │   └── ...                 # sprites: jogador, inimigos, itens, blocos, HUD
│   ├── music/                  # músicas do menu, das fases e das danças
│   ├── sounds/                 # efeitos sonoros (pulo, coleta, dano, game over)
│   └── videos/
│       ├── danca1/             # sequência de quadros (.jpg) da animação 1
│       ├── danca2/             # sequência de quadros (.jpg) da animação 2
│       └── danca3/             # sequência de quadros (.jpg) da animação 3
├── classes/
│   ├── coin.py                 # coletáveis
│   ├── enemy.py                # inimigos
│   ├── game_object.py          # classe base dos objetos do jogo
│   ├── goal.py                 # objetivo/bandeira de fim de fase
│   ├── hud.py                  # interface (vidas, pontuação)
│   ├── level.py                # lógica das fases
│   ├── levelintro.py           # telas exibidas antes dos níveis
│   ├── menu.py                 # menu principal
│   ├── obstacle.py             # obstáculos
│   ├── platform.py             # plataformas
│   ├── player.py               # jogador (Zé Gotinha)
│   ├── popup.py                # janelas e avisos
│   ├── projectile.py           # projéteis
│   ├── text.py                 # renderização de textos
│   └── victory.py              # tela de vitória
├── utils/
│   ├── collision.py            # detecção de colisões
│   ├── helpers.py              # funções auxiliares
│   ├── ranking.py              # pódio (3 primeiros) salvo em ranking.txt
│   └── ui.py                   # visual comum das telas (emblema, madeira, botões)
├── constants.py                # constantes e configurações do jogo
├── main.py                     # arquivo principal (inicia o jogo)
├── requirements.txt            # dependências (pygame-ce)
├── .gitignore
└── README.md
```

### Fluxo do jogo

Menu → introdução da fase → fase → tela de vitória → próxima fase
(ou fim do jogo e ranking). Se o jogador perde, aparece a tela de Fim de Jogo e ele
volta ao menu.

### Decisões de projeto

- **Dados separados da lógica**: fases, inimigos e itens são descritos em
  dicionários no `constants.py`, e as classes apenas leem esses dados.
- **Telas com interface comum**: novas telas seguem o padrão
  `handle_event` / `draw`, o que as torna fáceis de adicionar ao `main.py`.
- **Imagens são opcionais**: quando um arquivo de imagem não existe, o jogo
  desenha uma forma colorida no lugar, o que evita falha ao rodar o jogo caso a imagem não seja localizada.


## 2. Tecnologias utilizadas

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


## 3. Divisão do Trabalho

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


## 4. Conceitos Apresentados Durante a Disciplina e Utilizados no Projeto

| Conceito | Exemplo (arquivo) | Justificativa |
|---|---|---|
| **Variáveis** | `total_vaccines = 0`, `state = "menu"` e `level_number = 0` (`main.py`); `SCREEN_WIDTH = 960` (`constants.py`) | Guardam o estado atual do jogo (pontuação, tela ativa e fase) e as configurações fixas, que ficam todas em um só lugar para facilitar mudanças. |
| **Condicionais** | `if state == "menu": ... elif state == "playing": ...` (`main.py`); `if self.name.strip():` (`menu.py`) | Decidem o que o jogo faz a cada momento: qual tela atualizar e desenhar, e se o jogador pode começar. |
| **Loopings** | `while running:` e `for event in pygame.event.get():` (`main.py`); `for enemy in self.enemies[:]:` (`level.py`) | O loop principal mantém o jogo rodando a 60 quadros por segundo e lê os eventos; os `for` percorrem inimigos, itens e obstáculos para atualizá-los e checar colisões. |
| **Listas** | `VICTORY_VIDEOS = ["danca1", "danca2", "danca3"]` e `LEVELS = [...]` (`constants.py`); `self.enemies = []` (`level.py`) | Guardam grupos de elementos que mudam durante o jogo (inimigos, itens, projéteis) e sequências de dados, como as fases e os vídeos de vitória. |
| **Tuplas** | `WHITE = (255, 255, 255)` e `"gap": (220, 420)` (`constants.py`); `1: (0.625, 0.694)` (posição do 2º lugar, `menu.py`) | Representam valores que não mudam. |
| **Dicionários** | `ENEMY_KINDS`, `ITEM_KINDS` e `LEVELS` (`constants.py`); `entry["name"]` (`menu.py`) | Associam um nome aos seus dados (por exemplo, o vírus "zika" com cor, tamanho e vida). Assim, criar um novo vírus ou item é só adicionar uma entrada, sem mexer na lógica. |
| **Funções** | `main()` e `draw_message(screen, title, lines)` (`main.py`); `pick_item_kind()` (`level.py`) | Dividem o código em partes com uma única tarefa, são reaproveitáveis e mais fáceis de testar, como sortear o tipo de item ou desenhar a mensagem de Fim de Jogo. |


## 5. Desafios, Erros e Lições Aprendidas

### Qual foi o maior erro cometido durante o projeto? Como vocês lidaram com ele?

O maior erro foi avançar rapidamente com o projeto e demorar para definir de fato os três coletáveis distintos. Por muito tempo tivemos apenas um coletável, que se apresentava de formas diferentes, mas realizava a mesma função. Só depois tivemos a ideia de atribuir funções diferentes a mais dois coletáveis, cumprindo assim o requisito de três coletáveis com funções distintas.

### Qual foi o maior desafio enfrentado durante o projeto? Como vocês lidaram com ele?

O maior desafio foram os conflitos ao realizar o merge de algumas Pull Requests, ou seja, conflitos ao integrar modificações no código-fonte. Isso atrasou a implementação de algumas funcionalidades. Sempre que acontecia, buscávamos identificar a causa do conflito e resolvê-lo para dar andamento às demandas do projeto.

### Quais as lições aprendidas durante o projeto?

| Habilidade Técnica | Habilidade Social |
|---|---|
| Git e GitHub em um projeto em equipe | Colaboração |
| Biblioteca pygame-ce | Comunicação |
| Gerenciamento de projeto pelo Trello | Resolução de problemas |
| Uso de Python em um projeto mais robusto | Adaptabilidade |

