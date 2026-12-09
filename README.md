# Mario Cluster — BMW 540i xDrive

Version **0.4.47** replaces **Lakitu & Birdo** with **Birdo — Dark Sky** in the same theme slot. Birdo sits in the left artwork area, pink clouds span the lower background, and a short four-point drop and a longer pink shooting star alternate in the upper-right sky every 30 seconds. The Bowser theme’s live gauge layout and top badge positions carry over.

Version **0.4.46** removes the Waze map tab and integration.

Version **0.4.45** keeps MPH visible in accessory mode and polls vehicle speed once per second there. Play demo is available while stopped with the engine off. Boo retains six routes with less per-frame pixel work. The app hides duplicate theme labels and trims the Waze panel.

Version **0.4.44** updates the digital speed display in 1 mph steps and uses the HUD speed signal when available.

Version **0.4.42** restores the dimmed original daytime sky gradient with the approved oval fade. Night Sky retains its original moon artwork.

Version **0.4.41** sources the top clouds from the sky artwork so Mario Sky contains no Bowser artwork.

Version **0.4.40** gives daytime sky backgrounds a soft oval fade and adds matching top clouds to Mario Sky and Bowser Sky. The bright Mario-style skies use a consistent darker blue.

Version **0.4.39** requests fresh speed and RPM samples every 100 ms while the cluster theme is enabled, the car is drive-ready, and the engine is turning. Oil and coolant use the car temperature notifications. Vehicle condition is used for the shutdown guard.
Version **0.4.37** restores the previous Boo redraw grouping and logs timing when frames run late, paint slowly, or wait for the renderer. Look for `Boo timing (5s)` in the Mario Cluster app log.

Version **0.4.36** reduces the Boo scene redraw area and uses six ghost routes at 30 FPS with the engine on or off.

Version **0.4.34** restores the Super Mario badge glow from 0.4.32. The 30 FPS Boo animation skips painting while the renderer is busy and resets frame timing after a substantial delay.

Version **0.4.33** dims saturated blue by up to 10% in the four bright Mario Sky backgrounds to test the right-edge rectangle reported on the car. Boo still targets 30 FPS. Each submitted frame advances the ghosts by the same amount, missed frames never trigger a burst of redraws, and the renderer reuses already-packed pixel updates to reduce copies and allocations. The Super Mario badge keeps its full colors as a static image. In-car animation timing remains unverified.

Version **0.4.32** combines rapid theme selections, speeds up native-size scene loading, and removes the two shadows behind the former side readouts.

Version **0.4.31** uses six Boo ghost routes while stationary in accessory mode with the engine off. All eight routes return with live RPM or movement. The retained ghosts use their original paths, fades, and 30 FPS target.

Version **0.4.30** stops subscribing to G-force signals and removes live trip, average-speed and 0–60 tracking. The main update loop runs every 250 ms while stationary with the engine off in accessory or ignition-on mode. Live RPM or vehicle movement restores the 50 ms loop. Boo keeps its separate 30 FPS animation target.

Version **0.4.29** refreshes speed and RPM at up to four times per second with the engine off and resumes fast updates as soon as RPM is detected. Static themes skip the animation timer, and Boo keeps its 30 FPS target. Bowser Face — Dark restores the original black outline in Mario Sky and Night Sky.

Version **0.4.28** adds the **Background** tab for **Boo — Dark** and **Bowser Face — Dark**. **Mario Sky** fills the upper sky with more clouds. **Night Sky** has a denser star field, a glowing white pixel-art moon, and alternating blue and gold shooting stars every 30 seconds. **Theme Default** restores the black backdrop. Boo keeps a 30 FPS target, clears smaller regions between frames, and pauses diagnostic polling in accessory mode. The app menu keeps Themes, Background, Badge, Map, and Settings. In-car animation timing has not been measured.


Version **0.4.26** keeps Boo at a steady 30 FPS target throughout startup and normal operation.

Version **0.4.25** starts Boo animation around 30 FPS for three seconds when the scene loads or the engine starts, then returns to the 60 FPS target.

Version **0.4.24** rounds the Boo routes and keeps movement even across waypoints. The animation clock limits displacement after a stalled frame.

Version **0.4.23** fixes startup on the iDrive Node 8 runtime by removing unsupported syntax in the Boo animation clock.

Version **0.4.22** moves mushroom A beside the speed unit at screen center, removes the standalone RPM lettering, and prefixes the bottom gear number with M in manual mode across all themes. Boo also waits for the renderer to clear its queue and limits motion jumps after a stalled frame.

Version **0.4.21** keeps all eight Boo — Dark ghosts and blends fractional sprite positions to smooth movement while retaining the 60 FPS target. All themes center the speed readout and hide the large digital RPM number while keeping the live tachometer bar and scale.

Version **0.4.20** targets 60 Boo animation updates per second with the slower 0.4.19 routes. Actual display frame rate depends on the vehicle renderer.

Version **0.4.19** slows Boo — Dark ghost routes, improves the ghost animation cadence, and sends only the small parts of the background affected by moving ghosts.

Version **0.4.18** paints the eight Boo — Dark ghosts into the background behind the RPM digits without an extra compositor layer. MPH digit transitions finish within 16 ms after a new sample, and RPM digits use 10-RPM increments. On-car timing and visibility remain unverified.

Version **0.4.17** adds eight animated pixel ghosts to Boo — Dark. The ghosts fade at the end of each route, reappear at different positions, and pass behind the RPM digits. Right-side routes end before the RPM bar.

Version **0.4.16** replaces the Ghosts theme with Boo — Dark. The mirrored Boo sits on black behind the MPH gauge in the Dark Bowser position. Existing Ghosts selections open Boo — Dark automatically.

Version **0.4.15** gives selected Super Mario letters a slow brightness-only glow in their original colors, softens the red Bowser pulse, and clears both overlays immediately when deselected. Both animations use a 12-second cycle.

Version **0.4.14** animates small live speed and RPM changes in steps of 1 MPH (1 km/h in metric) and 50 RPM. The first step is immediate, with up to 32 ms to reach the newest reading. Larger changes go straight to the latest value. Gauge fills continue responding directly to BMW samples. On-car timing against the factory HUD remains unverified.

Version **0.4.13** updates the speed and RPM digits and gauge fills when BMW sends a new sample. Live RPM uses the latest reading directly, with 50 RPM rounding for the digits. The existing 20 Hz timer continues to update other widgets and handle demo mode. HUD synchronization still requires an on-car comparison.

Version **0.4.12** adds the color-cycling Super Mario logo to Badge and the softly pulsing red Bowser emblem to Center Symbol. The center symbol defaults to Off and yields to in-theme navigation.

Version **0.4.11** offers Rainbow Road as the sole badge, with filled, rounded SM64 lettering and a left-to-right rainbow animation.

Version **0.4.10** offers Rainbow Road and model badges in antialiased rainbow Super Mario 64 lettering across all eleven themes. Rainbow Road is the default. BMW lettering applies to compatible model badges, and None hides the badge.

Version **0.4.9** extends engine-off display to BMW accessory state 5 while the cluster display service is available. The app still releases the theme when drive readiness ends and can reapply it when accessory mode is reported.

Version **0.4.8** removes automatic drive-mode theme switching and its assignment controls, leaving a single theme picker. It also fixes the store package path: the build uses the store-selected manifest and icon, checks the package identity, and always supplies `dist/mario_msport.tgz`. This avoids a version-expanded output filename mismatch.

Version **0.4.7** changes the app launcher and store icon to the same approved transparent mushroom A used next to RPM. It is centered at 120 × 120 pixels inside the existing 140 × 140 icon, preserving crisp pixel edges with a 10-pixel transparent margin. Gauge artwork and behavior are unchanged.

Version **0.4.6** updates the slim fuel and temperature bars across all eleven themes with a satin silver bevel and chamfered ends. Both fixed midpoint pointers sit outside their bars and point inward toward the bar, matching the approved A design. Bar positions, width, live fill mapping and all temperature behavior remain unchanged; this release does not implement an OEM combined-temperature or center-hold map.

MPH and digital RPM now accept changed readings every **50 ms (20 Hz)** instead of 200 ms (5 Hz). The existing 20 Hz gauge loop stays unchanged. RPM filtering is reduced from 120 ms to **40 ms**, retaining the 50 RPM display steps and 40 RPM deadband. Notifications, speed source and calibration are unchanged: this removes app-side redraw delay but cannot make the source report faster or guarantee agreement with BMW's indicated speed/HUD.

Validation: production GLSL compiled and rendered through offscreen EGL/GLES at zero/half/full scale; midpoint pointers remain outside on both sides; actual text rendering exercised at 50 ms across all themes; rising/falling RPM filter checks and existing layout/temperature/label checks pass. Source packaged using a host-only SDK placeholder, excluded from the bundle. No on-car latency or compositor validation has been performed.

![0.4.6 production shader preview](bars-046-preview.png)

Version **0.4.5** adds **Mario Sky**, a separate sky-and-floating-bricks theme without Bowser. Both existing Bowser backgrounds stay unchanged. Every one of the eleven themes now uses antialiased Super Mario 64-style RPM/mph labels and the approved pixel mushroom A immediately left of the small RPM lettering, about 25% taller than the label. Gothic speed/RPM numbers, live rainbow fills, coolant/oil bars and midpoint ticks are retained.

![Mario Sky with universal SM64 labels and mushroom A](mario-sky-only-045.png)

![Dark Bowser with the same universal gauge details](mario-dark-045.png)

Version **0.4.4** adds two choices: **Bowser Face — Sky** and **Bowser Face — Dark**. Sky expands the black pocket up to the inner MPH outline above and beside Bowser, matching the marked reference. Dark has no sky or bricks. Both retain live rainbow fills, smaller gothic numerals, coolant in the blue strip, oil in the red strip, and the coolant midpoint marker matching fuel.

![Bowser Face — Sky](bowser-sky-preview.png)

![Bowser Face — Dark](bowser-dark-preview.png)

Version **0.4.3** adds the supplied Mario sky and copied floating bricks behind Bowser, with his original dark circular surround fading into the sky. Terrain, hills, bushes and pipes are excluded. Solid rainbow gauge fill now rises and falls with live MPH/RPM; the outlines remain visible. The blue bottom strip shows coolant temperature, the red strip shows oil temperature, and the side temperature gauge reads coolant with a fixed midpoint tick matching fuel.

![Bowser sky, temperature bars and half-full live gauge example](sky-gauges-preview.png)

Offscreen GPU checks compile the actual production shader and verify zero/half/full fills and persistent midpoint ticks. This is local validation; real vehicle visibility still needs a parked check.

Version **0.4.2** renames the updated selection to **Bowser Face — MPH side** in both the main theme picker and drive-mode choices, and updates cluster numerals to an Espada-inspired gothic style using the SIL OFL licensed UnifrakturCook font. The main digits are smaller: four RPM digits occupy 248 of the 360 available pixels, with 56 pixels of side clearance. Gauge scales and numeric temperature/boost values use matching numerals. This is an inspired style, not an official Bleach font. Background artwork and gauge positions are unchanged.

![Gothic numerals, including a full 7000 RPM readout](number-font-preview.png)

Version **0.4.1** changes only the Bowser selection: the owner's supplied Bowser face image is cropped to remove the photographed frame, scaled with nearest-neighbor sampling, and feathered into black on the MPH side. Its opaque interior retains the actual supplied RGB pixels; nothing in the face is redrawn. The RPM side remains black. The other eight selections, their settings and layouts are unchanged from 0.4.0.

![Bowser face behind the MPH gauge](bowser-preview.png)

Version **0.4.0** introduced continuous original pixel-art Mario worlds behind the existing Rainbow Road speed/RPM gauges. Characters are drawn into the scenery, without rectangular portrait crops. Each selection keeps one to three characters. The master switch and demo data still default **Off**.

![Three drive-mode scene previews](drive-mode-preview.png)

## Worlds and drive modes

| Selection | Characters | Scene |
| --- | --- | --- |
| Mario | Mario, Fire Mario | Blue-sky Mushroom Kingdom, clouds, hills and floating platform |
| Luigi | Luigi, Fire Luigi | Green pipe garden with foliage and teal sky |
| Princesses | Peach, Daisy | Pastel sky and twin princess castles |
| Toad Duo | Red Toad, Blue Toad | Cloudy Mushroom Kingdom hills |
| Bowser | Supplied Bowser face | Feathered face on the MPH side; otherwise black |
| Boo — Dark | Boo | Mirrored Boo behind MPH on black |
| Koopas | Green Koopa, Red Koopa, Kamek | Pipe-world landscape |
| Sky | Lakitu, Birdo | Airy clouds over distant mountains |
| Castle | Thwomp, Pokey, Spiny | Starry stone-castle landscape |

Choose a theme in the single **Theme** picker. Automatic drive-mode switching and the Comfort/Sport/Eco theme assignments have been removed; saved assignments from older versions are ignored.

The full-width scene covers only y=0..659 of the 1920×720 cluster. No new overlay extends into the native bottom 60 pixels. Gauges and readouts render above the artwork; smooth navy shading behind speed/RPM supports contrast. Actual warning visibility and contrast must still be verified on the vehicle.

## Installation

1. Turn any other Cluster Themes app Off first. Keep `cluster-render >= 0.5.1` installed.
2. Refresh `gladiator175/mario-mgu-gauges`, following `main`, in MGU Store. Update **Mario Cluster 0.4.45**.
3. Open the app and enable **Mario cluster On / Off** while parked.
4. Pick your theme. It stays selected across drive modes.
5. Verify speed/RPM readability, factory warnings, and that Off restores the stock display.

## Engine-off display

**Show in accessory or ignition-on mode** defaults On. The theme can appear in accessory state 5 or ignition-on state 7 while the cluster display service is available. The app releases the theme during drive-readiness ending state 12 and the existing shutdown guard remains active.

## Source and validation

The shipped source is `source.zip`. `build.py` extracts it and calls the pinned kit's builder with the SDK supplied locally by MGU Store. No BMW SDK, bench SDK, compiled app.js, firmware or prebuilt install bundle is distributed.

Unzip source.zip to inspect the source. `tools/generate-scenes.py` reproduces the eight unchanged 0.4.0 pixel compositions with Pillow. `tools/prepare-bowser-face.py` prepares the supplied Bowser photograph from `art/source-backgrounds/bowser-face.png`; only frame cropping, aspect-preserving nearest-neighbor scaling and the perimeter fade are applied. Native 960×330 RGBA scene textures upscale to 1920×660 behind the gauges. The texture dimensions, actual upload byte count, original composition metadata, default settings, drive-mode assignments, master switch, foreground ordering, reserved bottom strip and shutdown guard are checked by `tests/check-cluster.js` after building.

All eleven minimum packed plans use four layers and 10.25 MiB of double-buffered image memory, including the scene texture, under the renderer's eight-layer per-connection and 16 MiB shared image budgets. Other apps share this image budget.

Local source packaging was verified with the upstream bench SDK stub, excluded from the source bundle and all published files. This is not an on-car validation. The shader-budget checker reports no known crash threshold exceeded. The actual gauge shader compiled and rendered locally through EGL/OpenGL ES (Mesa), and the preview combines that shader with the actual text glyphs and background asset. This does not verify the vehicle's compositor or warning-display behavior. `python tests/check-bowser-source.py` checks source hashes, exact sampled RGB in the unfeathered interior, exact source sky outside the face and the circular fade into sky.

The 0.3.1 fix remains: no unused HmiMediaState manifest entry or runtime subscription requests media instance 1. Owner-VIN pairing, panel output target, native shutdown guards and read-only vehicle signals remain in place.

## Attribution

Engine, kit, shared code, original Sport geometry and center-screen controls derive from `bimmer-lab/apps @ ab81cee4d77859b531b21a118772c6b031455b78`. Existing notices and licences are preserved. `shared/cluster_render_client.js` retains MPL-2.0 and its author copyright. The eight retained 0.4.0 scenes are original code-drawn fan artwork. The 0.4.1 Bowser selection uses the owner-supplied bead-art face photograph, without redrawing its interior. The source photograph is included only to make the crop, scale and fade reproducible. Nintendo characters and BMW marks belong to their respective owners. This project is unaffiliated with Nintendo or BMW.

Unit-label font: [Super Mario 64 by Alex Solis](https://www.dafont.com/super-mario-64.font), listed 100% Free with author permission to use. The mushroom is the approved transparent pixel option A. `tools/prepare-045.py` reproduces the new assets; `tests/check-universal-labels.js` checks every theme for unclipped antialiased labels, full-color transparency and placement.
