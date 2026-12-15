# Dez Dimensões: The Ladder of 11 Questions

[![The 10 dimensions: real physics × a metaphor for making decisions](guia/assets/banner-en.jpg)](https://inematds.github.io/dez-dimensoes/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

You want to look at an important decision from every angle before you act, and you want to know how much of the video about the 10 dimensions making the rounds on social media is true. This free kit does two things. First, it distinguishes the physics from the story. **From dimensions 0 to 4, the video describes physics backed by measurements.** Time dilation due to speed or gravity has been measured and is accounted for in GPS, for example. **From dimensions 5 to 10, it tells a story.** String theory proposes 10 or 11 dimensions, which have yet to be confirmed. The ideas of “parallel universes” and “collapse into a point” belong to the story. Then the kit turns the ladder into a **thinking tool** with 11 questions, from the facts to your next step, to help you think through a job decision, a purchase, or a return to school. The ladder is explicitly presented as a metaphor. You can use it by reading through the questions. To save your analysis, you’ll need a computer with Python 3.

## 📖 User guide

Complete guide (landing page + step-by-step instructions) **https://inematds.github.io/dez-dimensoes/guia/en/**

## To get started, paste this prompt into your AI assistant (Claude Code or Codex)

```
Read the repository at https://github.com/inematds/dez-dimensoes (the README, fisica.md, metodo.md, and the kit folder). Explain in plain language, in 5 lines, which parts of the video about the 10 dimensions are backed by physics measurements and which parts are metaphor. Don’t install or change anything until I say yes. Once I say yes, download the kit into one of my folders, run the tests, and show me that they passed. Then ask me what decision I want to analyze and take me through the 11 questions on the ladder, one at a time. Give me the tip for each question and wait for my answer before moving on. At the end, use the kit’s program to save the analysis with my 11 answers, then show me the summary and the next step. Don’t make the decision for me or invent answers.
```

**Just want to understand it without installing anything?** Read [`fisica.md`](fisica.md) (in Portuguese) (the video and the science), [`metodo.en.md`](metodo.en.md) (the 11 questions in English, which you can answer on paper), and a [worked example](exemplos/mudar-de-emprego.md) (in Portuguese).

**Where can I download it?** It’s a small Python program with no installer. The repository is at https://github.com/inematds/dez-dimensoes.

## Contents
- [`fisica.md`](fisica.md) (in Portuguese) covers what the video says and what the science says, with the status of each point (measured, unconfirmed theory, or metaphor).
- [`metodo.md`](metodo.md) (in Portuguese; English: [`metodo.en.md`](metodo.en.md)) lays out the ladder of 11 questions and how to use it.
- [`kit/dimensoes.py`](kit/dimensoes.py) and [`kit/perguntas.json`](kit/perguntas.json) make up the program that asks the questions and saves the analysis.
- [`exemplos/`](exemplos/) (in Portuguese) contains 3 everyday applications with **fictional cases** (changing jobs, buying a car, and going back to school), saved by the kit.
- [`pesquisa.md`](pesquisa.md) (in Portuguese) lists the sources, marked [read] or [search summary].
- [`guia/`](guia/) contains the guide in PT, EN, and ES (GitHub Pages).

The third-party video about the 10 dimensions served as the starting point. This repository contains none of its images, audio, or text.

---

## Technical setup

Python 3 is the only requirement (tested with 3.12 on Linux on 15/12/2026). No dependencies, internet connection, or API required.

```
git clone https://github.com/inematds/dez-dimensoes && cd dez-dimensoes
python3 kit/dimensoes.py --perguntas                          # lists the 11 questions
python3 kit/dimensoes.py "mudar de emprego"                   # asks each question in turn and saves saida/mudar-de-emprego.md
python3 kit/dimensoes.py "mudar de emprego" --respostas r.json   # skips the prompts: r.json = JSON array of 11 strings
python3 -I -m unittest discover -s tests                      # 9 tests
```

- The program writes to `saida/<tema>.md` (Git ignores the `saida/` folder). It exits with code 1 when question 10 (the next step) is left blank and code 2 for a usage error.
- The examples in `exemplos/` were generated with `--respostas exemplos/_respostas/<caso>.json --saida exemplos`.

**What the 9 tests cover**  
There are 11 questions, numbered 0 through 10. The notice identifies the exercise as a metaphor. The complete analysis includes the fact and the next step. Blank answers appear as “(em branco)” and are listed. A missing next step triggers a warning. The program rejects an incorrect number of answers. The filename strips accents and symbols. The command line saves the file without prompting. If the next step is missing, the command exits with code 1.

## The process from start to finish

1. 🧠 **Source.** The third-party video was downloaded and transcribed with inemavox for local study only (outside the repository). Done.
2. 🤖 **Research.** Established physics and speculation, with sources (`pesquisa.md`, `fisica.md`). Done.
3. 🧠 **Method and kit.** `metodo.md`, `kit/dimensoes.py`, and tests run with `python3 -I -m unittest discover -s tests` (9 tests). Done.
4. 🤖 **Examples.** 3 fictional analyses generated by the kit in `exemplos/`. Done.
5. 🤖 **Guide images.** Banners (`gerar-banner.sh` from the `projetos-landing-guia` skill), the cover (`capa-inema --gerador codex`), and profile photos, all generated using Codex `image_gen` through the subscription. Done.
6. 🧠 **PT/EN/ES guide.** `novo-guia.py dez-dimensoes --monta` and `--idiomas` (translated with `inema-traduz`), then checked with `pronto-para-revisar.py ~/projetos/dez-dimensoes`. Done.
7. 🤖 **Independent review.** `claude -p` with the template from `~/.claude/runbooks/revisor-independente.md`. The score is recorded in `revisor-nota.py`. Done.
8. ⚙️ **Publishing.** Public repository `inematds/dez-dimensoes`, with GitHub Pages published through Actions (`.github/workflows/pages.yml`) on every push to `main`. Done on 15/12/2026.
9. 🤖 **Explainer video.** `/explicavideo` in inemaccbot. Once the video is ready, it will be embedded in the guide’s video section (3 languages) and here. To do.
10. 🧠 **Portal and Telegram.** A card on inema.club (`atualiza-portal`) and a Telegram topic, with Nei’s approval. To do.

## Limitations

The kit helps you think through a decision. Seek professional advice for serious decisions involving health, large sums of money, or safety. The examples are fictional. The research did not consult Scientific American, Physics World, or Brian Greene directly, and some sources are from Wikipedia.

Project views · Roadmap (`fisica.md` and `metodo.md`) · Kit (this repository) · No separate Playbook (the kit is a 100-line program and the README covers it).

---

Made by [INEMA.CLUB](https://inema.club). Free and open.