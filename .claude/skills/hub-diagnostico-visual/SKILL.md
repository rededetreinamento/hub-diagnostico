---
name: hub-diagnostico-visual
description: Identidade visual e tom de voz do HUB Diagnóstico de Marketing com IA (Luiz Antonio Machado / LacerdaConsulting) — azul-marinho e âmbar, DM Serif Display + DM Sans, cards com faixas em degradê, emojis como ícones e textos em português direto e consultivo. Use sempre que for criar ou alterar qualquer página, ferramenta HTML, aba nova do HUB, formulário, roteiro de sessão, script de WhatsApp, proposta, one-pager, landing page ou Plano de Ação em PDF para o Diagnóstico de Marketing com IA ou para clientes da mentoria, mesmo que o pedido não diga "design system", "identidade visual" ou "HUB" — basta ser material do Diagnóstico ou da LacerdaConsulting que deva parecer da mesma família.
---

# HUB Diagnóstico — identidade visual

O HUB é o painel que o Luiz deixa aberto durante a sessão de 2h com o cliente. O visual tem que transmitir **um kit de executivo sênior**: organizado, rápido, caloroso. Não deve parecer um painel de tecnologia. Tudo o que for criado com esta skill precisa parecer da mesma família do `HUB_Diagnostico_Marketing.html`.

## Arquivos desta skill

| Arquivo | Quando abrir |
|---|---|
| `assets/hub.css` | Sempre que montar uma página. É a folha de estilo original do HUB, sem alterações, com algumas classes extraídas no fim (`.hero`, `.phase-banner`, `.time-pill`, `.eyebrow`, `.version-label`). |
| `references/componentes.md` | Antes de escrever o HTML: trechos prontos dos 21 componentes, com quando usar cada um. |
| `references/tokens.json` | Para conferir um valor exato (cor, tamanho, raio, sombra) ou usar a identidade fora do HTML (planilha, slide, Canva). |
| `assets/plano-de-acao.html` | Para gerar um Plano de Ação de Marketing (o PDF entregue ao cliente). |
| `scripts/montar_pagina.py` | Para transformar o miolo da página num arquivo HTML único, que abre sozinho. |

## Como trabalhar

1. **Entenda o que é a peça**: uma página ou aba nova do HUB, uma ferramenta solta, um documento para o cliente (PDF) ou só um texto (script de WhatsApp, e-mail). Para quem é só texto, siga apenas a seção "Tom de voz".
2. **Monte com os componentes existentes.** Abra `references/componentes.md`, escolha os blocos e troque só os textos. Não invente estilos novos se já existe um componente que resolve; isso é o que mantém a família visual coerente. Se realmente faltar algo, crie usando apenas as cores, raios e sombras de `tokens.json`.
3. **Gere um arquivo único.** Escreva o miolo num arquivo e rode:
   ```bash
   python3 <pasta-da-skill>/scripts/montar_pagina.py miolo.html Nome_Descritivo.html --titulo "Título" [--nav] [--js script.js]
   ```
   O CSS vai embutido, então o arquivo funciona no Mac, no iPhone ou enviado por WhatsApp. Ao editar o próprio `HUB_Diagnostico_Marketing.html`, não use o script: acrescente o HTML dentro do arquivo, reaproveitando as classes que já estão no `<style>` dele.
4. **Plano de Ação em PDF**: copie `assets/plano-de-acao.html`, preencha os `{{CAMPOS}}`, apague seções sem conteúdo e mantenha o botão "🖨 Salvar como PDF" (some na impressão).
5. **Confira antes de entregar**: textos em português do Brasil, um emoji por rótulo, cores no significado certo (tabela abaixo), contraste (abaixo).
6. **Onde salvar**: no Mac do Luiz, salve em `~/Library/Mobile Documents/com~apple~CloudDocs/Claude/arquivosgerados/` com nome descritivo (ex.: `Plano_Marketing_Clinica_Bella.html`). Fora do Mac (sessão na nuvem), salve na pasta de trabalho e diga o caminho.

## Cores — cada uma tem um significado

Fundo da página `bg` (#f8faff); conteúdo em cards `white`; estrutura (barra superior, barra lateral, modo apresentação, cabeçalho do PDF) em `navy` (#0d1b35). Texto `text` (#1e293b); texto secundário `gray` (#64748b).

| Cor | Hex | Significa | Onde aparece |
|---|---|---|---|
| `mid` | #2563eb | ação principal, processo | `btn-blue`, aba ativa, foco, `hd-blue`, números |
| `accent` | #f59e0b | a assinatura da marca | "com IA", timers, eyebrows, botão Modo Sessão — sempre sobre `navy` e com texto `navy` em cima |
| `gold` | #d97706 | prospecção e dinheiro | `btn-gold`, `hd-gold`, metas, scripts de venda |
| `green2` | #16a34a | entrega e resultado | `btn-green`, fase do PDF, objetivos |
| `purple` | #7c3aed | análise com IA | `hd-purple`, `pb-purple` |
| `teal` | #0d9488 | transcrição e ferramentas | `hd-teal`, TacTiq |
| `red` | #dc2626 | problemas do marketing atual | `qcard red`, `hd-red` |

- Degradês só nos pares já existentes: o tom `-deep` para o tom base (`gold-deep` → `gold`, etc.), e `navy` → `blue` na abertura. Não crie degradês novos (principalmente azul→roxo).
- Cores do Meet, Zoom e WhatsApp só nos botões que abrem essas ferramentas.
- **Contraste**: branco sobre `gold`, `green2`, `teal` e Zoom só funciona em negrito (os botões já são 700). Branco sobre o verde do WhatsApp é fraco (2:1): mantenha o rótulo curto, em negrito e com 💬. Nunca use `accent`, `gold` ou `green2` como cor de texto sobre fundo claro.

## Tipografia

- **DM Serif Display** (nunca em negrito): títulos, nomes, números grandes, timers. Ex.: título da abertura 1.9rem; número do StatCard 2.2rem; título de fase 1.3rem.
- **DM Sans** (400/600/700/800): todo o resto. Corpo 0.9rem com entrelinha 1.55; scripts 0.88rem/1.65; botões 0.88rem 700.
- Maiúsculas espaçadas só pelas classes `eyebrow`, `lbl` e `qlabel`; não digite texto em CAIXA ALTA no corpo.
- Marca em texto (não existe arquivo de logo): `Diagnóstico <span>com IA</span>` na classe `nav-brand`, com "com IA" em âmbar. Não desenhe um logo.

## Forma, espaço e profundidade

- Cantos crescem com a superfície: 6px botões de ferramenta · 8px campos e dicas · 9px botões · 10px caixas e faixas · 14px cards · 16px abertura · 99px pílulas.
- Profundidade por sombra suave (`0 2px 16px rgba(0,0,0,.07)` nos cards), não por bordas.
- Cards com padding 1.4rem × 1.6rem e 1.2rem de distância entre si; grades `.grid2`/`.grid3` com 1rem, que viram uma coluna abaixo de 700px. Largura máxima 1200px.
- Movimento curto: transições de 0.15–0.18s, entrada de página com fade de 0.3s.

## Tom de voz

- **Português do Brasil**, tratando por *você*. Scripts falam em primeira pessoa pelo Luiz ("Fui Superintendente na Coca-Cola por 13 anos…").
- **Direto, consultivo, concreto.** Frases curtas, número na frente: "R$500. Uma tarde. Um plano concreto." Prometa ação, não teoria: "Não é teoria — é o que fazer na semana que vem."
- Títulos de seção em Iniciais Maiúsculas ("Fluxo Completo da Sessão"); botões e corpo em frase normal ("Próxima fase →").
- Campos a personalizar entre colchetes: `[Nome]`. Exemplos em placeholder: `Ex: Estética`, `R$ 18.000`.
- Dinheiro: `R$500` em números de destaque e scripts; `R$ 18.000` em exemplos de formulário. Tempo com travessão curto: `0–15 min`.
- **Emojis são os ícones**: um no começo de cada aba, faixa de seção e botão, dizendo a função (🎯 sessão · 📱 prospectar · 📄 PDF · 🤖 IA · 💬 WhatsApp · 📋 copiar/formulário · 💡 dica · ✅ confirmação). Nunca use uma fileira de emojis como enfeite e não troque por biblioteca de ícones.
- Credenciais do Luiz quando couber: Ex-Superintendente Coca-Cola · Professor de Marketing · Consultor com IA. Oferta: sessão de 2h, R$500, 3 vagas por mês, plano em PDF na hora.

## Erros a evitar

- Inventar um componente novo quando um existente resolve, ou mudar valores (raio 14px não vira 12px).
- Usar a régua colorida à esquerda (`qcard`) como estilo genérico de card — ela é só para perguntas e falas.
- Fundo escuro na página inteira (o `navy` é só para estrutura) ou cards sem SectionHeader.
- Fontes como Inter/Roboto, degradês fora dos pares, cores fora do `tokens.json`.
- Texto em inglês ou em tom de "tech startup".
