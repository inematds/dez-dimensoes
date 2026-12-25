# Ten Dimensions: is the video right or wrong about each one?

[![The 10 dimensions: is the video right or wrong about each one?](guia/assets/banner-en.jpg)](https://inematds.github.io/dez-dimensoes/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

The video about 10 dimensions making the rounds on social media says there are 10 but counts 11, from 0 through 10. This free guide takes you through all 11, one by one, with an animation and a label showing whether the video gets each one right or wrong. From 0 through 4, the video gets it right, covering geometry and measured physics such as time running slower in GPS. From 5 through 10, it tells a story that science has yet to confirm. Below, each error is explained and sourced. The guide is for anyone who saw the video and wants to know what’s true. You can read it without any physics background or software to install.

## 📖 Guide

**https://inematds.github.io/dez-dimensoes/guia/en/**

## Still have questions? Paste this prompt into your AI assistant (ChatGPT, Claude, or Gemini)

```
Read the file https://github.com/inematds/dez-dimensoes/blob/main/fisica.md (in Portuguese). It compares what a popular video says about the dimensions, from 0 through 10, with what science says. I’ll tell you which dimension confused me. Explain it in plain language in no more than 8 lines. Say whether the claim has been measured, is an unconfirmed theory, or was made up for the video, and give the source. If you don’t know or can’t open the file, say so. Don’t make anything up. The file is in Portuguese. Respond in English.
```

**Where can I download it?** You can read it as is, with nothing to install. The repository is https://github.com/inematds/dez-dimensoes.

## Contents

- [`fisica.md`](fisica.md) (in Portuguese): all 11 dimensions in the video, one by one, with what the video says, a right or wrong label, and what science says, followed by explanations of the 4 errors.
- [`pesquisa.md`](pesquisa.md) (in Portuguese): the sources, marked [read] or [search summary].
- [`guia/`](guia/): the guide in PT, EN, and ES (GitHub Pages), with one animation per dimension.

The third-party video about 10 dimensions served as the starting point. This repository uses none of its images, audio, or text.

---

## How it was made

The project consists of text files (`fisica.md`, `pesquisa.md`) and a static HTML page (`guia/`), with no software or dependencies to install. The animations use CSS and a `requestAnimationFrame` loop built into the page, with no library. The images (banners, the photo at the top, and profile photos) were generated with Codex `image_gen` through the subscription.

To check the page locally, open `guia/en/index.html` in your browser. To run the automated check against the INEMA standard, use `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py ~/projetos/dez-dimensoes`.

## How much it costs

Reading costs nothing: the guide, the table, and the sources are free, with no account to set up and nothing to install. AI is optional: if you want to ask questions, you paste the prompt into the AI chatbot you already use, and that counts toward your plan's limit. The kit doesn't charge for use.

- **🧠 AI:** Only if you want it: it explains, in up to 8 lines, the dimension that seemed strange. Each question counts toward your AI plan's limit.
- **⚙️ Software, no AI:** The guide and the animations run in your browser. The table and the sources are open text. None of this uses AI.

## What’s in the kit

This kit helps you check all 11 dimensions in the video about "10 dimensions," one by one, and tell what’s backed by measurements, what’s an unproven theory, and what was made up. Here’s what you get:

**The main pieces**

- **[Ready-to-use prompt for your AI](README.en.md)**: asks your AI to explain any dimension you didn’t understand in no more than eight lines and say whether it’s backed by measurements, an unproven theory, or made up.
- **[Table of all 11 dimensions (in Portuguese)](fisica.md)**: shows what the video says, whether it gets it right or wrong, and what science says for each dimension from 0 to 10.
- **[The four mistakes explained (in Portuguese)](fisica.md)**: explains where the video goes wrong when it counts the dimensions, defines what a dimension is, and talks about time and the multiverse.

**What else is included**

- **[Research and sources (in Portuguese)](pesquisa.md)**: lists the links used in the research and marks which sources were read and which were consulted only through search result snippets.
- **[Comparison of parallel universe ideas (in Portuguese)](pesquisa.md)**: compares three ideas about multiple universes, what each one claims, and where each stands scientifically.

## The process, from start to finish

1. 🧠 **Source**: The third-party video was downloaded and transcribed with inemavox for local study only (outside the repository). Done.
2. 🤖 **Research**: Compared established physics with speculation and documented the sources (`pesquisa.md`). Done.
3. 🧠 **Focus** (16/12/2026): Explain the video’s 11 dimensions one by one, say where it’s right or wrong, and explain each error. The decision ladder from the 15/12 version was removed, and the information validation kit will become a separate project. Recorded in `~/projetos/output/dez-dimensoes-guia/FOCO.md`.
4. 🤖 **Table**: `fisica.md` covers all 11 dimensions and the 4 errors. Done.
5. 🤖 **Images**: Banners (`gerar-banner.sh` from the `projetos-landing-guia` skill) and the photo at the top, generated with Codex `image_gen`. Done.
6. 🧠 **PT/EN/ES guide**: `novo-guia.py dez-dimensoes --monta` and `--idiomas` (translated with `inema-traduz`), checked with `pronto-para-revisar.py ~/projetos/dez-dimensoes`. Done.
7. 🤖 **Independent reviewer**: A new agent used the model specified in `~/.claude/runbooks/revisor-independente.md` and Nei’s request in quotation marks. The score was recorded in `revisor-nota.py`. Done.
8. ⚙️ **Publishing**: The public repository `inematds/dez-dimensoes` publishes to GitHub Pages through Actions (`.github/workflows/pages.yml`) on every push to `main`.
9. 🤖 **Explainer video**: `/explicavideo` in inemaccbot. Once it’s out, it will go in the guide’s video section. To do.
10. 🧠 **Portal and Telegram**: A card on inema.club (`atualiza-portal`) and a Telegram topic, with Nei’s approval. To do.

## Limitations

The research did not consult Scientific American, Physics World, or Brian Greene, and some sources are from Wikipedia. An idea can be unconfirmed and still be worth taking seriously. String theory and Kaluza–Klein theory are both serious proposals that remain unproven.

Views: Roadmap (this guide and `fisica.md`) · Kit: none (the information validation kit will be a separate project) · Playbook: none (the project is text).

---

Made by [INEMA.CLUB](https://inema.club). Free and open.