---
titulo: Cobaltium - New Browser for Vita (Alpha)
categoria: ferramentas
subcategoria: apps
grupo: Em andamento
data: '2026-12-21 01:04:42'
novidade: Release
versao: v0.18
tag: Homebrew · Chromium · PS Vita
status: v0.18 · Alpha
autor: Wolff's Room
autor_url: https://github.com/WolffsRoom
resumo: Novo navegador experimental para PS Vita com Chromium/Blink, abas e controles nativos.
chamada: Depois da votação da comunidade, chegou o **Cobaltium**, um novo navegador para PS Vita baseado em Chromium! Conheça a primeira alpha pública.
notificacao_titleid: VTBR00001
icone_download: icon0.png
capa: capa.png
capturas:
- new-tab.png
- tabs.png
- settings.png
- history.png
- downloads.png
- google-images.png
- youtube-tv.png
- netflix.png
- reddit.png
- vitadb.png
- github-profile.png
- github-release.png
- wolffsroom-site.png
- wolffsroom-store.png
ficha:
  Plataforma: PS Vita / PS TV
  Versão: v0.18 Alpha
  Engine: Chromium Blink / V8 (Cobalt 27 · Starboard 18)
  Title ID: VTBR00001
  Idiomas: Português (Brasil) e inglês
  Requisito: kubridge
links:
  Baixar VPK: https://github.com/WolffsRoom/Cobaltium/releases/download/v0.18/Cobaltium.vpk
fontes:
  GitHub (PS Vita): https://wolffsroom.github.io/WolffsStore/WolffsRoom/Cobaltium/
  Releases (PS Vita): https://wolffsroom.github.io/WolffsStore/WolffsRoom/Cobaltium/releases/
  GitHub: https://github.com/WolffsRoom/Cobaltium
  Notas da release v0.18: https://github.com/WolffsRoom/Cobaltium/releases/tag/v0.18
clock:
  CPU / GPU: 444 MHz / 222 MHz (automático)
downloads:
- tipo: vpk
  nome: Cobaltium (VPK)
  url: https://github.com/WolffsRoom/Cobaltium/releases/download/v0.18/Cobaltium.vpk
  arquivo: Cobaltium.vpk
  versao: '0.18'
  titleid: VTBR00001
  tamanho: 45194360
  instrucoes: https://wolffsroom.github.io/WolffsStore/WolffsRoom/Cobaltium/releases/
---

E aí, pessoal! Wolff aqui.

O Cobaltium chegou! Um navegador experimental desenvolvido para o PlayStation Vita, utilizando o motor Blink do Chromium e o V8 por meio do Cobalt 27 (Starboard 18), executado nativamente no console.

Esta é a primeira versão alpha pública do projeto. Ainda há muito a melhorar, mas você já pode explorar a Web com uma interface adaptada ao Vita, navegação por abas e controles nativos.

## Destaques

- Renderização Blink, JavaScript com V8, HTTPS, cookies e armazenamento local.
- Até oito abas com miniaturas e restauração da sessão.
- Barra de endereço com teclado do sistema, histórico, favoritos e gerenciador de downloads.
- Busca por Google, Bing, DuckDuckGo ou Ecosia.
- Navegação por touchscreen, cursor no analógico esquerdo e seleção de links pelo direcional.
- Bloqueio de anúncios e rastreadores, modo Lite e opção de desativar JavaScript.
- Reprodução de áudio; suporte experimental a vídeo H.264/AAC, ainda em validação no console.
- Interface em português brasileiro e inglês.

## Novidades da v0.18

- Modo de memória ampliado: cerca de 365 MB de RAM acessível ao aplicativo. A memória disponível para páginas passou de aproximadamente 98 MB para 206 MB nos testes em emulador com limites de hardware.
- Tratamento de páginas que excedem a memória, com aviso e opção de tentar novamente.
- Recuperação de falhas sem reabrir automaticamente a página que provocou o crash, preservando as demais abas.
- Serviços do Google recebem a identificação de navegador móvel atual para evitar interfaces básicas antigas.
- Correção de falha relacionada à criação e descarte de contextos gráficos, áudio com limitador suave e melhorias na alocação de memória.

## Requisitos e instalação

- 1. PS Vita ou PS TV com HENkaku / Ensō.
- 2. Instale o plugin [kubridge](https://github.com/bythos14/kubridge): copie o arquivo `kubridge.skprx` para `ur0:tai/`, registre-o na seção KERNEL (identificada por um asterisco antes de KERNEL) do arquivo `ur0:tai/config.txt` e reinicie o console.
- 3. Instale o VPK completo do Cobaltium pela Wolff's Store ou pelo VitaShell.
- 4. Abra o navegador pela LiveArea. O primeiro carregamento pode demorar devido à compilação de shaders.

## Atenção: versão alpha

O navegador ainda pode apresentar lentidão, falhas de compatibilidade e crashes. Páginas pesadas podem exceder a memória do Vita; verificações anti-bot e CAPTCHAs podem falhar. WebGL, extensões e sincronização de contas ainda não são suportados.

Se encontrar um problema, informe o endereço da página, os logs de `ux0:data/vitabrowser/` e, quando disponível, o arquivo .psp2dmp com nome iniciado por psp2core- em `ux0:data/` nas [Issues do GitHub](https://github.com/WolffsRoom/Cobaltium/issues).

## Créditos

- Wolff’s Room pelo desenvolvimento do Cobaltium.
- Google pelo Chromium e Cobalt; Rinnegatamante pela vitaGL; bythos14 pelo kubridge; equipe e colaboradores do VitaSDK.

**Vita means life!**
