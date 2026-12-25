---
titulo: No, I'm not a Human (closed beta)
categoria: ports
grupo: Em andamento
data: 2026-12-14 00:09
tag: Port · Unity · PS Vita
status: Beta fechada
resumo: Port nativo não oficial de No, I’m not a Human para PS Vita, em fase de testes
  fechados.
chamada: Quem bate à sua porta durante a noite? No, I’m not a Human está em desenvolvimento
  para PS Vita.
notificacao_titleid: NHVT00001
icone_download: icon0.png
capa: capa.png
capturas:
- captura-1.png
- captura-2.png
- captura-3.png
- captura-4.png
- captura-5.png
- captura-6.png
- captura-7.png
destaque_home: false
ficha:
  Plataforma: PlayStation Vita
  Engine: Unity 2018.2.19f1 / IL2CPP (PSP2)
  Title ID: NHVT00001
  Desenvolvimento: Wolff's Room
  Status: Beta fechada · Key e Wi-Fi obrigatórios
links:
  Baixar VPK: https://downloads.wolffsroom.store/v1/download/nothuman/0.20-bootfix1/NoNotHuman-Vita-v0.20-ExternalData.vpk
  Baixar dados: https://downloads.wolffsroom.store/v1/download/nothuman/0.20/NotHuman_Data.zip
fontes:
  GitHub do projeto: https://github.com/WolffsRoom/NotHumanVita
  Jogo original (Steam): https://store.steampowered.com/app/3180070/No_Im_not_a_Human/
---

E aí, pessoal! Wolff aqui!

Mais um projeto em desenvolvimento para o PlayStation Vita: **No, I'm not a Human**!

O port nativo está em beta fechada, com a exploração em primeira pessoa, as conversas e os encontros com visitantes sendo adaptados para o portátil.

## Beta fechada — acesso restrito

**Esta é uma Beta fechada, exclusiva para testers autorizados. O VPK e os dados podem ser baixados pelo site. Para jogar, é necessário ter uma Key válida da Wolff's Store e conexão Wi-Fi. Instalar ou receber os arquivos de outra pessoa não concede acesso.**

## Instalação e atualizações

Use a **Wolff's Store v1.3.32 ou mais recente** e abra este projeto. **Baixar VPK** instala somente o aplicativo; **Baixar dados** prepara somente os dados. Para a instalação automática, escolha **Instalar / Atualizar jogo**: a Store prepara os dados necessários antes de instalar o VPK. Mantenha a Store aberta até concluir.

O site oferece estes dois arquivos para instalação manual:

- **VPK do aplicativo:** `NoNotHuman-Vita-v0.20-ExternalData.vpk`, aproximadamente **35 MB**.
- **Dados do jogo:** `NotHuman_Data.zip`, aproximadamente **558 MB** de download, instalado em `ux0:data/NotHuman/Media`.

Para instalar manualmente, extraia `NotHuman_Data.zip` em `ux0:data`, formando `ux0:data/NotHuman/Media`, e instale o VPK. O botão **Baixar dados** mostra o aviso de Beta fechada e armazenamento antes de iniciar o download.

Pela Wolff's Store, os dados são baixados e extraídos na primeira instalação. **Nas atualizações compatíveis, a Store mantém os dados e baixa somente o VPK novo.** Quando necessário, o jogo aplica os arquivos de atualização incluídos no VPK antes de iniciar. Uma mudança futura do pacote-base poderá exigir novos dados; isso será indicado nas notas da Beta.

Não apague `ux0:data/NotHuman`. Os dados descompactados ocupam cerca de **1,42 GB**, além do aplicativo; a primeira instalação também precisa de espaço temporário para o ZIP. Os saves e a credencial da Wolff's Store permanecem em seus locais atuais.

Atualize a Store pela [release oficial](https://github.com/WolffsRoom/WolffsStore/releases/latest).

## Sobre o port

O projeto utiliza Unity 2018.2.19f1 e IL2CPP para PSP2. Os controles, a interface e a renderização foram adaptados à tela de 960 × 544 do Vita, com suporte aos dois analógicos e à tela de toque.

## Estado atual

Os testes no hardware real continuam, com foco em desempenho, estabilidade e validação da campanha e dos finais. As imagens mostram o progresso atual do projeto. A última captura contém spoiler.

**Os arquivos de teste estão disponíveis para download. O acesso ao jogo continua restrito à Beta fechada, sem previsão de lançamento aberto.**

## Créditos

- Jogo original: Trioskaz, publicado por CRITICAL REFLEX.
- Port para PS Vita: Wolff's Room.
- Agradecimentos a [xob0t](https://github.com/xob0t).

Acompanhe o desenvolvimento pelo GitHub do projeto e apoie os desenvolvedores do [jogo original na Steam](https://store.steampowered.com/app/3180070/No_Im_not_a_Human/).

Até logo, pessoal!
