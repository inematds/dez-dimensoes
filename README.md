# Dez Dimensões: a escada das 11 perguntas

[![As 10 dimensões: física de verdade × metáfora para decidir](guia/assets/banner.jpg)](https://inematds.github.io/dez-dimensoes/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você quer olhar uma decisão importante por todos os lados antes de agir, e quer saber o que é verdade no vídeo das 10 dimensões que circula nas redes. Este kit gratuito faz duas coisas. Primeiro, separa a física da história: **de 0 a 4 dimensões, o vídeo conta física medida** (o tempo mais lento com velocidade ou gravidade é medido, por exemplo no GPS); **de 5 a 10, conta uma narrativa**: a física fala em 10 ou 11 dimensões na teoria das cordas, sem confirmação, e nada ali é "universos paralelos" ou "colapso num ponto". Depois, transforma a escada numa **ferramenta de pensamento**: 11 perguntas, do fato ao próximo passo, para pensar um emprego, uma compra ou a volta aos estudos. É metáfora, dita em voz alta. Para usar, basta ler; para gravar a sua análise, um computador com Python 3.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/dez-dimensoes/guia/**

## Para começar, cole este pedido na sua IA (Claude Code ou Codex)

```
Leia o repositório https://github.com/inematds/dez-dimensoes (o README, o fisica.md, o metodo.md e a pasta kit). Me explique em linguagem simples, em 5 linhas, o que no vídeo das 10 dimensões é física medida e o que é metáfora. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Depois, pergunte qual decisão eu quero analisar e me faça as 11 perguntas da escada, uma por vez, com a dica de cada uma, esperando a minha resposta. No fim, grave a análise com o programa do kit, usando as minhas 11 respostas, e me mostre o resumo e o próximo passo. Não decida por mim e não invente respostas.
```

**Quer só entender, sem instalar?** Leia [`fisica.md`](fisica.md) (o vídeo × a ciência), [`metodo.md`](metodo.md) (as 11 perguntas, dá para responder no papel) e um [exemplo pronto](exemplos/mudar-de-emprego.md).

**Onde baixar?** Não há instalador: é um programa pequeno em Python. O repositório é https://github.com/inematds/dez-dimensoes.

## Conteúdo
- [`fisica.md`](fisica.md): o que o vídeo diz × o que a ciência diz, com o status de cada ponto (medido, teoria sem confirmação, metáfora).
- [`metodo.md`](metodo.md): a escada das 11 perguntas e as regras de uso (em inglês: [`metodo.en.md`](metodo.en.md); em espanhol: [`metodo.es.md`](metodo.es.md)).
- [`kit/dimensoes.py`](kit/dimensoes.py) e [`kit/perguntas.json`](kit/perguntas.json): o programa que pergunta e grava a análise.
- [`exemplos/`](exemplos/): 3 usos na vida, com **casos fictícios** (mudar de emprego, comprar um carro, retomar os estudos), gravados pelo kit.
- [`pesquisa.md`](pesquisa.md): as fontes, marcadas com [lido] ou [resumo de busca].
- [`guia/`](guia/): o guia em PT, EN e ES (GitHub Pages).

O vídeo das 10 dimensões é de terceiro e foi só o ponto de partida: este repositório não reproduz imagem, áudio nem texto dele.

---

## Instalação técnica

Só Python 3 (testado com 3.12 no Linux, em 15/12/2026). Sem dependências, sem internet, sem API.

```
git clone https://github.com/inematds/dez-dimensoes && cd dez-dimensoes
python3 kit/dimensoes.py --perguntas                          # lista as 11 perguntas
python3 kit/dimensoes.py "mudar de emprego"                   # pergunta uma a uma e grava saida/mudar-de-emprego.md
python3 kit/dimensoes.py "mudar de emprego" --respostas r.json   # sem perguntar: r.json = lista JSON com 11 textos
python3 -I -m unittest discover -s tests                      # 9 testes
```

- Saída: `saida/<tema>.md` (a pasta `saida/` não vai para o git). Código de saída 1 quando a pergunta 10 (o próximo passo) fica em branco; 2 para erro de uso.
- Os exemplos de `exemplos/` foram gerados com `--respostas exemplos/_respostas/<caso>.json --saida exemplos`.

**O que os 9 testes cobrem:** são 11 perguntas, de 0 a 10; o aviso diz que não é física; a análise completa sai com fato e próximo passo; resposta em branco aparece como "(em branco)" e é listada; sem próximo passo há aviso; número errado de respostas é recusado; o nome do arquivo tira acentos e símbolos; a linha de comando grava o arquivo sem perguntar; sem próximo passo a linha de comando sai com código 1.

## O processo, do início ao fim

1. 🧠 **Fonte**: vídeo de terceiro baixado e transcrito pelo inemavox, só para estudo local (fora do repositório). Feito.
2. 🤖 **Pesquisa**: física estabelecida × especulação, com fontes (`pesquisa.md`, `fisica.md`). Feito.
3. 🧠 **Método e kit**: `metodo.md`, `kit/dimensoes.py`; testes com `python3 -I -m unittest discover -s tests` (9 testes). Feito.
4. 🤖 **Exemplos**: 3 análises fictícias geradas pelo kit em `exemplos/`. Feito.
5. 🤖 **Imagens do guia**: banners (`gerar-banner.sh` da skill `projetos-landing-guia`), capa (`capa-inema --gerador codex`) e fotos dos perfis, todas pelo Codex `image_gen` da assinatura. Feito.
6. 🧠 **Guia PT/EN/ES**: `novo-guia.py dez-dimensoes --monta` e `--idiomas` (tradução pelo `inema-traduz`); conferência com `pronto-para-revisar.py ~/projetos/dez-dimensoes`. Feito.
7. 🤖 **Revisor independente**: `claude -p` com o modelo de `~/.claude/runbooks/revisor-independente.md`; nota em `revisor-nota.py`. Feito.
8. ⚙️ **Publicação**: repositório público `inematds/dez-dimensoes`, GitHub Pages pelo Actions (`.github/workflows/pages.yml`), a cada push na `main`. Feito em 15/12/2026.
9. 🤖 **Vídeo explicativo**: `/explicavideo` no inemaccbot; quando sair, o embed entra na seção de vídeo do guia (3 idiomas) e aqui. A fazer.
10. 🧠 **Portal e Telegram**: card no inema.club (`atualiza-portal`) e tópico no Telegram, com o OK do Nei. A fazer.

## Limites

Ferramenta de pensamento, não de decisão: decisão grave (saúde, dinheiro grande, segurança) pede um profissional. Os exemplos são fictícios. A pesquisa não leu Scientific American, Physics World nem Brian Greene, e algumas fontes são a Wikipédia.

Visões: Roadmap (`fisica.md` e `metodo.md`) · Kit (este repositório) · Playbook: não há (o kit é um programa de 100 linhas; o README basta).

---

Feito pelo [INEMA.CLUB](https://inema.club). Grátis e aberto.
