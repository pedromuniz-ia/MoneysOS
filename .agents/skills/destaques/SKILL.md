---
name: destaques
description: >
  Cria capas de destaques (highlights) do Instagram da Fort+ Energia Solar no Figma (via MCP).
  Gera o conjunto de capas 1080x1920 num padrão visual coeso, seguindo o design-guide.
  Use quando o usuário pedir "capas de destaques", "highlights", "capa de stories destaque", ou /destaques.
---

# /destaques — Capas de destaques do Instagram via Figma MCP

Monta o conjunto de capas de destaques do perfil, todas no mesmo padrão, pra deixar o perfil profissional e organizado.

## Antes de criar (ler sempre)

- `identidade/design-guide.md` — cores, fontes, logo
- `marketing/social-media/estrategia-social.md` — lista oficial dos destaques a produzir

## Destaques oficiais (ordem do perfil)

1. A Fort+
2. Como Funciona
3. Zero Entrada
4. Instalações
5. Depoimentos
6. Dúvidas
7. Onde Atuamos

Confirmar com o usuário se quer todos ou um subconjunto antes de gerar.

## Fluxo

1. Invocar `figma-create-new-file` (ou abrir arquivo de social da Fort+).
2. Invocar `figma-generate-design` / `figma-use` pra montar os frames.
3. **Padrão visual único** pras 7 capas:
   - Dimensão 1080x1920, mas o ícone/título fica **centralizado na zona segura** (círculo central de ~1080x1080) porque o destaque é exibido em círculo.
   - Fundo dark premium solar (design-guide). Ícone de linha simples (dourado) + label curto embaixo OU só o ícone.
   - Tipografia: Plus Jakarta Sans. Mesma posição/escala em todas pra ficarem idênticas no perfil.
4. Exportar PNGs em `marketing/social-media/destaques/`.

## Regra crítica de zona segura

O Instagram corta o destaque num círculo. **Todo elemento importante (ícone, palavra) tem que caber no círculo central**, não nas bordas. Deixar respiro de pelo menos 220px nas laterais.

## Lembretes

- Coerência acima de criatividade: as 7 capas têm que parecer uma família.
- Sem travessão. Sem poluição visual. Ícone + 1 palavra basta.
