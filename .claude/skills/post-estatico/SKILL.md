---
name: post-estatico
description: >
  Cria post estático de feed pro Instagram da Fort+ Energia Solar usando o Figma (via MCP).
  Gera a arte 1080x1350 (4:5) seguindo o design-guide da marca, com legenda + hashtags prontas.
  Use quando o usuário pedir "post estático", "arte de feed", "post pro Insta", "cria um post no Figma", ou /post-estatico.
---

# /post-estatico — Post estático de feed via Figma MCP

Pega um tema/oferta → monta a arte no Figma com a identidade da Fort+ → entrega a peça + legenda pronta.

## Antes de criar (ler sempre)

- `identidade/design-guide.md` — cores, fontes, estilo (LER ANTES de qualquer arte)
- `_memoria/preferencias.md` — tom de voz (canal público = corporativo, sem gírias)
- `marketing/social-media/estrategia-social.md` — pilar de conteúdo e gancho-mestre da oferta

## Fluxo

1. **Identificar o pilar** (educação, prova social, oferta, bastidores, autoridade). Se não estiver claro, perguntar.
2. **Definir o conteúdo:** headline curta (máx ~6 palavras), subtítulo de apoio, CTA. Mirar conta de luz acima de R$500 quando for oferta.
3. **Montar no Figma (MCP):**
   - Invocar a skill `figma-create-new-file` antes de `create_new_file` (ou abrir arquivo existente da Fort+ se já houver).
   - Invocar `figma-generate-design` / `figma-use` pra construir o frame 1080x1350.
   - Aplicar tokens do design-guide: fundo dark premium, destaque dourado/solar, Plus Jakarta Sans nos títulos (700-800), Inter no corpo.
   - Logo da Fort+ no topo ou rodapé (`identidade/logo.png`).
4. **Exportar** o PNG e salvar em `marketing/social-media/posts/<tema>-<YYYY-MM-DD>/`.
5. **Gerar legenda** (chamar `/legenda` ou seguir o padrão dela). Legenda nunca repete o texto da arte.

## Especificações da arte

- **Dimensão:** 1080x1350 (4:5) — padrão de feed que ocupa mais tela.
- **Headline:** Plus Jakarta Sans ExtraBold, alto contraste, máx 2 linhas.
- **Hierarquia:** headline > subtítulo > CTA. Respiro generoso, nada apertado.
- **Cor de destaque:** dourado/solar só no que importa (número, palavra-chave, CTA).
- **Glow/gradiente solar** sutil, nunca berrante. Sem clip-art, sem emoji decorativo na arte.

## Variação local (GMB / cidades)

Pra peças geolocalizadas (Goianira, Inhumas, Trindade) pode usar a paleta clara da seção "Geração de Imagens para GMB" do design-guide (azul marinho + branco + laranja, foto de placas reais). Manter logo e legibilidade.

## Lembretes

- Sem travessão (—) em lugar nenhum.
- Toda oferta empurra pro direct/WhatsApp com fatura + CNH.
- Se o tema for repetível, oferecer salvar como template-mãe no Figma.
