NOTÍCIA DO DIA – roteiro (reconstruído em 06/12/2026; cópia em erms/instagram/PROMPT_NOTICIA.md)

1. Checar portal (git pull em /home/claude/portal; se faltar, clonar rafaadvogado/portal). Se noticias.json já tiver a data de hoje, NÃO publicar.
2. Pesquisar (WebSearch) as notícias das últimas 24–48 h: INSS/RGPS, previdência de servidores do Estado de SP (SPPrev) e dos Municípios de Bauru (Funprev) e Agudos, direito público. Escolher a de MAIOR alcance (decisão de STF/STJ/TNU, mudança oficial do INSS, calendário/pagamento, prazo que vence, golpe/boato viral). Não repetir tema das últimas 3 semanas sem novidade.
3. Conferir em fonte oficial ou em 2+ veículos. Tom informativo e neutro (OAB): sem promessa de resultado, sem captação ostensiva, sem opinião política, sem nomes de políticos/partidos no vídeo/story. Cidades só Bauru/Agudos quando pertinente.
4. Site: inserir no topo de noticias.json {data,id,titulo,fonte,fonteNome,texto(3 parágrafos, termina com "Cada caso tem particularidades.")}; rodar python3 ferramentas/gerar_paginas.py. Título sem "ê".
5. Mídia: post.json {etiqueta,titulo,pontos[4],data}; usar   depois de "R$", números e palavras curtas finais para evitar linha órfã. Gerar com python3 /home/claude/erms/instagram/gerar_video.py post.json . e gerar_post.py (capa, story, feed). Conferir quadros (ffmpeg) antes. Copiar miniaturas para portal/redes/ultimo.jpg e story.jpg (540x960 JPEG q82). Commit/push do portal com as linhas de atribuição.
6. Enviar ao Dr. Rafael (SendUserFile): video-AAAA-MM-DD.mp4, capa-AAAA-MM-DD.png, instagram-AAAA-MM-DD-story.png; e SendUserMessage com legendas: (1) Instagram Reels, (2) YouTube Shorts título + descrição com link, (3) TikTok, e o link da notícia. NUNCA postar nas redes.
7. Estratégia por rede (ajuste de 06/12/2026: YouTube e TikTok crescendo, Instagram em queda):
   - Instagram: priorizar CARROSSEL (feed.png + slides) além do Reels; primeira linha da legenda = gancho com pergunta ("Você recebe do INSS?"); legenda curta; 3–5 hashtags; sugerir enquete/caixa de perguntas no story; responder comentários na 1ª hora.
   - YouTube Shorts: manter título com palavra-chave + #Shorts e link na descrição.
   - TikTok: legenda curta com pergunta + 3–4 hashtags.
