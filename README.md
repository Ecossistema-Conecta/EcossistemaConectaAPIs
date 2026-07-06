# Prova Fácil — Site de Documentação da API (self-hosted)

Substitui o Apiary. Três arquivos, zero build step:

```
api-docs/
├── openapi.yaml   # fonte da verdade — spec OpenAPI 3.0 (humano E agente leem isso)
├── index.html     # site de docs (usa Redoc via CDN, lê o openapi.yaml)
└── llms.txt       # resumo em texto plano, no padrão llms.txt, para LLMs/agentes
```

## Como publicar

Qualquer host de arquivos estáticos serve. Sugestões (grátis, sem servidor):

- **GitHub Pages**: suba os 3 arquivos num repo, ative Pages apontando para a raiz (ou branch `gh-pages`).
- **Netlify / Vercel**: arraste a pasta no dashboard, ou `netlify deploy` / `vercel` na pasta.
- **Cloudflare Pages**: mesma ideia, `wrangler pages deploy .`

Não precisa de Node, build, nem framework — o `index.html` carrega o Redoc direto de um CDN e lê `openapi.yaml` via fetch relativo. Só não pode abrir o `index.html` com `file://` direto (CORS bloqueia o fetch local); tem que ser servido por http(s), inclusive local:

```bash
cd api-docs && python3 -m http.server 8000
# abrir http://localhost:8000
```

## Onde agentes de IA devem olhar

- **`openapi.yaml`** — para agentes/ferramentas que sabem interpretar OpenAPI (Claude, GPTs customizados, LangChain, Postman, Insomnia, geradores de SDK, etc.). É o formato com mais uplift: parâmetros, métodos, paths tipados.
- **`llms.txt`** — para quando o agente só consegue ler texto/markdown simples (colar em um prompt, ou convenção que ferramentas como o Cursor/alguns crawlers de LLM já procuram automaticamente em `/llms.txt`). Publique-o também na raiz do domínio (`https://seudominio.com/llms.txt`), não só dentro da pasta de docs.

## Como manter atualizado

O `openapi.yaml` é a fonte única. Quando um endpoint mudar:

1. Edite `openapi.yaml`.
2. Rode o script abaixo pra regenerar o `llms.txt` automaticamente a partir dele (evita os dois ficarem dessincronizados):

```bash
pip install pyyaml --break-system-packages
python3 generate_llms_txt.py   # ver script incluso
```

3. Re-publique os 3 arquivos (git push, ou arraste de novo no Netlify).

## Validar a spec antes de publicar

```bash
pip install openapi-spec-validator --break-system-packages
openapi-spec-validator openapi.yaml
```

## Próximos passos possíveis (opcional)

- Gerar SDKs de cliente automaticamente a partir do `openapi.yaml` (ex: `openapi-generator-cli generate -i openapi.yaml -g python -o sdk/python`).
- Adicionar exemplos de `request`/`response` completos por endpoint (hoje a spec tem todos os paths e parâmetros, mas os `examples` de payload não foram replicados 1:1 do .md original — vale enriquecer aos poucos).
- Servir `llms-full.txt` (o conteúdo completo, não só o índice) se quiser dar contexto ainda mais rico a agentes.
