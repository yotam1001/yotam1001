<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" alt="Yotam Moshe. Native apps, careful tools, and the occasional counterexample." width="100%">
</picture>

I'm a student developer. I build **fast native apps** and **tools that are honest about what they do**: most run offline, preview a change before making it, and leave your originals alone. Lately I've also been hunting counterexamples to old number-theory conjectures with a few friends.

<sub>Rust · Python · C# · TypeScript · Slint · Tauri · React · SQLite · GLSL · Lean 4</sub>

<br>

## I. Apps

<table>
<tr>
<td width="54%" valign="top">
<a href="https://github.com/yotam1001/tide-music"><img src="https://raw.githubusercontent.com/yotam1001/tide-music/main/docs/screenshots/readme/home.png" alt="Tide Music home screen"></a>
</td>
<td valign="top">

### [Tide](https://github.com/yotam1001/tide-music)

A native YouTube Music player for Windows and macOS, in Rust and Slint. Audio plays natively, so there's no browser idling in the background, and it stays light enough to leave open while gaming.

Word-by-word karaoke lyrics, a floating mini player, bit-perfect playback with crossfade, and **Jams**: one shared queue, in sync with friends. Encrypted local session, no analytics.

**48 releases · 1,400+ downloads**<br>
[Download Tide →](https://github.com/yotam1001/tide-music/releases/latest)

</td>
</tr>
<tr>
<td width="54%" valign="top">
<a href="https://github.com/yotam1001/fireplace"><img src="https://raw.githubusercontent.com/yotam1001/fireplace/main/docs/media/library.png" alt="Fireplace game library with cover art"></a>
</td>
<td valign="top">

### [Fireplace](https://github.com/yotam1001/fireplace)

A launcher for the PC games that don't come with one: DRM-free, itch.io and GOG installs, old games off a backup drive. Cover art, play time, and **save files backed up every time you close a game**, incrementally, to your own Google Drive. No account, no server, no telemetry.

<sub>Rust · Tauri · React</sub><br>
[Download Fireplace →](https://github.com/yotam1001/fireplace-releases/releases/latest)

</td>
</tr>
</table>

**[Grove](https://github.com/yotam1001/grove)** is Tide's Spotify sibling (early beta), built on librespot. It shares Tide's playback and Jam crates, so Tide and Grove users can join the same listening room.

## II. Tools

Small, focused utilities. Preview first; never touch the originals.

| Project | What it does | Built with |
| :-- | :-- | :-- |
| **[File Integrity Timeline](https://github.com/yotam1001/file-integrity-timeline)** | Detects added, missing and changed files against trusted SHA-256 baselines, with full scan history | Python · SQLite |
| **[DNS Investigation Workbench](https://github.com/yotam1001/dns-investigation-workbench)** | Parses saved PCAP/PCAPNG captures and explains suspicious DNS query patterns · [demo](https://yotam1001.github.io/dns-investigation-workbench/) | Python |
| **[Git Impact](https://github.com/yotam1001/git-impact)** | Shows what `git reset` would do by running it in an isolated sandbox first · [demo](https://yotam1001.github.io/git-impact/) | Python |
| **[Offline Drive Gallery](https://github.com/yotam1001/offline-drive-gallery)** | Search files and thumbnails on drives that aren't plugged in | C# · .NET · SQLite |
| **[PlaylistRepath](https://github.com/yotam1001/playlist-repath)** | Repairs moved M3U playlists, with a reviewable preview and safe export · [demo](https://yotam1001.github.io/playlist-repath/) | C# · .NET |
| **[OverlapAtlas](https://github.com/yotam1001/overlapatlas)** | Compares folder trees by file content, using SHA-256 and Jaccard similarity | Python |
| **[audio-polish](https://github.com/yotam1001/audio-polish)** | Agent skill that fixes dull or harsh audio and masters voice-overs to -14 LUFS | Python · DSP |
| **[Campus Live Subtitles](https://github.com/yotam1001/campus-live-subtitles)** | Live Hebrew lecture subtitles from browser audio and a local Whisper server | JS · Chrome extension |
| **[type along](https://github.com/yotam1001/type-along)** | Typing practice over any YouTube video, one caption line at a time · [live](https://type-along-25085.netlify.app) | HTML · JS |

## III. Mathematics

With [@BoazCohenJ](https://github.com/BoazCohenJ), [@idangnlv](https://github.com/idangnlv), [@ohaventura](https://github.com/ohaventura) and [@mrtea7300-netizen](https://github.com/mrtea7300-netizen), I search for counterexamples to published conjectures, then write up verifiers and certificates so anyone can check them. Each repository says plainly what is new and what others found first.

- **[Erdős, Lacampagne and Selfridge (1993)](https://github.com/yotam1001/erdos-lacampagne-selfridge-counterexamples)**: counterexamples to both conjectures on the least prime factor of binomial coefficients ([Erdős problem #1094](https://www.erdosproblems.com/1094)), including C(31152939, 1772289). Verifier, search code and a Lean 4 proof.
- **[Cheng–Lin Conjecture 3.30](https://github.com/yotam1001/cheng-lin-conjecture-3-30)**: a proof of an inequality for Chow polynomials of matroids, with exact checks.
- **[Sun's conjecture, OEIS A157218](https://github.com/yotam1001/sun-a157218-counterexample)**: an exhaustive search showing 445466268731 is the only counterexample below 10¹². (McNeil found the number first, in 2009; we found it independently.)
- **[Knapowski–Turán](https://github.com/yotam1001/knapowski-turan-false)**: a Lean check that Kaczorowski's 1992 theorem and Alpöge's GRH proof fit together, plus the prime race to 10¹⁰.

## IV. Graphics and themes

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/yotam1001/t3code-sumi"><img src="https://raw.githubusercontent.com/yotam1001/t3code-sumi/main/media/screenshot.png" alt="Sumi ink-wash theme for T3 Code"></a>
<br><b><a href="https://github.com/yotam1001/t3code-sumi">Sumi</a></b>: a living ink-wash theme for T3 Code, rendered in WebGL. The wind rises while the agent works, and your messages are written out with a pen.
</td>
<td width="50%" valign="top">
<a href="https://github.com/yotam1001/t3-ring-trails"><img src="https://raw.githubusercontent.com/yotam1001/t3-ring-trails/main/media/demo.gif" alt="Ring Trails animated ASCII theme"></a>
<br><b><a href="https://github.com/yotam1001/t3-ring-trails">Ring Trails</a></b>: an animated ASCII theme made entirely in CSS. Comets follow star trails traced from the source image with a structure tensor.
</td>
</tr>
</table>

Also: **[Starry Pixel](https://github.com/yotam1001/t3-starry-pixel)**, a pixel-art *Starry Night* whose village lights follow your clock, and the **[Schwarzschild Ray Tracer](https://github.com/yotam1001/schwarzschild-ray-tracer)**, a real-time black hole in the browser (Three.js, WebGL2, GLSL).

## V. Upstream contributions

| Project | Contribution | Status |
| :-- | :-- | :-- |
| [fast-collision-detection](https://github.com/LuckyIYI/fast-collision-detection/pull/84) | Build st-knn edge-neighbor and reverse-hint tables from rest geometry; better edge-edge recall on T4 with kernels unchanged | Merged |
| [pycubrid](https://github.com/cubrid-lab/pycubrid/pull/515) | Reject malformed qualified stored-procedure names before SQL execution, in sync and async cursors | Merged |
| [text-enhancer](https://github.com/eladmoshe/text-enhancer/pull/8) | Respect configured token limits and timeouts in the Swift API clients | Merged |
| [Magenta RealTime](https://github.com/magenta/magenta-realtime/pull/117) | PyTorch backend so MRT2 runs in real time on Windows and Linux GPUs | In review |
| [Karakeep](https://github.com/karakeep-app/karakeep/pull/3132) | Opt-in offline retention of recent articles on mobile | In review |
| [dnp3py](https://github.com/craigpnnl/dnp3py/pull/214) | Keep unsupported NO_ACK DNP3 requests silent, with protocol regression tests | In review |
| [winget-pkgs](https://github.com/microsoft/winget-pkgs/pull/463557) | Package Tide for the Windows Package Manager | In review |

Each PR says how it was tested, what its limits are, and where AI assistance was used.

## VI. Currently learning

Systems and cybersecurity: C and memory, operating systems and Linux, networking, and object-oriented design in C#. Away from the keyboard, I'm on a school team building an ESP32 rescue robot. I learn best by building small things and debugging them until I understand why they broke.

<br>

<p align="center">
  <a href="https://github.com/yotam1001?tab=repositories">All repositories</a> &nbsp;·&nbsp;
  <a href="https://github.com/yotam1001/tide-music/releases/latest">Get Tide</a> &nbsp;·&nbsp;
  <a href="https://github.com/yotam1001/fireplace-releases/releases/latest">Get Fireplace</a> &nbsp;·&nbsp;
  <a href="https://buymeacoffee.com/yotam1001">Buy me a coffee</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg">
  <img src="assets/footer-light.svg" alt="" width="100%">
</picture>
