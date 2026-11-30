# Componentes do HUB Diagnóstico

Trechos de HTML prontos. Todos dependem de `assets/hub.css`. Copie o trecho, troque o texto, mantenha as classes.

## Sumário
- **Estrutura de página:** NavBar, Hero, Card, SectionHeader, StatCard
- **Ações:** Button, MeetingButton
- **Conteúdo:** QuestionCard, ScriptBox, WhatsAppMessage, InsightBox, Tip
- **Formulários:** FormField, ChecklistItem, TrackerRow
- **Sessão:** PhaseBanner, SessionPhases, TimerFloat, PresentationMode
- **Retorno ao usuário:** Loading, StatusToast

## Estrutura de página

### NavBar

Barra superior navy fixa: marca, abas e timer. Uma por app. Aba ativa = `mid`.

```html
<div id="nav"><div class="nav-inner">
  <div class="nav-brand">Diagnóstico <span>com IA</span></div>
  <div class="nav-tabs">
    <button class="tab active">🏠 Início</button><button class="tab">📱 Prospectar</button><button class="tab">🎯 Sessão</button><button class="tab">📋 Formulário</button><button class="tab">📄 Plano PDF</button>
  </div>
  <div class="nav-timer">00:00</div>
</div></div>
```

### Hero

Faixa de abertura navy→blue com brilho âmbar. Uma vez, no topo da página inicial. Só "com IA" em `accent`.

```html
<div class="hero">
  <div class="hero-glow"></div>
  <div class="eyebrow">Sistema Completo de Atendimento</div>
  <h1 class="hero-title">Diagnóstico de Marketing <span>com IA</span></h1>
  <p class="hero-sub">Luiz Antonio Machado · Ex-Superintendente Coca-Cola · Professor de Marketing · Consultor com IA</p>
</div>
```

### Card

`card` branco para todo bloco de conteúdo; `card-dark` navy para barras laterais. Sempre comece o `card` com um SectionHeader. Organize em `.grid2`/`.grid3`.

```html
<div class="grid2">
  <div class="card" style="margin:0">
    <div class="section-hd hd-gold">💰 Meta: Primeiros R$1.000</div>
    <p style="font-size:.88rem;line-height:1.65;color:var(--gray)"><strong style="color:var(--text)">Prioridade 1</strong> — Diagnóstico de Marketing com IA<br>2 sessões × R$500 = R$1.000</p>
  </div>
  <div class="card-dark" style="margin:0">
    <div class="card-dark-title">🏢 Cliente</div>
    <label class="lbl" style="color:rgba(255,255,255,.5);margin-top:0">Empresa</label>
    <input placeholder="Nome da empresa">
  </div>
</div>
```

### SectionHeader

Faixa em degradê que abre o card. A cor diz o assunto (ver SKILL.md).

```html
<div class="section-hd hd-blue">🗺 Fluxo Completo da Sessão</div>
<div class="section-hd hd-gold">📱 Scripts WhatsApp — Prospecção</div>
<div class="section-hd hd-green">⚡ Acesso Rápido</div>
<div class="section-hd hd-purple">✨ Resultado da Análise</div>
<div class="section-hd hd-teal">🎙 Transcrição</div>
<div class="section-hd hd-red">🔴 Sobre o Marketing Atual</div>
```

### StatCard

Número grande em serifa + legenda. Sempre três, em `.grid3`.

```html
<div class="grid3">
  <div class="stat-card"><div class="stat-num">R$500</div><div class="stat-label">por sessão de 2h</div></div>
  <div class="stat-card"><div class="stat-num">3</div><div class="stat-label">vagas por mês</div></div>
  <div class="stat-card"><div class="stat-num">0</div><div class="stat-label">sessões realizadas</div></div>
</div>
```

## Ações

### Button

`btn-blue` ação principal (uma por grupo) · `btn-gold` prospecção/dinheiro · `btn-green` entregar/PDF · `btn-wpp` abrir WhatsApp (sempre com 💬) · `btn-outline` voltar/secundário · `btn-sm` em áreas densas. Agrupe em `.btn-row`.

```html
<div class="btn-row" style="margin-top:0">
  <button class="btn btn-blue">🎯 Iniciar Sessão</button>
  <button class="btn btn-gold">📱 Prospectar</button>
  <button class="btn btn-green">📄 Gerar PDF</button>
  <button class="btn btn-outline">← Voltar</button>
</div>
<div class="btn-row">
  <button class="btn btn-blue btn-sm">📋 Copiar</button>
  <button class="btn btn-wpp btn-sm">💬 Abrir WhatsApp</button>
  <button class="btn btn-outline btn-sm">+ Adicionar contato</button>
  <button class="btn btn-blue" disabled>🤖 Gerar Análise com IA</button>
</div>
```

### MeetingButton

Botões compactos da barra escura de reunião (`#mbar`). Cores das próprias ferramentas — só para elas.

```html
<div id="mbar">
  <span class="mbar-label">Reunião</span>
  <button class="mbtn meet">📹 Google Meet</button>
  <button class="mbtn zoom">📹 Zoom</button>
  <div class="msep"></div>
  <span class="mbar-label">Transcrição</span>
  <button class="mbtn otter" style="background:#0d9488">🎙 TacTiq</button>
  <div class="msep"></div>
  <button class="mbtn form">📋 Formulário Cliente</button>
</div>
```

## Conteúdo

### QuestionCard

Pergunta ou fala roteirizada com régua colorida à esquerda. Cor igual à do SectionHeader da seção. Falas entre aspas. É o único lugar onde a régua lateral é usada.

```html
<div class="qcard"><div class="qlabel">P1</div>Qual é o seu produto ou serviço principal? Quem é seu cliente ideal?</div>
<div class="qcard red"><div class="qlabel red">P4</div>Como seus clientes te encontram hoje?</div>
<div class="qcard gold"><div class="qlabel gold">P7</div>Quem são seus principais concorrentes?</div>
<div class="qcard green"><div class="qlabel green">❓ Pergunta de abertura</div>"O que você mais quer resolver no seu marketing hoje? Me conta com suas palavras, sem filtro."</div>
```

### ScriptBox

Texto pronto para copiar (follow-up, prompt, e-mail). Preserva quebras de linha.

```html
<div class="script-box"><button class="copy-btn">📋 Copiar</button>Olá, [Nome]! Passando para agradecer pela sessão de hoje.
Segue o seu plano de ação em PDF.
Qualquer dúvida, estou por aqui.</div>
```

### WhatsAppMessage

Script de WhatsApp: rótulo de versão em maiúsculas + caixa verde + Copiar / Abrir WhatsApp. `[Nome]` marca o que personalizar.

```html
<div class="version-label">VERSÃO 2 — Pessoal e Direta</div>
<div class="wpp-msg">Oi, [Nome]! Como você está?
Estou com uma novidade e pensei em você.
R$500. Uma tarde. Um plano concreto. Faz sentido pra você agora?</div>
<div class="btn-row" style="margin-top:0">
  <button class="btn btn-blue btn-sm">📋 Copiar</button>
  <button class="btn btn-wpp btn-sm">💬 Abrir WhatsApp</button>
</div>
```

### InsightBox

Parágrafo em itálico com a experiência pessoal do consultor (Coca-Cola, sala de aula).

```html
<div class="insight-box">"Na Coca-Cola, víamos esse padrão quando a marca falava de si mesma e não do cliente. O primeiro passo é inverter a mensagem."</div>
```

### Tip

Dica âmbar com abertura em negrito (💡 Dica:). No máximo uma por fase.

```html
<div class="tip"><strong>💡 Dica:</strong> Deixe o cliente falar. Quanto mais ele fala, mais precisa será a análise.</div>
```

## Formulários

### FormField

Rótulo cinza em maiúsculas + campo. Placeholder mostra um exemplo (`Ex: Estética`, `R$ 18.000`). Pares em `.grid2`.

```html
<div class="grid2">
  <div><label class="lbl" style="margin-top:0">Empresa</label><input placeholder="Nome da empresa"></div>
  <div><label class="lbl" style="margin-top:0">Meta 30 dias</label><input placeholder="R$ 18.000"></div>
</div>
<label class="lbl">Anotações da abertura</label>
<textarea placeholder="O que o cliente respondeu? Qual é a principal dor?" style="min-height:64px"></textarea>
```

### ChecklistItem

Linha com caixa de seleção; o texto risca quando marcado. Uma ação por linha, começando com verbo no infinitivo.

```html
<div class="check-item"><input type="checkbox" id="a" checked><label for="a">Listar 10 contatos donos de negócio</label></div>
<div class="check-item"><input type="checkbox" id="b" checked><label for="b">Enviar script WhatsApp (aba Prospectar)</label></div>
<div class="check-item"><input type="checkbox" id="c"><label for="c">Enviar formulário pré-sessão ao cliente</label></div>
<div class="check-item"><input type="checkbox" id="d"><label for="d">Abrir reunião Google Meet / Zoom</label></div>
```

### TrackerRow

Nome + status + notas. Status em minúsculas — contatos: novo, enviado, respondeu, fechado; sessões: prospecto, agendado, realizado, pago.

```html
<div class="tracker-row"><span class="tracker-name">Clínica Bella</span><span class="tracker-status"><select><option>agendado</option></select></span><span class="tracker-notes"><input placeholder="Notas"></span></div>
<div class="tracker-row"><span class="tracker-name">Padaria Pão Nosso</span><span class="tracker-status"><select><option>pago</option></select></span><span class="tracker-notes"><input value="Sessão sexta 14h"></span></div>
```

## Sessão

### PhaseBanner

Abre cada fase da sessão: título, objetivo e pílula de tempo. `pb-blue` Abertura · `pb-gold` Diagnóstico · `pb-purple` Análise IA · `pb-green` Plano PDF.

```html
<div class="phase-banner pb-blue" style="margin-bottom:.6rem"><div><h2>Abertura e Rapport</h2><div class="pb-sub">Crie conexão e alinhe expectativas</div></div><span class="time-pill">0–15 min</span></div>
<div class="phase-banner pb-gold" style="margin-bottom:.6rem"><div><h2>Diagnóstico Estratégico</h2><div class="pb-sub">Faça as perguntas e anote</div></div><span class="time-pill">15–50 min</span></div>
<div class="phase-banner pb-purple" style="margin-bottom:.6rem"><div><h2>Análise ao Vivo com IA</h2><div class="pb-sub">Gere a análise na frente do cliente</div></div><span class="time-pill">50–80 min</span></div>
<div class="phase-banner pb-green"><div><h2>Plano de Ação em PDF</h2><div class="pb-sub">Gere, revise e envie</div></div><span class="time-pill">80–110 min</span></div>
```

### SessionPhases

Lista lateral das 5 fases num `card-dark` de 260px. Estados `active` e `done`.

```html
<div class="card-dark" style="margin:0;max-width:260px">
  <div class="card-dark-title">📋 Fases</div>
  <div class="sphase done"><span>🤝</span> Abertura<span class="sphase-time">0–15</span></div>
  <div class="sphase active"><span>🔍</span> Diagnóstico<span class="sphase-time">15–50</span></div>
  <div class="sphase"><span>🤖</span> Análise IA<span class="sphase-time">50–80</span></div>
  <div class="sphase"><span>📄</span> Plano PDF<span class="sphase-time">80–110</span></div>
  <div class="sphase"><span>🎯</span> Encerramento<span class="sphase-time">110–120</span></div>
</div>
```

### TimerFloat

Faixa fixa no topo com o relógio da sessão e Iniciar/Pausar/Zerar.

```html
<div id="timer-float">
  <div class="tf-time">00:45</div>
  <div class="tf-fase">🎯 Sessão em andamento</div>
  <div class="tf-btns">
    <button style="background:#16a34a;color:#fff">▶</button><button style="background:#64748b;color:#fff">⏸</button><button style="background:#374151;color:#fff">↺</button><button style="background:var(--accent);color:var(--navy)">📋 Perguntas</button>
  </div>
</div>
```

### PresentationMode

Tela cheia navy (`#modo-apres`, adicione `ativo`) com uma pergunta por vez em serifa grande, para compartilhar na chamada.

```html
<div style="background:var(--navy);padding:24px;font-family:'DM Sans',sans-serif">
  <div id="ma-header" style="margin-bottom:1rem"><div id="ma-fase">🔍 Diagnóstico · Sobre o Negócio</div><div id="ma-timer">18:20</div></div>
  <div id="ma-card" style="min-height:140px;padding:1.6rem 2rem"><div id="ma-categoria" style="color:var(--accent)">Pergunta 1 de 11</div><div id="ma-pergunta">Qual é o seu produto ou serviço principal? Quem é seu cliente ideal?</div></div>
  <div id="ma-nav" style="margin-top:1rem"><button id="ma-btn-ant">← Anterior</button><span id="ma-progresso">1 / 11</span><button id="ma-btn-prox">Próxima →</button></div>
</div>
```

## Retorno ao usuário

### Loading

Spinner + gerúndio ("Analisando..."). Oculto por padrão; mostre com `display:flex` e desabilite o botão que disparou.

```html
<div class="loading" style="display:flex"><div class="spin"></div> Analisando...</div>
```

### StatusToast

Aviso navy no canto inferior direito: ✅ + o que aconteceu ("Versão 1 copiada!"). `#status-bar`, `display:block` por alguns segundos.

```html
<div id="status-bar" style="display:block">✅ Versão 1 copiada!</div>
```
