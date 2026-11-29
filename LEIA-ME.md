# Chelsea · Desempenho Individual

App estático de desempenho individual do elenco do Chelsea (dados da API pública do Fantasy Premier League).

## Rodar no computador

```powershell
cd chelsea-desempenho
python fetch_data.py          # atualiza data.json (rodar a cada rodada)
python -m http.server 8000    # abrir http://localhost:8000 no Chrome
```

Abrir o `index.html` com dois cliques não funciona, porque o navegador bloqueia o carregamento do `data.json`. Use o servidor acima.

## Imagens

- Escudo: `img/escudo.png`
- Fotos dos jogadores: `img/jogadores/<sobrenome>.png` (também aceita .jpg, .jpeg e .webp)
  - Exemplos: `palmer.png`, `caicedo.jpg`, `joao-pedro.png`, `estevao.png`, `nicoll-jazuli.png`
  - Depois de adicionar as fotos, rode `python fetch_data.py` de novo para o app encontrá-las.
- Jogador sem foto aparece com uma camisa e as iniciais dele.

Para publicar o portfólio, use imagens com licença de uso.
