# Aniversario 💖

Mini-app personal, totalmente separada del portafolio. Tiene dos opciones:

## Opción A · Carrusel de Instagram (recomendado)

Genera imágenes 1080×1350 listas para subir a IG como carrusel.

→ Ver [`instagram/README.md`](instagram/README.md).

```bash
cd anniversary/instagram
python generate.py
```

## Opción B · Página web con carrusel (bonus)

Una página HTML con autoplay, música de fondo, corazones flotantes y
controles. No necesita servidor: abre [`index.html`](index.html) en el
navegador.

> Pensada para ver juntos en pantalla, no para subir a IG.

## Privacidad

Las fotos personales (`instagram/source/`, `instagram/output/`,
`assets/`) están en `.gitignore`. Solo el código y los textos viajan
al repositorio.
