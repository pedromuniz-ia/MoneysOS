---
name: gestao-gmb
description: >
  Gerencia a rotina semanal de otimização local e presença no Google Meu Negócio (GMB) da Fort+ Energia Solar.
  Executa o geotagging de fotos, elabora posts segmentados para os estandes físicos locais e rascunha
  respostas de avaliações otimizadas com SEO semântico.
  Use quando o usuário disser "rotina gmb", "rodar gestao-gmb", "atualizar maps", "fotos do google",
  "/gestao-gmb" ou pedir a tarefa semanal da ficha do Google.
---

# /gestao-gmb — Gestão Semanal do Google Meu Negócio

Esta skill automatiza e gerencia a rotina semanal de SEO Local para fazer a ficha do Google Meu Negócio (GMB) da Fort+ ganhar relevância em Goiânia e nas cidades metropolitanas onde os estandes de vendas estão ativos.

## Dependências

- **Contexto da Empresa:** `_memoria/empresa.md`
- **Diretrizes de Escrita:** `_memoria/preferencias.md`
- **Planejamento/Foco:** `_memoria/estrategia.md`
- **Guia de Otimização GMB:** `marketing/seo/03-google-meu-negocio.md`
- **Utilitário de Geotagging:** `scripts/geotag_images.py`
- **Pastas locais:** `dados/fotos-originais/` e `saidas/GMB-fotos-prontas/`

---

## Workflow

### Passo 1 — Processar Novas Fotos (Geotagging & SEO de arquivo)
1. Varre as subpastas em `dados/fotos-originais/` (goiania, goianira, inhumas, trindade, neropolis, aparecida) em busca de novos arquivos `.jpg` ou `.jpeg` colocados pelo usuário.
2. Se houver novas fotos:
   - Executa o script de automação:
     ```powershell
     python scripts/geotag_images.py
     ```
   - Apresenta a lista de fotos que foram geotagged com sucesso e movidas para `saidas/GMB-fotos-prontas/`.
3. Se não houver novas fotos, lembra o usuário da importância de coletar fotos com o Adriano e dá o caminho para colocar os arquivos.

### Passo 2 — Roteiro de Posts de Atualização da Semana (Google Updates)
1. Pergunta ao usuário em qual cidade o estande físico da Fort+ estará atuando/montado nesta semana (ou lê de `_memoria/estrategia.md`).
2. Gera um **Post de Atualização** (Google Update) focado nessa localidade, respeitando:
   - **Tom de voz do Adriano:** caloroso, goianense, direto, usando *"meu amigo/irmão"*, terminando com *"tá bom?"* ou *"certo?"*.
   - **Compliance:** **NUNCA usar travessão (—)** no texto. Mensagens curtas e persuasivas.
   - **SEO Local:** Insere a palavra-chave da cidade (ex: *"energia solar em Inhumas/GO"*, *"painéis solares em Goianira"*).
   - **Oferta ativa:** Cita o financiamento sem entrada com carência ou a promoção ativa (ex: TV 43" + camisa).

### Passo 3 — Resposta Otimizada a Novas Avaliações
1. Pergunta ao usuário se há novas avaliações recebidas no link `https://g.page/r/CTz5FJJO1bhmEAI/review`.
2. Se o usuário colar novas avaliações:
   - Rascunha as respostas personalizadas em nome do Adriano.
   - Aplica **SEO Semântico**: injeta palavras-chave locais e termos do nicho (ex: *"instalação de energia solar em Trindade"*, *"placas solares fotovoltaicas"*) de forma natural nas respostas.
3. Se não houver novas avaliações, fornece o template curto de pedido de review para o Adriano enviar aos clientes fechados na semana.

### Passo 4 — Relatório de Entrega
Apresenta de forma organizada:
- Lista de arquivos de imagem gerados em `saidas/GMB-fotos-prontas/` prontos para upload.
- O texto do Post da Semana pronto para copiar e colar.
- As respostas das avaliações prontas para copiar e colar.

---

## Regras Críticas

1.  **Consistência de Dados (NAP):** Qualquer menção a endereço ou telefone deve seguir estritamente o padrão da sede: *Rua Juvercino da Silva Guimarães, Res. Park Solar, Goiânia-GO* e *(62) 8125-0954* ou *(62) 99497-1231*.
2.  **Exclusividade de Mídia:** Alertar para NUNCA subir imagens de banco de dados (stock photos). O Google detecta e rebaixa a ficha. Apenas fotos reais processadas pelo script de geotagging.
3.  **Handoff de Post:** O post gerado deve sempre terminar com uma chamada de ação (CTA) clara direcionando para o site ou para o WhatsApp.
