# Diez Dimensiones: la escalera de las 11 preguntas

[![Las 10 dimensiones: física real × metáfora para decidir](guia/assets/banner-es.jpg)](https://inematds.github.io/dez-dimensoes/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Quieres examinar una decisión importante desde todos los ángulos antes de actuar y saber qué hay de cierto en el video de las 10 dimensiones que circula por las redes. Este kit gratuito hace dos cosas. Primero, separa la física del relato: **de 0 a 4 dimensiones, el video describe fenómenos físicos que se han medido** (por ejemplo, en el GPS se mide cómo la velocidad o la gravedad hacen que el tiempo transcurra más despacio); **de 5 a 10, cuenta una historia**: la teoría de cuerdas habla de 10 u 11 dimensiones, aún sin confirmar, y nada de eso corresponde a «universos paralelos» ni a un «colapso en un punto». Después, convierte la escalera en una **herramienta para pensar**: 11 preguntas, desde el hecho hasta el siguiente paso, para reflexionar sobre un empleo, una compra o la vuelta a los estudios. Es una metáfora y lo decimos abiertamente. Para usarla, basta con leer. Para guardar tu análisis, necesitas una computadora con Python 3.

## 📖 Guía de uso

Guía completa (página de presentación + instrucciones paso a paso): **https://inematds.github.io/dez-dimensoes/guia/es/**

## Para empezar, pega esta petición en tu IA (Claude Code o Codex)

```
Lee el repositorio https://github.com/inematds/dez-dimensoes (el README, fisica.md, metodo.md y la carpeta kit). Explícame en lenguaje sencillo, en 5 líneas, qué partes del video de las 10 dimensiones describen fenómenos físicos que se han medido y cuáles son metáforas. No instales ni cambies nada hasta que te dé el visto bueno. Cuando te lo dé, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que se superaron. Después, pregúntame qué decisión quiero analizar y hazme las 11 preguntas de la escalera, una por una, con la pista de cada una y esperando mi respuesta. Al final, guarda el análisis con el programa del kit usando mis 11 respuestas y muéstrame el resumen y el siguiente paso. No decidas por mí ni inventes respuestas.
```

**¿Solo quieres entenderlo sin instalar nada?** Lee [`fisica.md`](fisica.md) (en portugués) (el video × la ciencia), [`metodo.es.md`](metodo.es.md) (las 11 preguntas en español, que puedes responder en papel) y un [ejemplo completo](exemplos/mudar-de-emprego.md) (en portugués).

**¿Dónde descargarlo?** El repositorio está en https://github.com/inematds/dez-dimensoes. Es un pequeño programa en Python que funciona sin instalador.

## Contenido
- [`fisica.md`](fisica.md) (en portugués): lo que dice el video × lo que dice la ciencia, con el estado de cada punto (medido, teoría sin confirmar, metáfora).
- [`metodo.md`](metodo.md) (en portugués; en español: [`metodo.es.md`](metodo.es.md)): la escalera de las 11 preguntas y las reglas de uso.
- [`kit/dimensoes.py`](kit/dimensoes.py) y [`kit/perguntas.json`](kit/perguntas.json): el programa que hace las preguntas y guarda el análisis.
- [`exemplos/`](exemplos/) (en portugués): 3 aplicaciones en la vida cotidiana, con **casos ficticios** (cambiar de empleo, comprar un auto, retomar los estudios), guardados por el kit.
- [`pesquisa.md`](pesquisa.md) (en portugués): las fuentes, marcadas con [leído] o [resumen de búsqueda].
- [`guia/`](guia/): la guía en PT, EN y ES (GitHub Pages).

El video de las 10 dimensiones es de un tercero y solo sirvió como punto de partida. Este repositorio no reproduce sus imágenes, su audio ni su texto.

---

## Instalación técnica

Solo requiere Python 3 (probado con 3.12 en Linux, el 15/12/2026). Sin dependencias, sin internet, sin API.

```
git clone https://github.com/inematds/dez-dimensoes && cd dez-dimensoes
python3 kit/dimensoes.py --perguntas                          # muestra las 11 preguntas
python3 kit/dimensoes.py "mudar de emprego"                   # pregunta una por una y guarda el análisis en saida/mudar-de-emprego.md
python3 kit/dimensoes.py "mudar de emprego" --respostas r.json   # sin hacer preguntas: r.json = lista JSON con 11 textos
python3 -I -m unittest discover -s tests                      # 9 pruebas
```

- El programa guarda el análisis en `saida/<tema>.md` (la carpeta `saida/` queda fuera de git). Devuelve el código de salida 1 cuando la pregunta 10 (el siguiente paso) queda en blanco y el código 2 cuando hay un error de uso.
- Los ejemplos de `exemplos/` se generaron con `--respostas exemplos/_respostas/<caso>.json --saida exemplos`.

**Qué cubren las 9 pruebas:** hay 11 preguntas, de 0 a 10; el aviso indica que el método es una metáfora; el análisis completo incluye el hecho y el siguiente paso; una respuesta en blanco aparece como «(em branco)» y se incluye en la lista; si falta el siguiente paso, aparece un aviso; el programa rechaza un número incorrecto de respuestas; el nombre del archivo queda sin tildes ni símbolos; la línea de comandos guarda el archivo sin hacer preguntas; si falta el siguiente paso, la línea de comandos termina con el código 1.

## El proceso, de principio a fin

1. 🧠 **Fuente**: video de un tercero descargado y transcrito con inemavox, solo para estudio local (fuera del repositorio). Hecho.
2. 🤖 **Investigación**: física establecida × especulación, con fuentes (`pesquisa.md`, `fisica.md`). Hecho.
3. 🧠 **Método y kit**: `metodo.md`, `kit/dimensoes.py`. Pruebas con `python3 -I -m unittest discover -s tests` (9 pruebas). Hecho.
4. 🤖 **Ejemplos**: 3 análisis ficticios generados por el kit en `exemplos/`. Hecho.
5. 🤖 **Imágenes de la guía**: banners (`gerar-banner.sh` de la skill `projetos-landing-guia`), portada (`capa-inema --gerador codex`) y fotos de perfil, todo generado con `image_gen` de Codex mediante la suscripción. Hecho.
6. 🧠 **Guía PT/EN/ES**: `novo-guia.py dez-dimensoes --monta` y `--idiomas` (traducción con `inema-traduz`). Verificación con `pronto-para-revisar.py ~/projetos/dez-dimensoes`. Hecho.
7. 🤖 **Revisor independiente**: `claude -p` con el modelo de `~/.claude/runbooks/revisor-independente.md`. Calificación en `revisor-nota.py`. Hecho.
8. ⚙️ **Publicación**: repositorio público `inematds/dez-dimensoes`, con publicación en GitHub Pages mediante Actions (`.github/workflows/pages.yml`) en cada push a `main`. Hecho el 15/12/2026.
9. 🤖 **Video explicativo**: `/explicavideo` en inemaccbot. Cuando esté disponible, se insertará en la sección de videos de la guía (3 idiomas) y aquí. Pendiente.
10. 🧠 **Portal y Telegram**: tarjeta en inema.club (`atualiza-portal`) y tema en Telegram, con el visto bueno de Nei. Pendiente.

## Límites

La herramienta sirve para reflexionar. Una decisión de consecuencias serias (salud, grandes sumas de dinero, seguridad) requiere consultar a un profesional. Los ejemplos son ficticios. La investigación se hizo sin consultar Scientific American, Physics World ni a Brian Greene, y algunas fuentes proceden de Wikipedia.

Perspectivas: Roadmap (`fisica.md` y `metodo.md`) · Kit (este repositorio) · Playbook: para el programa de 100 líneas del kit basta con este README.

---

Hecho por [INEMA.CLUB](https://inema.club). Gratis y abierto.