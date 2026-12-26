---
titulo: No, I'm not a Human (closed beta)
categoria: ports
grupo: Em andamento
data: 2026-12-14 00:09
tag: Port · Unity · PS Vita
status: Beta fechada
resumo: A v0.21-beta traz ativação da Key no jogo, ícones dos botões do Vita e ajustes nos encontros com visitantes. Mantenha os dados da v0.20.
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
  Versão: v0.21-beta
  Title ID: NHVT00001
  Desenvolvimento: Wolff's Room
  Status: Beta fechada · Key e Wi-Fi obrigatórios
links:
  Baixar VPK: https://downloads.wolffsroom.store/v1/download/nothuman/0.21-beta/NoNotHuman-Vita-Beta.vpk
  Baixar dados: https://downloads.wolffsroom.store/v1/download/nothuman/0.20/NotHuman_Data.zip
fontes:
  GitHub do projeto: https://github.com/WolffsRoom/NotHumanVita
  Jogo original (Steam): https://store.steampowered.com/app/3180070/No_Im_not_a_Human/
---

E aí, pessoal! Wolff aqui! A **v0.21-beta de No, I'm not a Human** já está disponível para testes no PS Vita.

**Beta fechada.** Qualquer pessoa pode baixar os arquivos. Para jogar, é preciso ser um testador autorizado, ter uma Key válida da Wolff's Store e estar conectado ao Wi-Fi.

## Já tem a v0.20?

**Escolha apenas Baixar VPK.** Mantenha a pasta `ux0:data/NotHuman` e seus saves. O pacote de dados continua o mesmo, então você pode pular o download de 558 MB. Deixe **200 MiB livres** para a atualização. Na primeira abertura, aguarde o jogo reconstruir e verificar seis arquivos. Nas próximas, ele reaproveita os dados verificados.

## Novidades da v0.21-beta

- **Acesso e atualizações.** Agora dá para ativar a Key diretamente no jogo. Digite as 12 letras e números e o jogo coloca os hifens. Ele salva o acesso e valida a sessão online a cada abertura. Quando houver uma versão nova, a tela avisa para atualizar pela Wolff's Store.
- **Controles do Vita.** As telas de acesso e atualização agora usam os ícones do jogo. Use a Cruz para continuar, o Círculo para sair e o Triângulo para tentar entrar de novo. Também dá para tocar nos botões.
- **Visitantes e janelas.** Ajustei o formato do olho mágico quando a porta está vazia, a altura de alguns visitantes e a posição da casa do vizinho na janela. Também incluí uma tentativa de recuperar a imagem de hóspedes que ficavam invisíveis nos cômodos.
- **Animações e desempenho.** Ajustei o tamanho e a posição das animações de cerveja e kombucha. Reduzi o trabalho de renderização nas conversas e mudei o carregamento do texto de interação com a kombucha para reduzir as travadas.

## Primeira instalação

Na **Wolff's Store v1.3.33 ou mais recente**, abra este post e escolha **Instalar / Atualizar jogo**. Mantenha a loja aberta até terminar. Ela prepara os dados antes de instalar o VPK.

Para instalar manualmente, extraia `NotHuman_Data.zip` em `ux0:data` e confira se a pasta `ux0:data/NotHuman/Media` existe. Depois instale `No, I'm not a Human.vpk` (34,7 MiB). Os dados extraídos ocupam cerca de 1,42 GB. Reserve espaço extra para o ZIP e a instalação.

[Baixe a versão mais recente da Wolff's Store](https://github.com/WolffsRoom/WolffsStore/releases/latest).

## Testes no PS Vita

Se o jogo ainda travar perto da kombucha ou algum visitante sumir no dia seguinte, me conte em qual dia e cômodo aconteceu. Antes de abrir o jogo de novo, copie `ux0:data/NotHuman/bootstrap.log` e `ux0:data/NHVT00001/player-diagnostic.log`. Nunca envie a Key ou o arquivo `beta-credential`.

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
