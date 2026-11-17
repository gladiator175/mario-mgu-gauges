# Mario M Sport — private 540i xDrive app

Angular M Sport-inspired gauges with Rainbow Road perimeter bands and hand-drawn vector character badges. Eco Pro selects Luigi; Comfort and Adaptive select Mario; Sport and Sport Plus select Bowser. The read-only FES driving-mode signal selects the character. Missing or unknown modes show a neutral badge and an unavailable label. Speedometer: 0–200 mph. Tachometer: 0–8000 RPM. Gear, oil and coolant appear only when received. Values older than three seconds become unavailable. No demo data is used in the vehicle app.

## Status
Source ready; not tested on the owner’s MGU. Version 0.2.0 is an experimental source-built app, not a verified vehicle release. This runs on the CENTER iDrive display; it does not replace, patch or cover the factory instrument cluster or its safety indicators. The 200 mph scale does not change any vehicle speed limiter.

## Private use
The repository is private. The app checks a SHA-256 hash of the VIN supplied by MainApp at launch and fails closed if absent or different. The complete VIN is not stored in source. This is a convenience vehicle check, not cryptographic licensing: an owner with source access or a modified launcher can bypass it. No remote VIN transmission, no telemetry upload and no tokens are embedded.

## Installation from your phone / car
Private repository authorization in MGU Store must be confirmed before installation. Do not make this repository public to work around access. The MGU Store GitHub App must be allowed access to this repository. Once private-source access is working, add `gladiator175/mario-mgu-gauges` under Store Sources, then install Mario M Sport. Dependencies are idrive7-renderd >= 2.1.7 and mgu-inputgate >= 1.0.0 from their trusted source. Store builds the app using the SDK already on the owner’s unit; no BMW SDK is distributed here.

## Data compatibility
Read-only SOME/IP subscriptions use the upstream kit’s documented BMW scales: speed = raw × 0.015625 km/h, divided by 1.609344 for mph; RPM = raw × 0.25; temperatures = raw − 48 C. These are firmware signals, not blanket access to every DME value. Unsupported fields remain unavailable. No diagnostics, flashing, coding, fault clearing or DME writes are performed. Firmware compatibility and actual values must be checked in the car while parked.

## Preview and checks
Application source, preview, tests and the pinned kit are in `source.zip`. Extract it to inspect or edit them. The root `build.py` expands this bundle for the Store automatically. Open `preview/index.html` from the extracted source for a browser-only simulated preview with speed/RPM sliders. It cannot read the car and cannot activate the installed app. Run `node tests/model.test.js` and `node tests/runtime.test.js`. Twenty native render states were checked: every character mode, zero/maximum/missing values and locked screens. JavaScript syntax was checked locally; no write-enabled CI workflow is installed. On-car packaging requires the owner-provided SDK and the unit’s interface catalog; No hardware test has been performed.

## Upstream attribution
The MGU app kit and build tools are copied from hexlay/idrive7-custom-apps at commit 03e7912ff5d8972a1e9648e846b70b604dbad935. Upstream licensing is preserved in LICENSE, LICENSE.MIT and the kit files. The reference apps are not copied. Gauge application source and vector artwork are newly authored for this project. Nintendo and BMW trademarks belong to their owners; no affiliation is claimed.
