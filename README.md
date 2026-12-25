# Dez Dimensões: o vídeo, uma por uma, certo ou errado

[![As 10 dimensões: o vídeo, uma por uma, certo ou errado](guia/assets/banner.jpg)](https://inematds.github.io/dez-dimensoes/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O vídeo das 10 dimensões que circula nas redes diz 10 e conta 11: vai do 0 ao 10. Este guia gratuito mostra as 11, uma por uma, com uma animação e o selo ao lado: certo ou errado. Do 0 ao 4, o vídeo acerta (geometria e física medida, como o tempo mais lento no GPS); do 5 ao 10, conta uma história que a ciência não confirma. Embaixo, cada erro é explicado, com fonte. É para quem viu o vídeo e quer saber o que é verdade. Não precisa saber física nem instalar nada: é só ler.

## 📖 Guia

**https://inematds.github.io/dez-dimensoes/guia/**

## Ficou dúvida? Cole este pedido na sua IA (ChatGPT, Claude ou Gemini)

```
Leia o arquivo https://github.com/inematds/dez-dimensoes/blob/main/fisica.md . Ele compara o que um vídeo popular diz sobre as dimensões, do 0 ao 10, com o que a ciência diz. Vou te dizer qual dimensão ficou estranha para mim. Explique em linguagem simples, em até 8 linhas, e diga se aquilo foi medido, se é teoria sem confirmação ou se é invenção do vídeo, e de onde vem a informação. Se você não souber ou não conseguir abrir o arquivo, diga isso; não invente.
```

**Onde baixar?** Não há nada para instalar: é texto. O repositório é https://github.com/inematds/dez-dimensoes.

## Conteúdo
- [`fisica.md`](fisica.md): as 11 dimensões do vídeo, uma por uma: o que ele diz, o selo (certo ou errado) e o que a ciência diz; depois, os 4 erros explicados.
- [`pesquisa.md`](pesquisa.md): as fontes, marcadas com [lido] ou [resumo de busca].
- [`guia/`](guia/): o guia em PT, EN e ES (GitHub Pages), com uma animação por dimensão.

O vídeo das 10 dimensões é de terceiro e foi só o ponto de partida: este repositório não reproduz imagem, áudio nem texto dele.

---

## Como foi feito

Sem programa nem dependências: o projeto é texto (`fisica.md`, `pesquisa.md`) e uma página HTML estática (`guia/`). As animações são CSS e um laço `requestAnimationFrame` dentro da própria página, sem biblioteca. As imagens (banners, foto do topo e fotos dos perfis) vieram do Codex `image_gen` pela assinatura.

Conferir a página localmente: abra `guia/index.html` no navegador. Conferência automática do padrão INEMA: `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py ~/projetos/dez-dimensoes`.

## Quanto custa

Ler não custa nada: o guia, a tabela e as fontes são gratuitos, sem conta e sem instalar nada. A IA é opcional: se quiser tirar dúvidas, você cola o pedido na IA de conversa que já usa, e isso conta no limite do seu plano. O kit não cobra por uso.

- **🧠 IA:** Só se você quiser: explica, em até 8 linhas, a dimensão que ficou estranha. Cada pergunta conta no limite do plano da sua IA.
- **⚙️ Programa, sem IA:** O guia e as animações rodam no seu navegador. A tabela e as fontes são texto aberto. Nada disso gasta IA.

## O que vem no kit

Este kit serve para você checar, uma por uma, as 11 dimensões do vídeo das "10 dimensões" e separar o que foi medido, o que é teoria sem prova e o que é invenção. Para isso, você recebe:

**As peças principais**

- **[Pedido pronto para a sua IA](README.md)**: pede à IA que explique, em até 8 linhas, a dimensão que você não entendeu e diga se é medida, teoria ou invenção.
- **[Tabela das 11 dimensões](fisica.md)**: mostra, do 0 ao 10, o que o vídeo diz, o selo de certo ou errado e o que a ciência diz.
- **[Os 4 erros explicados](fisica.md)**: explica por que o vídeo erra na conta, no sentido da palavra dimensão, no tempo e no multiverso.

**O que vem junto**

- **[Pesquisa com as fontes](pesquisa.md)**: reúne os links consultados e marca o que foi lido e o que veio só do resumo da busca.
- **[Comparação dos universos paralelos](pesquisa.md)**: compara três ideias de muitos universos: o que cada uma afirma e em que pé está na ciência.

## O processo, do início ao fim

1. 🧠 **Fonte**: vídeo de terceiro baixado e transcrito pelo inemavox, só para estudo local (fora do repositório). Feito.
2. 🤖 **Pesquisa**: física estabelecida × especulação, com fontes (`pesquisa.md`). Feito.
3. 🧠 **Foco** (16/12/2026): explicar as 11 dimensões do vídeo, uma por uma, com certo ou errado e o porquê de cada erro. A escada de decisão da versão de 15/12 saiu; o kit de validação de informações vira um projeto à parte. Registro em `~/projetos/output/dez-dimensoes-guia/FOCO.md`.
4. 🤖 **Tabela**: `fisica.md` com as 11 e os 4 erros. Feito.
5. 🤖 **Imagens**: banners (`gerar-banner.sh` da skill `projetos-landing-guia`) e foto do topo pelo Codex `image_gen`. Feito.
6. 🧠 **Guia PT/EN/ES**: `novo-guia.py dez-dimensoes --monta` e `--idiomas` (tradução pelo `inema-traduz`); conferência com `pronto-para-revisar.py ~/projetos/dez-dimensoes`. Feito.
7. 🤖 **Revisor independente**: agente novo com o modelo de `~/.claude/runbooks/revisor-independente.md` e o pedido do Nei entre aspas; nota em `revisor-nota.py`. Feito.
8. ⚙️ **Publicação**: repositório público `inematds/dez-dimensoes`, GitHub Pages pelo Actions (`.github/workflows/pages.yml`), a cada push na `main`.
9. 🤖 **Vídeo explicativo**: `/explicavideo` no inemaccbot; quando sair, entra na seção de vídeo do guia. A fazer.
10. 🧠 **Portal e Telegram**: card no inema.club (`atualiza-portal`) e tópico no Telegram, com o OK do Nei. A fazer.

## Limites

A pesquisa não leu Scientific American, Physics World nem Brian Greene, e algumas fontes são a Wikipédia. "Sem confirmação" não quer dizer "falso": a teoria das cordas e a de Kaluza-Klein são ideias sérias, ainda sem prova.

Visões: Roadmap (este guia e o `fisica.md`) · Kit: não há (o kit de validação de informações será outro projeto) · Playbook: não há (o projeto é texto).

---

Feito pelo [INEMA.CLUB](https://inema.club). Grátis e aberto.
