# Chelsea FC · Desempenho Individual

App web de **desempenho individual do elenco do Chelsea** na Premier League 2026/27. Os indicadores mudam conforme a posição, há percentis dentro do elenco, evolução jogo a jogo, comparação entre jogadores e exportação em PDF. Os dados se atualizam sozinhos todos os dias.

**🔗 Acesse:** https://andrecasemiro28.github.io/chelsea-desempenho/

![Elenco](docs/elenco.jpg)

## Funcionalidades

| | |
|---|---|
| **Elenco** | Tabela que dá para ordenar por qualquer coluna, com filtro por posição e gols e assistências em destaque |
| **Jogador** | Indicadores por posição com o percentil do jogador entre os colegas de elenco da mesma posição, gráfico jogo a jogo, radar de perfil e histórico partida por partida |
| **Comparar** | Dois jogadores da mesma posição lado a lado, com barras e radar |
| **Filtros** | Totais ou por 90 minutos, intervalo de rodadas e idioma (PT / EN / ES) |
| **PDF** | Relatório do jogador com indicadores, gráfico e tabela de jogos |
| **Celular** | Layout responsivo |

![Jogador](docs/jogador.jpg)

![Comparar](docs/comparar.jpg)

<img src="docs/mobile.jpg" width="280" alt="Versão para celular">

## Indicadores por posição

| Posição | Indicadores |
|---|---|
| Goleiros | Defesas, jogos sem sofrer gol, gols sofridos, xG sofrido, pênaltis defendidos |
| Defensores | Contribuição defensiva, cortes/bloqueios/interceptações, desarmes, recuperações, jogos sem sofrer gol, xGI |
| Meias | Gols, assistências, xG, xA, criatividade, ameaça, recuperações, contribuição defensiva |
| Atacantes | Gols, assistências, xG, xA, ameaça, influência, recuperações |

Os valores por 90 minutos só aparecem para jogadores com 90 minutos ou mais no intervalo escolhido. O percentil compara apenas jogadores do Chelsea na mesma posição.

## Como funciona

```
API do Fantasy Premier League ──► fetch_data.py ──► data.json ──► index.html (GitHub Pages)
                                       ▲
                       GitHub Actions (todos os dias às 06:00 BRT)
```

- **Coleta:** `fetch_data.py` usa só a biblioteca padrão do Python. Ele baixa o histórico jogo a jogo de cada jogador (`bootstrap-static`, `fixtures` e `element-summary`), descarta partidas por clubes anteriores e gera o `data.json`.
- **Atualização automática:** o workflow `.github/workflows/atualizar-dados.yml` roda o script todo dia e só faz commit quando há dados novos.
- **Front-end:** um único `index.html` com HTML, CSS e JavaScript, mais [Chart.js](https://www.chartjs.org/) para os gráficos e [jsPDF](https://github.com/parallax/jsPDF) para o PDF. Não tem build nem dependências.

## Rodar localmente

```powershell
python fetch_data.py          # atualiza o data.json
python -m http.server 8000    # abra http://localhost:8000
```

## Estrutura

```
├── index.html                 # app
├── data.json                  # dados gerados pelo fetch_data.py
├── fetch_data.py              # coleta na API do FPL
├── img/
│   ├── escudo.png
│   └── jogadores/<sobrenome>.png
├── docs/                      # prints do README
└── .github/workflows/
    └── atualizar-dados.yml    # atualização diária
```

## Próximos passos

- [ ] Mapa de finalizações com xG por chute (Understat)
- [ ] Versão do Flamengo no Brasileirão (Sofascore / FotMob)

---

**Fonte dos dados:** API pública do Fantasy Premier League (dados Opta). Projeto independente de análise de dados, sem vínculo oficial com o Chelsea FC. Escudo e fotos pertencem aos respectivos detentores dos direitos.

Feito por **André Casemiro**, estudante de Ciência de Dados e IA (IBMEC RJ).
