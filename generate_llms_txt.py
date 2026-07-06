#!/usr/bin/env python3
"""Regenera llms.txt a partir de openapi.yaml, mantendo os dois sincronizados.
Uso: python3 generate_llms_txt.py
"""
import yaml

with open("openapi.yaml") as f:
    d = yaml.safe_load(f)

lines = []
lines.append(f"# {d['info']['title']}\n")
lines.append(
    "> API REST (JSON) para integração de parceiros com a plataforma de gestão "
    "de avaliação Prova Fácil (Starline). Autenticação via token; escopo "
    "hierárquico Cliente -> Grupo Empresarial -> Polo via "
    "`client_group`/`client_unit`.\n"
)
lines.append("Especificação completa e máquina-legível: [openapi.yaml](./openapi.yaml)\n")
lines.append("## Autenticação\n")
lines.append(
    '`POST /api/v1/rest/auth_token/` com `{"username":..., "password":...}` '
    "retorna `token`. Enviar em todas as chamadas: header "
    "`Authorization: Token <token>`.\n"
)

tag_paths = {}
for path, methods in d["paths"].items():
    for m, op in methods.items():
        if m not in ("get", "post", "put", "patch", "delete"):
            continue
        tag = op.get("tags", ["(sem tag)"])[0]
        tag_paths.setdefault(tag, []).append((m.upper(), path, op.get("summary", "")))

for tag in d.get("tags", []):
    name = tag["name"]
    if name not in tag_paths:
        continue
    lines.append(f"\n## {name}\n")
    for method, path, summary in tag_paths[name]:
        lines.append(f"- `{method} {path}` — {summary}")

with open("llms.txt", "w") as f:
    f.write("\n".join(lines) + "\n")

print("llms.txt regenerado a partir de openapi.yaml")
