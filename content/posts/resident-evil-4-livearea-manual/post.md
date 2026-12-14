---
titulo: "Resident Evil 4 - DE"
categoria: ports
grupo: Outras equipes
autor: "Catchuru Preto"
autor_url: https://www.youtube.com/@catchurupreto8603
data: "2026-12-03 23:55"
tag: "Port · PS Vita · LiveArea"
status: "Beta pública v1.0.2"
novidade: Release
destaque_home: false
atualizado_em: "2026-12-08 13:41:18"
repositorio_original: https://git.confessoque.com/Catchuru/RE4-PSVITA-PORT
resumo: "Port nativo de Resident Evil 4 (GameCube) para PS Vita em beta pública, com LiveArea personalizada e manual digital."
capa: capa.png
notificacao_titleid: RE4GC0001
icone_download: icon0.png
video: https://www.youtube.com/watch?v=Y4bik-d6vKc
video_legenda: "Resident Evil 4 - DE no PS Vita"
capturas:
  - captura-1.png
  - captura-2.png
  - captura-3.png
  - captura-4.png
  - captura-5.png
  - captura-6.png
ficha:
  Port original: "Catchuru Preto"
  Ajuste Live Area: "Wolff's Room"
  Plataforma: PS Vita
  Versão do port: "1.0.2 (Beta pública)"
  Base: "GameCube (G4BE08)"
  Manual: 10 páginas em inglês
links:
  Download VPK: https://github.com/WolffsRoom/WolffsRoomSite/releases/download/resident-evil-4-livearea-v1.0.2/ResidentEvil4-v1.0.2-LiveAreaWolff.vpk
  Download Data: "#store-data"
fontes:
  Repositório oficial (Catchuru): https://git.confessoque.com/Catchuru/RE4-PSVITA-PORT
  Releases oficiais: https://git.confessoque.com/Catchuru/RE4-PSVITA-PORT/releases
  Canal do desenvolvedor original: https://www.youtube.com/@catchurupreto8603
downloads:
  - tipo: vpk
    nome: "Resident Evil 4 - DE"
    url: https://github.com/WolffsRoom/WolffsRoomSite/releases/download/resident-evil-4-livearea-v1.0.2/ResidentEvil4-v1.0.2-LiveAreaWolff.vpk
    arquivo: ResidentEvil4-v1.0.2-LiveAreaWolff.vpk
    tamanho: 41186665
    titleid: RE4GC0001
    versao: "1.0.2"
    precisa_dados: true
  - tipo: dados
    nome: "Resident Evil 4 - DE"
    url: https://drive.google.com/file/d/1n4E5nN4d0fA-9Ofl7adriOgzUyti9tTF/view?usp=sharing
    arquivo: re4gc.zip
    tamanho: 2511645092
---

**Correção:** o link anterior apontava para o VitaTrophy. O VPK foi substituído pelo pacote correto de Resident Evil 4 (RE4GC0001), validado pelo param.sfo. Se você instalou o VitaTrophy por engano, remova apenas esse aplicativo e instale o VPK corrigido. Os dados do RE4 não precisam ser baixados novamente se já estiverem instalados.

E aí, pessoal! Wolff aqui!

Preparei uma nova apresentação para o port de **Resident Evil 4 no PS Vita**, com assets personalizados da LiveArea e um manual digital de 10 páginas, adaptado do manual oficial da versão de PS4.

## O que está incluído

- Novos assets da LiveArea, incluindo as artes bg0 e pic0.
- Botão de inicialização personalizado.
- Manual digital em inglês, adaptado para o visualizador de manuais do PS Vita.

Esta publicação é uma personalização visual e não uma nova versão do código do port.

## Port original

Desenvolvido por Catchuru Preto, este port nativo utiliza como base a decompilação do build de debug de Resident Evil 4 para GameCube (G4BE08). Segundo o [README oficial em português](https://git.confessoque.com/Catchuru/RE4-PSVITA-PORT/src/branch/main/README.pt-BR.md), a versão **v1.0.2 está em beta pública** e a campanha pode ser concluída do início ao fim.

## Recursos do port

- Mira, recarga e interação com o mapa pela tela de toque.
- Cor da mira laser ajustável e esquemas de controle americano (PS2) e japonês.
- Trapaças integradas e traje adicional para Ada.
- Suporte a 10 idiomas, traduções, dublagens e texturas personalizadas.

## Conteúdo adicional

- Separate Ways, baseado na versão de Wii.
- Assignment Ada.

## Créditos

O port original foi desenvolvido por **[Catchuru Preto](https://www.youtube.com/@catchurupreto8603)**. Todo o crédito pelo desenvolvimento do port pertence a ele. Apoie o desenvolvedor original e acompanhe o desenvolvedor no [YouTube](https://www.youtube.com/@catchurupreto8603)!

Créditos do projeto original, conforme o README do Catchuru:

- [adonis-singh](https://github.com/adonis-singh/re4), pela decompilação de Resident Evil 4.
- [doldecomp/dolsdk2004](https://github.com/doldecomp/dolsdk2004), pelas fontes do SDK de Nintendo GameCube.
- [VitaSDK](https://github.com/vitasdk) e [Vita3K](https://github.com/Vita3K/Vita3K), pelas ferramentas de desenvolvimento e testes.
- Participantes da beta pública e colaboradores que reportam bugs.

Créditos dos assets personalizados da LiveArea e do manual:

- [Arte bg0 (ResetEra)](https://www.resetera.com/threads/im-ready-for-the-resident-evil-4-remake.129611/)
- [Arte pic0 (BGeek)](https://bgeek.eu/wp-content/uploads/2023/03/Resident-Evil-4-Screen-07-1024x576.png)
- [Manual oficial de PS4 (Capcom)](https://game.capcom.com/manual/bio4/manual/en/ps4/10.html)

## Instalação

Baixe o VPK nesta página. Para instalar os dados, abra a Wolff's Store no seu PS Vita e selecione Download Data. O aplicativo extrai os arquivos em `ux0:data/re4gc/`. Reserve espaço suficiente no cartão e consulte as instruções do port original. Use a versão mais recente da Store para instalar os dados.

## Arquivos opcionais

- libshacccg.suprx: recomendado pelo desenvolvedor como alternativa, no caminho `ur0:data/libshacccg.suprx`.
- [VitaTrophy](https://git.confessoque.com/Catchuru/VitaTrophy/releases): suporte opcional a troféus. Após instalar, abra o aplicativo, acesse Serviços e habilite a inicialização automática do serviço com o sistema.

## Relatar bugs

Reporte problemas do port nas [issues oficiais](https://git.confessoque.com/Catchuru/RE4-PSVITA-PORT/issues), incluindo descrição, passos para reproduzir, capturas de tela e arquivos psp2dump quando disponíveis. Consulte também o [repositório original](https://git.confessoque.com/Catchuru/RE4-PSVITA-PORT) e sua [página de releases](https://git.confessoque.com/Catchuru/RE4-PSVITA-PORT/releases).

## Apoie o desenvolvedor

Se quiser apoiar Catchuru Preto e seus próximos projetos, acesse o [Buy Me a Coffee](https://buymeacoffee.com/ragnacph) indicado no README oficial.

Aproveitem!
