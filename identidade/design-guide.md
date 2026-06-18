# Identidade visual

> Como a marca aparece em tudo que o MazyOS gera.
> As skills de conteúdo, carrossel e post leem esse arquivo antes de criar qualquer visual.

---

## Cores
- **Fundo principal:** Escuro/Sleek (estilo Dark Mode premium para tecnologia/energia sustentável)
- **Cor de destaque / CTA:** Amarelo/Dourado solar vibrante (representando luz solar e energia)
- **Texto principal:** Branco e cinza claro para alta legibilidade em fundo escuro
- **Fundo alternativo / cards:** HSL Tailored Dark Gray (cinza muito escuro com leve transparência/glassmorphism)
- **Cor proibida:** Vermelho puro, azul básico desbotado ou qualquer combinação que descaracterize a seriedade da marca.

---

## Tipografia
- **Títulos e destaques:** Plus Jakarta Sans (Google Fonts)
- **Corpo, subtítulos e botões:** Inter (Google Fonts)
- **Peso do título:** Bold / Extra Bold (700-800)

---

## Estilo geral
- Estilo moderno, limpo e premium.
- Micro-animações suaves e transições elegantes (usando GSAP + ScrollTrigger).
- Uso sutil de gradientes solares (laranja, amarelo e dourado) para botões e CTAs.

---

## Elementos-chave
- **Bordas:** Finas e sutis em tons de cinza escuro ou com leve brilho (glow) dourado em elementos ativos.
- **Border-radius dos cards:** 12px a 16px (cantos arredondados modernos).
- **Botões:** Arredondados com hover animado, gradiente solar ativo e sombra de destaque.
- **Sombras:** Sombras internas suaves ou glows solares sutis (drop-shadow com blur dourado para CTAs).

---

## O que NUNCA fazer
- Nunca usar cores berrantes desalinhadas com o tom solar.
- Nunca usar fontes padrão como Times New Roman ou Comic Sans.
- Nunca deixar imagens e cards desalinhados ou sem espaçamento responsivo.

---

## Logo
- **Arquivo:** `identidade/logo.png` (Favicon oficial e marca integrados)
- **Versão pra fundo escuro:** Logo com fundo transparente oficial.
- **Onde usar:** Header de propostas, slide final de carrosséis (CTA), rodapé do site institucional.
- **Tamanho sugerido:** Largura de 120px a 200px nos componentes HTML/Astro.

---

## Observações adicionais
- O site oficial é desenvolvido em Astro 5 + React + Tailwind CSS 3 e hospedado no Cloudflare Pages.
- O Favicon atual foi otimizado (256x256, 70KB, fundo preto removido).

---

## Geração de Imagens para GMB (Produtos e Posts)

Sempre que for gerar capas de produto ou criativos para o Google Meu Negócio, siga o prompt de referência abaixo (adaptando o fundo e o texto conforme o serviço/localidade):

> "Gere uma imagem quadrada (1:1) para capa de produto no Google Meu Negócio, seguindo a mesma identidade visual e acabamento da anterior. 
> 
> *   **Fundo:** Foto profissional e limpa mostrando placas solares instaladas em [inserir contexto do produto, ex: telhado residencial/fazenda], sob o céu azul de Goiás.
> *   **Paleta de cores:** Azul marinho profundo, branco e laranja.
> *   **Texto central:** Em letras grandes, ultra-negritas e sem serifa: '[Texto principal, ex: Instalação de Placas]' em branco, e o texto '[Destaque local/serviço, ex: em Goianira]' destacado dentro de um bloco retangular laranja com texto branco.
> *   **Logo:** Incorpore a logo da Fort+ centralizada no topo da imagem.
> *   **Estilo:** Visual corporativo de alta qualidade, limpo e direto, idêntico ao padrão profissional da imagem de referência."

---

## Formatos de Social Media (Figma / posts)

Dimensões padrão pra produção no Figma (via MCP) e qualquer arte de rede:

| Peça | Dimensão | Observação |
|------|----------|------------|
| Post de feed (4:5) | 1080 x 1350 | Formato principal, ocupa mais tela |
| Post quadrado / GMB (1:1) | 1080 x 1080 | Google Meu Negócio e grid |
| Story / Reel cover | 1080 x 1920 | Zona segura: evitar 250px do topo e da base (UI do app) |
| Capa de destaque (highlight) | 1080 x 1920 | Elemento importante DENTRO do círculo central (~1080x1080), respiro 220px nas laterais |

### Duas direções visuais (escolher por canal)

1. **Dark premium solar (institucional / feed / destaques):** fundo escuro, destaque dourado/solar, Plus Jakarta Sans nos títulos, Inter no corpo. É a direção-mãe da marca. Usar em conteúdo de autoridade, educação e oferta no feed.
2. **Claro local (GMB / cidades):** azul marinho + branco + laranja, com foto real de placas instaladas (ver seção GMB acima). Usar em peças geolocalizadas e prova social de obra.

Manter a logo e a legibilidade em ambas. Nunca misturar as duas paletas na mesma peça.
