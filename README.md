# As 10 dimensões

Um kit para usar a ideia das "10 dimensões" do vídeo como ferramenta de pensar decisões da vida, separando o que é física do que é metáfora.

## O que é

O ponto de partida foi um vídeo popular (de terceiro) que explica o universo "do zero ao 10": ponto, linha, plano, volume, tempo e, depois, universos paralelos, multiverso e um colapso final. A pesquisa deste projeto mostra que **de 0 a 4 dimensões é física estabelecida** (o tempo mais lento com velocidade ou gravidade é medido, por exemplo no GPS), enquanto **de 5 a 10 é narrativa**: a física real fala em 10 ou 11 dimensões na teoria das cordas, mas sem confirmação, e nada ali é "universos paralelos" ou "colapso num ponto". O projeto então faz duas coisas: (1) **explica essa diferença** com fonte, e (2) transforma a escada numa **ferramenta de pensamento**, com 11 perguntas que ajudam a analisar uma decisão: mudar de emprego, comprar um carro, retomar os estudos. É metáfora, dita em voz alta.

## Conteúdo
- [`fisica.md`](fisica.md): o que o vídeo diz × o que a ciência diz, com o status de cada ponto.
- [`metodo.md`](metodo.md): a escada das 11 perguntas e as regras de uso.
- [`kit/dimensoes.py`](kit/dimensoes.py) e [`kit/perguntas.json`](kit/perguntas.json): o kit que pergunta e grava a análise.
- [`exemplos/`](exemplos/): 3 usos na vida (feitos pelo kit, com pessoa fictícia).
- [`pesquisa.md`](pesquisa.md): fontes com [lido] ou [resumo de busca].
- [`videos.md`](videos.md): o vídeo explicativo (lives11) e onde publicar.
- `fonte/`: transcrição e quadros do vídeo de terceiro.

## O processo, do início ao fim

1. 🧠 **Fonte**: vídeo do Facebook baixado e transcrito pelo inemavox (`fonte/`). Feito.
2. 🤖 **Pesquisa**: física estabelecida × especulação, com fontes (`pesquisa.md`, `fisica.md`). Feito.
3. 🧠 **Método e kit**: `metodo.md`, `kit/dimensoes.py`; testes com `python3 -I -m unittest discover -s tests` (9 testes). Feito.
4. 🤖 **Exemplos**: 3 análises geradas pelo kit em `exemplos/`. Feito.
5. 🤖 **Vídeo explicativo**: `/explicavideo` no inemaccbot, canal lives11 (`videos.md`). A fazer.
6. 🧠 **Guia e portal**: guia pelo padrão v2 e card no inema.club (`atualiza-portal`); Telegram INEMA.VIBE (`postar-telegram`). A fazer, com o repo publicado.

## Instalação técnica
Só Python 3. Sem dependências, sem internet, sem API.

```
python3 kit/dimensoes.py "mudar de emprego"        # pergunta uma a uma e grava saida/mudar-de-emprego.md
python3 kit/dimensoes.py --perguntas               # lista as 11 perguntas
python3 -I -m unittest discover -s tests           # 9 testes
```

## Limites
Ferramenta de pensamento, não de decisão: decisão grave (saúde, dinheiro grande, segurança) pede um profissional. Os exemplos são ilustrativos. A pesquisa não leu Scientific American, Physics World nem Brian Greene, e algumas fontes são a Wikipédia.

Visões: Roadmap (`metodo.md` e `fisica.md`) · Playbook (o kit é o passo a passo) · Kit (este repo).
