---
titulo: Cobaltium - New Browser for Vita (Alpha)
tag: Homebrew · Chromium · PS Vita
status: v0.18 · Alpha
resumo: New experimental Chromium/Blink browser with tabs and native controls for PS Vita.
chamada: Following the community poll, **Cobaltium**, a new Chromium-based browser for PS Vita, is here! Try the first public alpha.
ficha:
  Platform: PS Vita / PS TV
  Version: v0.18 Alpha
  Engine: Chromium Blink / V8 (Cobalt 27 · Starboard 18)
  Title ID: VTBR00001
  Languages: English and Brazilian Portuguese
  Requirement: kubridge
links:
  Download VPK: https://github.com/WolffsRoom/Cobaltium/releases/download/v0.18/Cobaltium.vpk
fontes:
  GitHub (PS Vita): https://wolffsroom.github.io/WolffsStore/WolffsRoom/Cobaltium/
  Releases (PS Vita): https://wolffsroom.github.io/WolffsStore/WolffsRoom/Cobaltium/releases/
  GitHub: https://github.com/WolffsRoom/Cobaltium
  v0.18 release notes: https://github.com/WolffsRoom/Cobaltium/releases/tag/v0.18
clock:
  CPU / GPU: 444 MHz / 222 MHz (automatic)
---

Hey everyone! Wolff here.

Meet Cobaltium! An experimental web browser made for PlayStation Vita, powered by Chromium's Blink rendering engine and V8 through Cobalt 27 (Starboard 18), running natively on the handheld.

This is the project's first public alpha. There is plenty of work left to do, but you can already explore the web using a Vita-friendly interface, tabbed browsing and native controls.

## Highlights

- Blink rendering, V8 JavaScript, HTTPS, cookies and local storage.
- Up to eight tabs with thumbnails and session restoration.
- Address bar with system keyboard, browsing history, favorites and a download manager.
- Search with Google, Bing, DuckDuckGo or Ecosia.
- Touch input, a left-stick pointer and D-pad link selection.
- Ad and tracker filtering, Lite mode and an option to disable JavaScript.
- Audio playback; experimental H.264/AAC video support still undergoing hardware validation.
- English and Brazilian Portuguese interface.

## What's new in v0.18

- Extended-memory mode gives the app around 365 MB of user RAM. Memory available for pages increased from roughly 98 MB to 206 MB in emulator tests with hardware limits applied.
- Pages that exhaust memory can be stopped with a notice and an option to retry.
- Crash recovery prevents the problematic page from reopening automatically while keeping the other tabs.
- Google services use a modern mobile browser identity instead of receiving older basic layouts.
- A graphics-context crash fix, smoother audio limiting and improvements to memory allocation.

## Requirements and installation

- 1. PS Vita or PS TV with HENkaku / Ensō.
- 2. Install the [kubridge plugin](https://github.com/bythos14/kubridge): place `kubridge.skprx` in `ur0:tai/`, register it in the KERNEL section (marked with an asterisk before KERNEL) of `ur0:tai/config.txt` and reboot.
- 3. Install the full Cobaltium VPK through Wolff's Store or VitaShell.
- 4. Launch the browser from LiveArea. Its first launch may take longer while shaders compile.

## Please note: alpha release

The browser can still be slow, encounter compatibility issues or crash. Heavy pages can exceed the Vita's memory; anti-bot checks and CAPTCHAs may fail. WebGL, extensions and account synchronization are not supported yet.

Please report issues along with the page URL, logs from `ux0:data/vitabrowser/` and, when available, the .psp2dmp crash dump starting with psp2core- in `ux0:data/` on [GitHub Issues](https://github.com/WolffsRoom/Cobaltium/issues).

## Credits

- Wolff’s Room for Cobaltium development.
- Google for Chromium and Cobalt; Rinnegatamante for vitaGL; bythos14 for kubridge; the VitaSDK team and contributors.

**Vita means life!**
