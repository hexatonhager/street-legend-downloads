# Street Legend — Android test builds

Public APK downloads for **Street Legend**. Source code is private; this repo only holds download notes.

## v0.13.0 — Phase 9: Night Run (latest)

- Release page: https://github.com/hexatonhager/street-legend-downloads/releases/tag/v0.13.0
- **APK download:** https://gofile.io/d/piCXEagL
- File: `street-legend-phase0-v0.13.0-testdrive.apk`
- Size: 65,484,689 bytes (62.4 MiB)
- SHA-256: `2b492093c6054ce89df2adda61125308a769c059c2abae15163fbd3596bcda9e`
- Package: `com.streetlegend.testdrive`, version 0.13.0 (code 17), minSdk 24 (Android 7.0), targetSdk 36, arm64-v8a and armeabi-v7a, debug signed.

On the phone, open the download link, tap the APK file and allow "Install unknown apps" if asked.

### What is new in v0.13.0

- **Graphics:** night-street lighting with start-grid street lights and light cones, clearcoat paint, chrome, glass and rubber materials with reflections, smoother body shading, wet-road sheen, glow, haze and sharper shadows. Cars keep the 1990-2005 designs and phone-friendly shaders.
- **CAR LOT 3D preview:** each car is shown as a real 3D model before buying. Drag or use ROTATE 90° to turn it. The active car has an ACTIVE tag and the previewed car has a VIEWING tag and amber outline. The same preview and rotate controls work in the garage.
- **Sound:** 43 original generated samples replace the synth tones: engine and rasp loops and gear shifts for I3, I4, I6, V6, V8, V10 and twin-rotor; induction, supercharger, blow-off, exhaust crackle on lift, tyres, drift, road, handbrake, limiter, nitrous, crash thud and menu sounds. The turbo whistle is soft and low in the mix. A mix check keeps peaks and harsh high tones in check.
- **Straight-line stutter fix:** the chase camera no longer gets physics interpolation on top of the car's interpolated pose. Straight driving at speed now measures as smooth as a slide. Handling and physics are unchanged.

Handling, the garage flow and old saves are unchanged.

### Checks

- New phase 9 tests: 41 checks, fails=0.
- All old suites pass (phase 2 to phase 8, save, controller, input, engine, shape, gearbox, perf, dynamics, stability, car).
- APK signature, manifest, version 0.13.0 (code 17), native libraries and 43 packaged sound samples checked.
- Not checked on a real phone.

Freebuff Sites is paused because the account object-storage limit is full, so v0.13.0 uses the mirror link above. The Freebuff Sites worker and manifest are ready in the project for a later upload when storage is free.
