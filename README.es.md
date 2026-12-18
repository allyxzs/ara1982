# ara1982 · Umami Flavor Explorer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Fuentes de umami y profundidad sabrosa, cuenco a cuenco.**

## Qué hace

Puntúa la profundidad sabrosa desde fuentes reales de umami — tomate, champiñón, parmesano, soja, miso, alga, anchoa — incluida la sinergia clásica glutamato × nucleótidos (champiñón y anchoa amplifican el resto), y muestra profundidad por porción, fuente principal y próximos pasos concretos para profundizar o iluminar el plato.

## Demo (determinista, sin conexión)

```bash
./bin/ara1982 demo
./bin/ara1982 umami exemplo/umami.json
```

```json
{
  "depth_level": "deep",
  "total_score": 28.43,
  "score_per_serving": 7.11,
  "synergy_multiplier": 1.35,
  "sources_used": 7,
  "top_source": "tomato",
  "suggestions": [
    "add_acid",
    "rest_and_taste"
  ],
  "warnings": []
}
```

![Captura de la interfaz](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1982 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1982 serve        # http://127.0.0.1:19820
./bin/ara1982 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1982","porta":19820}` |
| `GET /api/demo` | resultado determinista de la demo |
| `POST /api/umami` | cálculo principal, cuerpo JSON como `exemplo/umami.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos del núcleo, la validación, el determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres README.

## Privacidad

Local-first: escucha solo en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Modelo lúdico de sabor, no medición de ciencia alimentaria: los pesos son heurísticas relativas de cocina, no valores de laboratorio de glutamato, y la profundidad también depende de sal, grasa, acidez y temperatura. Prueba y ajusta.

## Licencia

MIT © 2026 allyxzs
