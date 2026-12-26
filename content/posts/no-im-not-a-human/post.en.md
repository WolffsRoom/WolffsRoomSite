---
titulo: No, I'm not a Human (closed beta)
tag: Port · Unity · PS Vita
status: Closed beta
resumo: Closed beta v0.21-beta brings in-game Key activation, Vita button icons and updates to visitor encounters. Keep your v0.20 data.
chamada: Who is knocking at your door at night? No, I’m not a Human is in development
  for PS Vita.
ficha:
  Platform: PlayStation Vita
  Engine: Unity 2018.2.19f1 / IL2CPP (PSP2)
  Version: v0.21-beta
  Title ID: NHVT00001
  Development: Wolff's Room
  Status: Closed beta · Key and Wi-Fi required
links:
  Download VPK: https://downloads.wolffsroom.store/v1/download/nothuman/0.21-beta/NoNotHuman-Vita-Beta.vpk
  Download data: https://downloads.wolffsroom.store/v1/download/nothuman/0.20/NotHuman_Data.zip
fontes:
  Project GitHub: https://github.com/WolffsRoom/NotHumanVita
  Original game (Steam): https://store.steampowered.com/app/3180070/No_Im_not_a_Human/
---

Hey everyone, Wolff here! **No, I'm not a Human v0.21-beta** is ready for testing on PS Vita.

**Closed beta.** Anyone can download the files. Only authorized testers with a valid Wolff's Store Key and Wi-Fi can play.

## Updating from v0.20

**Choose Download VPK only.** Keep `ux0:data/NotHuman` and your saves. The data archive is unchanged, so you can skip the 558 MB download. Leave **200 MiB free** for the update. On the first launch, keep the game open while it rebuilds and verifies six files. Later launches reuse the verified data.

## What's new in v0.21-beta

- **Access and updates.** Enter your Key directly in the game. Type all 12 letters and digits and the game adds the hyphens. It saves your access and checks it online each time you launch. When a newer build is available, the game points you to Wolff's Store.
- **Vita controls.** The sign-in and update screens now show the same button icons as the game. Press Cross to continue, Circle to exit or Triangle to retry sign-in. You can also tap the buttons.
- **Visitors and windows.** I adjusted the peephole shape when the doorstep is empty, the height of several visitors and the view of the neighbor's house. I also added a fallback for missing guest sprites in rooms.
- **Animations and performance.** I adjusted the scale and placement of the beer and kombucha animations, reduced rendering work during conversations and changed how the game loads the kombucha prompt to help with long pauses.

## First installation

In **Wolff's Store v1.3.33 or newer**, open this post and select **Install / Update game**. Keep the Store open until installation finishes. It prepares the game data before installing the VPK.

For a manual installation, extract `NotHuman_Data.zip` into `ux0:data` so that `ux0:data/NotHuman/Media` exists. Then install `No, I'm not a Human.vpk` (34.7 MiB). The extracted data takes about 1.42 GB. Allow extra space for the archive and installation.

[Get the latest Wolff's Store release](https://github.com/WolffsRoom/WolffsStore/releases/latest).

## Testing on PS Vita

Please let me know if the game still freezes near the kombucha or if a visitor disappears the next day. Include the day and room. Before reopening the game, copy `ux0:data/NotHuman/bootstrap.log` and `ux0:data/NHVT00001/player-diagnostic.log`. Keep your Key and `beta-credential` private.

## About the port

The project uses Unity 2018.2.19f1 and IL2CPP for PSP2. Controls, interface and rendering have been adapted to the Vita's 960 × 544 display, including dual analog sticks and touchscreen support.

## Current status

Testing on real hardware continues, focusing on performance, stability, and validation of the campaign and endings. The screenshots show the project's current progress. The last screenshot contains a spoiler.

**Test files are available to download. Playing remains restricted to the closed beta, with no announced open release date.**

## Credits

- Original game: Trioskaz, published by CRITICAL REFLEX.
- PS Vita port: Wolff's Room.
- Acknowledgements to [xob0t](https://github.com/xob0t).

Follow development on the project's GitHub and support the developers through the [original game on Steam](https://store.steampowered.com/app/3180070/No_Im_not_a_Human/).

See you soon!
