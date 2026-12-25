# Diez Dimensiones: el video, una por una, ¿correcto o incorrecto?

[![Las 10 dimensiones: el video, una por una, ¿correcto o incorrecto?](guia/assets/banner-es.jpg)](https://inematds.github.io/dez-dimensoes/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

El video de las 10 dimensiones que circula en las redes dice que hay 10, pero cuenta 11 porque va del 0 al 10. Esta guía gratuita muestra las 11, una por una, con una animación y una etiqueta al lado que indica si lo que dice el video es correcto o incorrecto. Del 0 al 4, el video acierta con la geometría y los fenómenos físicos que se han medido, como el paso más lento del tiempo en el GPS. Del 5 al 10, cuenta una historia que la ciencia no confirma. Más abajo se explica cada error y se indica su fuente. La guía es para quienes vieron el video y quieren saber qué es verdad. Basta con leerla, sin saber física ni instalar nada.

## 📖 Guía

**https://inematds.github.io/dez-dimensoes/guia/es/**

## ¿Te quedó alguna duda? Pega esta consulta en tu IA (ChatGPT, Claude o Gemini)

```
Lee el archivo https://github.com/inematds/dez-dimensoes/blob/main/fisica.md (en portugués). Compara lo que dice un video popular sobre las dimensiones, del 0 al 10, con lo que dice la ciencia. Te diré qué dimensión me resultó extraña. Explícala en lenguaje sencillo, en un máximo de 8 líneas. Indica si lo que dice el video se ha medido, si es una teoría sin confirmar o si es una invención del video, y de dónde viene la información. Si no lo sabes o no puedes abrir el archivo, dilo y no inventes. El archivo está en portugués, responde en español.
```

**¿Dónde descargarlo?** Es texto y se puede leer sin instalar nada. El repositorio es https://github.com/inematds/dez-dimensoes.

## Contenido

- [`fisica.md`](fisica.md) (en portugués): las 11 dimensiones del video, una por una, con lo que afirma el video, la etiqueta (correcto o incorrecto) y lo que dice la ciencia. Después se explican los 4 errores.
- [`pesquisa.md`](pesquisa.md) (en portugués): las fuentes, marcadas con [leído] o [resumen de búsqueda].
- [`guia/`](guia/): la guía en PT, EN y ES (GitHub Pages), con una animación por dimensión.

El video de las 10 dimensiones es de un tercero y solo sirvió como punto de partida. Este repositorio no reproduce sus imágenes, su audio ni su texto.

---

## Cómo se hizo

El proyecto consta de archivos de texto (`fisica.md`, `pesquisa.md`) y una página HTML estática (`guia/`), sin programas ni dependencias adicionales. Las animaciones usan CSS y un bucle `requestAnimationFrame` dentro de la propia página, sin bibliotecas. Las imágenes (banners, foto de portada y fotos de perfil) se generaron con `image_gen` de Codex mediante la suscripción.

Para comprobar la página localmente, abre `guia/es/index.html` en el navegador. Para verificar automáticamente el cumplimiento del estándar INEMA, ejecuta `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py ~/projetos/dez-dimensoes`.

## Cuánto cuesta

Leer no cuesta nada: la guía, la tabla y las fuentes son gratuitas, sin cuenta y sin instalar nada. La IA es opcional: si quieres resolver tus dudas, pegas la instrucción en el chat con IA que ya usas, y eso cuenta para el límite de tu plan. El kit no cobra por uso.

- **🧠 IA:** Solo si quieres: explica, en un máximo de 8 líneas, la dimensión que te resultó extraña. Cada pregunta cuenta para el límite del plan de tu IA.
- **⚙️ Programa, sin IA:** La guía y las animaciones funcionan en tu navegador. La tabla y las fuentes son texto abierto. Nada de esto gasta IA.

## Qué incluye el kit

Este kit te ayuda a revisar, una por una, las 11 dimensiones del video de las "10 dimensiones" y distinguir lo que se midió, lo que es teoría sin comprobar y lo que se inventó. Para eso, recibes lo siguiente:

**Los materiales principales**

- **[Instrucción lista para tu IA](README.es.md)**: le pide a la IA que te explique, en un máximo de 8 líneas, la dimensión que no entendiste y te diga si lo que cuenta el video sobre ella se midió, es teoría o se inventó.
- **[Tabla de las 11 dimensiones (en portugués)](fisica.md)**: muestra, de la 0 a la 10, qué dice el video, el sello que indica si es correcto o incorrecto y qué dice la ciencia.
- **[Los 4 errores explicados (en portugués)](fisica.md)**: explica por qué el video se equivoca al contar las dimensiones, al usar la palabra dimensión y al hablar del tiempo y del multiverso.

**Qué más incluye**

- **[Investigación con fuentes (en portugués)](pesquisa.md)**: reúne los enlaces consultados e indica qué se leyó y qué salió solo del resumen de la búsqueda.
- **[Comparación de los universos paralelos (en portugués)](pesquisa.md)**: compara tres ideas sobre la existencia de múltiples universos y explica qué afirma cada una y qué se sabe de ella en la ciencia.

## El proceso, de principio a fin

1. 🧠 **Fuente**: el video de un tercero se descargó y transcribió con inemavox únicamente para su estudio local (fuera del repositorio). Hecho.
2. 🤖 **Investigación**: comparación entre la física establecida y la especulación, con fuentes (`pesquisa.md`). Hecho.
3. 🧠 **Enfoque** (16/12/2026): explicar las 11 dimensiones del video, una por una, indicando si lo que se dice de cada una es correcto o incorrecto y por qué es un error en cada caso. Se retiró la escalera de decisión de la versión del 15/12. El kit de validación de información será un proyecto aparte. Registro en `~/projetos/output/dez-dimensoes-guia/FOCO.md`.
4. 🤖 **Tabla**: `fisica.md` incluye las 11 dimensiones y los 4 errores. Hecho.
5. 🤖 **Imágenes**: banners (`gerar-banner.sh` de la skill `projetos-landing-guia`) y foto de portada con `image_gen` de Codex. Hecho.
6. 🧠 **Guía PT/EN/ES**: `novo-guia.py dez-dimensoes --monta` y `--idiomas` (traducción con `inema-traduz`), con verificación mediante `pronto-para-revisar.py ~/projetos/dez-dimensoes`. Hecho.
7. 🤖 **Revisor independiente**: un agente nuevo con el modelo de `~/.claude/runbooks/revisor-independente.md` y la solicitud de Nei entre comillas. Calificación en `revisor-nota.py`. Hecho.
8. ⚙️ **Publicación**: repositorio público `inematds/dez-dimensoes` y publicación en GitHub Pages mediante Actions (`.github/workflows/pages.yml`) con cada push a `main`.
9. 🤖 **Video explicativo**: `/explicavideo` en inemaccbot. Cuando esté listo, se añadirá a la sección de video de la guía. Pendiente.
10. 🧠 **Portal y Telegram**: tarjeta en inema.club (`atualiza-portal`) y tema en Telegram, con la aprobación de Nei. Pendiente.

## Límites

Para la investigación no se consultaron Scientific American, Physics World ni Brian Greene, y algunas fuentes proceden de Wikipedia. «Sin confirmar» no significa «falso». La teoría de cuerdas y la de Kaluza-Klein son propuestas serias que siguen sin demostrarse.

Visiones: Roadmap (esta guía y `fisica.md`) · Kit: no hay (el kit de validación de información será otro proyecto) · Playbook: no hay (el proyecto es texto).

---

Hecho por [INEMA.CLUB](https://inema.club). Gratis y abierto.