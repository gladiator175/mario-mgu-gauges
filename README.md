# Mario Cluster — BMW 540i xDrive

Instrument-cluster theme app derived from bimmer-lab/apps, using cluster-render. Version 0.3.1 changes the output target from the earlier center-screen app to the actual instrument cluster. This is owner-VIN paired and starts Off.

![Character selection preview](character-selections.png)

## 0.3.1 installation fix

Removes the unused HmiMediaState now-playing manifest entry and runtime subscription. The inherited entry requested instance `1`, but the owner unit reports `HMI_CID`, `HMI_FoMo_Left` and `HMI_FoMo_Right`. Mario layouts do not use media metadata. This fixes that specific manifest blocker without adding a guessed replacement instance. Vehicle validation is still required.

## Selections

Each uses the supplied reference JPEG's actual character pixels, cropped as portrait tiles, with nearest-neighbor scaling. The original portrait background is retained so the character artwork is not regenerated or redrawn. JPEG compression in the supplied image remains.

| Selection | Characters |
| --- | --- |
| Mario | Mario, Fire Mario |
| Luigi | Luigi, Fire Luigi |
| Princesses | Peach, Daisy |
| Toad Duo | Red Toad, Blue Toad |
| Bowser | Bowser, Shy Guy |
| Ghosts & enemies | Boo, Goomba, Piranha Plant |
| Koopas | Green Koopa, Red Koopa, Kamek |
| Sky | Lakitu, Birdo |
| Castle | Thwomp, Pokey, Spiny |

Every selection uses angular Sport-style speed and RPM brackets with Rainbow Road bands, a 0–200 mph speed scale in US units, vehicle speed/RPM, gear and temperature readouts. Settings and layout slots are inherited from the upstream engine. Native BMW bottom-strip space is not covered by the layouts. This has not been verified on the owner's vehicle; visual and warning-display behavior must be checked in the car.

## Installation — phone and car only

1. In the already-installed Cluster Themes app, select Off before using Mario Cluster. Do not run two cluster themes together.
2. Keep cluster-render installed from robertnisipeanu/idrive-apps; this project declares cluster-render >= 0.5.1. MGU Store's source builds also need its Python and deploy components.
3. Refresh the gladiator175/mario-mgu-gauges source, following the main branch. Install/update **Mario Cluster 0.3.1**. This replaces the earlier Mario M Sport app under the same application id.
4. Open Mario Cluster from iDrive's apps menu. Press **Mario cluster On / Off**, or use All settings → Mario cluster On / Off. Off releases the theme layers; the factory display returns.
5. Pick a character selection. To assign them by drive mode, enable **Change with SPORT / COMFORT / ECO PRO** and choose In Comfort, In Sport and In Eco Pro. Defaults are Mario, Bowser and Luigi respectively. The master switch remains Off until the owner turns it on.
6. Demo data defaults Off. The theme keeps running after leaving its center-screen control page while enabled, like the original Cluster Themes app.

No factory cluster firmware is flashed or coded by this app. It uses the existing cluster-render overlay interface, inherits upstream vehicle-state guards, and reads vehicle signals. A missing or different launch VIN prevents the renderer from starting. This is a convenience pairing check, not tamper-proof licensing: the repository is public and the code can be modified.

## Source and validation

Source is in source.zip; build.py extracts it and calls the pinned kit's builder with the SDK supplied locally by MGU Store. No BMW SDK, bench stub SDK, compiled app.js, firmware or prebuilt install bundle is distributed. Unzip source.zip to inspect the source. The reference image is at art/reference.jpeg; portrait pixels and source rectangles are under apps/mario_msport/hud/art.

The source was packaged successfully using the upstream bench SDK stub **only for local build verification**. That stub and all resulting test artifacts are excluded from source.zip. Tests/check-cluster.js (lowercase tests/) verifies the actual panel target, default Off and demo Off, master-switch logic, drive-mode choices, release guards, nine valid layouts, bottom-strip bounds, 1–3-character rule, exact portrait source pixels, and layer/pixel budgets. All nine minimal packed plans use four layers and less than 9 MiB of the renderer's 16 MiB image budget. Another app's image memory shares that budget.

The upstream shader-budget check reports no known crash threshold exceeded. Shader compilation and live compositor tests could not run here: glslangValidator is unavailable and this environment rejects Unix listener sockets. This is not an on-car validation or a guarantee of defect-free operation. First vehicle check must be while parked, and Off must restore the stock display.

## Attribution and licences

Engine, kit, shared files, original Sport geometry, center-screen control page and bench tools adapted from **bimmer-lab/apps @ ab81cee4d77859b531b21a118772c6b031455b78**. The kit has its own MIT attribution; shared/cluster_render_client.js retains MPL-2.0 and its original author copyright. Existing NOTICE and licence files are preserved. Nintendo character artwork supplied by the owner is not licensed under the code's MIT licence. Nintendo and BMW marks belong to their respective owners; this project is not affiliated with either company.
