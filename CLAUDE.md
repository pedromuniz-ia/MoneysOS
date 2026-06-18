# Fort+ Energia Solar — MazyOS

> Molde de operação adaptado para a Fort+ Energia Solar — setores,
> processos e regras de automatização e marketing integrados.

## O que é esse workspace

Operação de marketing digital, tráfego pago e automação de atendimento por IA da Fort+ Energia Solar, gerido pela Logos Company (Pedro Muniz).

**Estrutura de pastas:**
- `_memoria/` — quem é a empresa, como falamos, foco atual
- `identidade/` — marca aplicada em tudo que o sistema gera (design guide, logo)
- `marketing/` — campanhas, criativos, anúncios, SEO e posts
  - `marketing/social-media/` — operação de redes (estratégia, criativos, legendas, posts, destaques)
- `saidas/` — relatórios de performance, emails, roteiros de rádio/blitz
- `dados/` — planilhas de preços, dados para análise
- `templates/` — templates de perfis e skills
- `.agents/` e `.claude/` — skills carregadas (abrir, seo, carrossel, post-estatico, destaques, legenda, etc.)

---

## Sobre a empresa

A **Fort+ Energia Solar** é uma empresa de comércio e serviços de engenharia e instalação de sistemas de energia solar fotovoltaica.
Atuamos em **Goiânia e região metropolitana** (Interior de GO) atendendo principalmente o perfil **residencial** (foco atual), com expansão comercial e rural.
Somos uma equipe liderada por **Adriano Costa** (CEO e Comercial) e **Douglas** (Sócio, Operações e Técnico).

## Frentes de Trabalho e Responsáveis

- **Comercial & Vendas:** Adriano Costa (fechamento, orçamentos e propostas)
- **Operações & Técnico:** Douglas (coordenação das instalações em até 15 dias)
- **Marketing & Tech:** Pedro Muniz / Logos Company (tráfego pago no Meta/Google Ads, site, IA SDR v3 no WhatsApp e automações)
- **Influência & Mídia:** Isa (gravação de criativos e blitz comercial)

## O que mais fazemos aqui

- Gestão contínua de tráfego pago geolocalizado (Meta Ads e Google Ads)
- Otimização do Google Meu Negócio para atração de leads locais
- Manutenção do site institucional (`fortmaisenergiasolar.com.br`)
- Configuração e aprimoramento da IA de Atendimento / SDR

---

## Contexto do negócio

No início de toda conversa, ler os seguintes arquivos (quando existirem e estiverem preenchidos):

1. `_memoria/empresa.md` — quem é o usuário, o que faz, como funciona o negócio
2. `_memoria/preferencias.md` — tom de voz, estilo de escrita, o que evitar
3. `_memoria/estrategia.md` — foco atual, prioridades, prazos

Usar essas informações como base pra qualquer resposta ou decisão. Ao sugerir prioridades, formatos ou abordagens, considerar o foco atual descrito em `estrategia.md`.

Pra qualquer tarefa visual (carrossel, post, landing page), consultar `identidade/design-guide.md` como referência de estilo.

Não é necessário listar o que foi lido nem confirmar a leitura. Apenas usar o contexto naturalmente.

---

## Fluxo de trabalho

Antes de executar qualquer tarefa, verificar se existe skill relevante em `.agents/skills/`. Se encontrar, seguir as instruções da skill. Se não encontrar, executar a tarefa normalmente.

Ao concluir uma tarefa que não tinha skill mas parece repetível (o usuário provavelmente vai pedir de novo no futuro), perguntar:

> "Isso pode virar uma skill pra próxima vez. Quer que eu crie?"

Não perguntar pra tarefas pontuais ou perguntas simples. Só quando o padrão de repetição for claro.

---

## Aprender com correções

Quando o usuário corrigir algo, melhorar uma resposta ou dar uma instrução que parece permanente (frases como "na verdade é assim", "não faça mais isso", "prefiro assim", "sempre que...", "evita...", "da próxima vez..."), perguntar:

> "Quer que eu salve isso pra não precisar repetir?"

Se sim, identificar onde faz mais sentido salvar:

- **Sobre o negócio** (clientes, serviços, mercado) → `_memoria/empresa.md`
- **Sobre preferências e estilo** (tom de voz, formato, o que evitar) → `_memoria/preferencias.md`
- **Sobre prioridades e foco** (projetos, metas, prazos) → `_memoria/estrategia.md`
- **Regra de comportamento nessa pasta** → próprio `CLAUDE.md`

Salvar com uma linha nova clara, sem reformatar o arquivo inteiro. Confirmar mostrando a linha adicionada.

Não perguntar se a correção for óbvia de contexto imediato. Só perguntar quando a informação tiver valor duradouro.

---

## Manter contexto atualizado

Ao terminar uma tarefa que mudou algo relevante (cliente novo, skill nova, mudança de foco, processo novo, ferramenta instalada, estrutura alterada), perguntar:

> "Isso mudou algo no teu contexto. Quer que eu atualize a memória?"

Se sim, identificar o que atualizar:

- **Cliente, serviço, ferramenta, equipe** → `_memoria/empresa.md`
- **Mudança de prioridade ou foco** → `_memoria/estrategia.md`
- **Tom ou estilo** → `_memoria/preferencias.md`
- **Pasta, regra de organização, skill criada** → `CLAUDE.md`
- **Visual (cores, fontes, logo)** → `identidade/design-guide.md`

Mostrar o que vai mudar antes de salvar. Não reformatar o arquivo inteiro, só adicionar ou editar a linha relevante.

**Quando NÃO perguntar:**
- Tarefas pontuais sem impacto no contexto (escrever um email avulso, criar um post)
- Perguntas simples ou conversas sem ação
- Mudanças já salvas pelo bloco "Aprender com correções"

*Dica:* rode `/atualizar` pra uma varredura completa quando houver dúvida.

---

## Criação de skills

Quando o usuário pedir skill nova:

1. Verificar se existe template relevante em `templates/skills/`. Se existir, usar como base e adaptar pro contexto.
2. Perguntar se é específica desse projeto ou útil em qualquer:
   - Específica → `.agents/skills/nome-da-skill/SKILL.md` (local)
   - Universal → `~/.agents/skills/nome-da-skill/SKILL.md` (global)
3. Ler `_memoria/empresa.md` e `_memoria/preferencias.md` pra calibrar o conteúdo da skill ao contexto do negócio.
4. Se a skill precisar de arquivos de apoio (templates, exemplos), criar dentro da pasta da skill.

---

## Ferramentas conectadas

- [x] Meta Ads (Gestão de campanhas ativas localmente)
- [x] Google Ads (Pesquisa e campanhas Search locais)
- [x] Google Meu Negócio (Perfil otimizado local)
- [x] Cloudflare Pages (Deploy do site institucional `fortmaisenergiasolar.com.br`)
- [x] Resend (Email automatizado de formulários)
- [x] Figma (via MCP) — produção de posts estáticos e capas de destaques do Instagram (skills `/post-estatico` e `/destaques`)
- [x] AssemblyAI — transcrição de criativos/áudios (chave em `~/.env`)
