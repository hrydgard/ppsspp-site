---
slug: known-issues-2.0
title: Known 2.0 issues: Performance, UWP, old iOS, AYN Thor/Odin
authors: hrydgard
tags: [releases]
---

The 2.0 release has gone well so far, but a few regressions and new features broken on certain platforms snuck in as always, as it's impossible test everything (although I try!). These issues will be fixed in 2.0.1, along a few more minor things:

## GPU performance with Vulkan

Something slowed down some mobile GPUs a lot in Vulkan, in certain games. I'm chasing it down.

## AYN Thor/Odin: Accidental dual screen detection

The new TV mode triggered accidentally on these devices, Odin is dual screen and apparently Thor also thinks that it's dual screen. Workaround: In Graphics settings, change `External Display` to `Mirror / Off`. Done! A proper fix is coming on 2.0.1.

## UWP: Crash on game start

The UWP build can be run on Xbox. Unfortunately, when we changed to the IR-based JIT recompiler, we failed to test that it worked with the "Masked memory" trick that we only use on x86-64 in the UWP build. A fix is coming, but in the meantime, use the IR Interpreter CPU core, or just wait for 2.0.1.

## iOS: Crash on startup

iOS has been fully switched to a new Metal-based rendering backend. This one failed to take into account some features that can be missing on certain older iOS devices. A fix is coming in 2.0.1.

## iOS: Overlay images not working

These are only working on, well, all other platforms right now. Fix coming in 2.0.1.

## But when?

2.0.1 is planned for early next week, around December 14. Stay tuned!