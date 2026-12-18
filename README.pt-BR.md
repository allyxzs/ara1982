# ara1982 · Umami Flavor Explorer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Fontes de umami e profundidade salgada, tigela a tigela.**

## O que faz

Pontua a profundidade salgada a partir de fontes reais de umami — tomate, cogumelo, parmesão, shoyu, missô, alga, anchova — incluindo a sinergia clássica glutamato × nucleotídeos (cogumelo e anchova amplificam o resto), e mostra profundidade por porção, fonte principal e próximos passos concretos para aprofundar ou iluminar o prato.

## Demo (determinística, offline)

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

![Print da interface](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1982 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1982 serve        # http://127.0.0.1:19820
./bin/ara1982 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1982","porta":19820}` |
| `GET /api/demo` | resultado determinístico da demo |
| `POST /api/umami` | cálculo principal, corpo JSON como `exemplo/umami.json` |

Todos os endpoints são JSON local; nada sai da sua máquina.

## Testes

```bash
make check
```

Os testes cobrem os cálculos do núcleo, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local-first: escuta só em 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

Modelo lúdico de sabor, não medição de ciência de alimentos: os pesos são heurísticas relativas de cozinha, não valores laboratoriais de glutamato, e a profundidade também depende de sal, gordura, acidez e temperatura. Prove e ajuste.

## Licença

MIT © 2026 allyxzs
