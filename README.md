# Mario Cluster — BMW 540i xDrive

Version **0.4.0** adds continuous original pixel-art Mario worlds behind the existing Rainbow Road speed/RPM gauges. Characters are drawn into the scenery, without rectangular portrait crops. Each selection keeps one to three characters. The master switch and demo data still default **Off**.

![Three drive-mode scene previews](drive-mode-preview.png)

## Worlds and drive modes

| Selection | Characters | Scene |
| --- | --- | --- |
| Mario | Mario, Fire Mario | Blue-sky Mushroom Kingdom, clouds, hills and floating platform |
| Luigi | Luigi, Fire Luigi | Green pipe garden with foliage and teal sky |
| Princesses | Peach, Daisy | Pastel sky and twin princess castles |
| Toad Duo | Red Toad, Blue Toad | Cloudy Mushroom Kingdom hills |
| Bowser | Bowser, Shy Guy | Twilight castle towers and lava accents |
| Ghosts | Boo, Goomba, Piranha Plant | Haunted twilight houses and stars |
| Koopas | Green Koopa, Red Koopa, Kamek | Pipe-world landscape |
| Sky | Lakitu, Birdo | Airy clouds over distant mountains |
| Castle | Thwomp, Pokey, Spiny | Starry stone-castle landscape |

Fresh installs enable **Change with SPORT / COMFORT / ECO PRO**, with Comfort → Mario, Sport/Sport Plus → Bowser, and Eco Pro → Luigi. Saved preferences remain in effect on an update: if automatic changes were previously Off, enable the setting. Each mode can be assigned any of the nine worlds, or Off. Manual selection remains available with automatic mode selection Off.

The full-width scene covers only y=0..659 of the 1920×720 cluster. No new overlay extends into the native bottom 60 pixels. Gauges and readouts render above the artwork; smooth navy shading behind speed/RPM supports contrast. Actual warning visibility and contrast must still be verified on the vehicle.

## Installation

1. Turn any other Cluster Themes app Off first. Keep `cluster-render >= 0.5.1` installed.
2. Refresh `gladiator175/mario-mgu-gauges`, following `main`, in MGU Store. Update **Mario Cluster 0.4.0**.
3. Open the app and enable **Mario cluster On / Off** while parked.
4. Enable **Change with SPORT / COMFORT / ECO PRO** if needed, then assign the three mode backgrounds in All settings.
5. Verify speed/RPM readability, factory warnings, and that Off restores the stock display.

## Engine-off display

**Show with ignition on, engine off** defaults On. It allows the theme when BMW reports ignition-on state 7, without requiring engine RPM. The cluster must be powered. Select this in the app's settings and use the vehicle's supported ignition-on state without starting the engine.

Radio/accessory-only state 5 (WOHNEN), vehicle-off states, drive-readiness ending state 12, and unknown/transitional states retain the upstream switch-off guard. This app does not wake the cluster, keep the vehicle awake, bypass battery management, or map new layers during shutdown. Availability with the engine stopped depends on the vehicle's actual reported state and powered display service.

## Source and validation

The shipped source is `source.zip`. `build.py` extracts it and calls the pinned kit's builder with the SDK supplied locally by MGU Store. No BMW SDK, bench SDK, compiled app.js, firmware or prebuilt install bundle is distributed.

Unzip source.zip to inspect the source. `tools/generate-scenes.py` reproducibly draws the new pixel compositions with Pillow; it uses no uploaded image crops. Native 960×330 RGBA scene textures upscale to 1920×660 behind the gauges. The texture dimensions, actual upload byte count, original composition metadata, default settings, drive-mode assignments, master switch, foreground ordering, reserved bottom strip and shutdown guard are checked by `tests/check-cluster.js` after building.

All nine minimum packed plans use four layers and 10.27 MiB of double-buffered image memory, including the scene texture, under the renderer's eight-layer per-connection and 16 MiB shared image budgets. Other apps share this image budget.

Local source packaging was verified with the upstream bench SDK stub, excluded from the source bundle and all published files. This is not an on-car validation. The shader-budget checker reports no known crash threshold exceeded; GLSL compilation and live compositor behavior were not verified in this environment.

The 0.3.1 fix remains: no unused HmiMediaState manifest entry or runtime subscription requests media instance 1. Owner-VIN pairing, panel output target, native shutdown guards and read-only vehicle signals remain in place.

## Attribution

Engine, kit, shared code, original Sport geometry and center-screen controls derive from `bimmer-lab/apps @ ab81cee4d77859b531b21a118772c6b031455b78`. Existing notices and licences are preserved. `shared/cluster_render_client.js` retains MPL-2.0 and its author copyright. The new scene compositions are original code-drawn fan artwork based on the owner's requested Mario subjects and sky references; they are not extracted Nintendo sprites. Nintendo characters and BMW marks belong to their respective owners. This project is unaffiliated with Nintendo or BMW.
