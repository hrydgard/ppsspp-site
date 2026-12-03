---
position: 2
---
# FAQ - Frequently Asked Questions

Quick answers to questions that are frequently asked.

## How can I run my real PSP games in PPSSPP?

You need to have your PSP games as .ISO, .CSO or .CHD files. I do not have the right to distribute those with the app, so you'll have to provide them on your own.

To convert your real PSP games for use with PPSSPP, see [this article](/docs/getting-started/dumping-games).

## PPSSPP is awesome! How do I donate to the project?

Buy [PPSSPP Gold](/buygold)! Available for Android, iOS, Windows and macOS. It's the same as the regular version functionally (see [Why Gold?](/docs/reference/whygold)), but by buying it, you support the future development of PPSSPP.

## If I buy PPSSPP Gold for Android, can I also download PPSSPP Gold for PC/Mac? Or vice versa?

See the [Cross Licensing](/requestgold) page!

## Why is the emulator called PPSSPP?

Why not? The domain name ppsspp.org was available, unlike the corresponding domains for many other alternatives I considered. Today I probably would have named it something different and more pronounceable. At least it's kinda fun watching various YouTube personalities try to pronounce it - sorry!

I also invented a "backronym": Playstation Portable Simulator Suitable for Playing Portably.

## Where can I get PPSSPP for iOS?

PPSSPP can run on most modern iOS versions, and is now available on the App Store, in addition to sideloading. On sideloaded versions, the JIT works, but the App Store versions are generally fine too. See the [Downloads page](/download) for links and more info.

<a name="vita"></a>

## Will PPSSPP be able to emulate the PS Vita in the future?

No. PS Vita has a completely different machine architecture, much more powerful than the PSP and with different security technologies. I don't have either the information needed nor the time.

Do look into the [Vita3K](https://vita3k.org/) project though! They are making good progress, although game compatibility is still quite low.

## How do I install game DLC?

See [How to install DLC](/docs/getting-started/how-to-install-dlc).

## Do I need a BIOS file to run PPSSPP, like I would with PSX/PS1 and PS2 emulators?

No. PPSSPP simulates the BIOS and the entire internal operating system, so PSP games run without any firmware files.

Starting with PPSSPP 1.21 (and current [development builds](/devbuilds)), PPSSPP can optionally use real PSP firmware too. It's not needed for PSP games, but it gets you the [original system fonts](/docs/getting-started/using-original-fonts), and it's needed to [run the XMB](/docs/getting-started/how-to-run-the-xmb) (the PSP's main menu) and to run PS1 games. You don't need to dump it from a PSP: almost every game disc carries a firmware update, and PPSSPP installs it automatically when you start a game. You can also install one from an official PSP update file in [Settings / Tools / PSP Firmware](/docs/settings/tools#psp-firmware).

<a name="gold"></a>

## Can PPSSPP play PS1/PS2/PS3/PS4/PS5/Vita games? Can it play PSX EBOOTs? Can it play GTA 5? Can I play my old PC games?

No, with one exception: PS1 games in the PSP's EBOOT format (PlayStation Store downloads, and EBOOTs converted with tools like popstation) run through the PS1 emulator built into the PSP firmware, starting with PPSSPP 1.21 (and current [development builds](/devbuilds)). This needs an installed firmware (see above), and is still experimental. Plain PS1 disc images (BIN/CUE and similar) won't run.

## Can I use my gamepad to control PPSSPP?

Yes, PPSSPP has built-in XInput and DirectInput support on Windows so it will "just work" with any Xbox 360 pad and most other pads that you plug into your PC.
On Android, many Bluetooth gamepads like iPega Red Knight work just fine, sometimes with a few limitations.

See [Recommended hardware](/docs/getting-started/recommended-hardware#controllers) for controllers that are known to work, and [Control settings](/docs/settings/controls) for mapping. If it doesn't work, see [Game controller problems](/docs/troubleshooting/control-stick-problems).

## My Xbox or PlayStation joystick doesn't work on Android

Apparently, some accessibility options can interfere with joystick functionality. Try turning any accessibility settings off in Android settings. This behavior has been seen on Google Pixel phones. [More details here](/docs/troubleshooting/control-stick-problems).

It seems like apps like Quick Cursor that draw over other apps can also cause this, by seemingly taking over joystick input.

The bug has been reported to Google, still no fix: [issue report](https://issuetracker.google.com/issues/163120692?pli=1)

## What's the use for the bindable second analog stick?

No variant of the PSP itself ever had a second analog stick, but there are [plugins](/docs/reference/plugins) for a few games that allow it to be used for camera control. This is not something that can be done generically, of course.

Also, there are a few "HD Version" PSP remasters that were released on the PS3 by including a PSP emulator made by Sony. These can inherently use the second stick. There are 4 of these games, all Japanese:

* MONSTER HUNTER PORTABLE 3rd HD Ver.
* K-ON Houkago Live HD Ver.
* Shin Sangoku Musou Multi Raid 2 HD Ver.
* Eiyuu Densetsu Sora no Kiseki (3 editions: FC Kai, SC Kai, 3rd Kai) HD Edition.

## Can I play ad hoc multiplayer locally with two instances of PPSSPP?

Yes, although it's not a super smooth experience. Follow this:

* Change ["Ad hoc server address"](/docs/settings/network#change-ad-hoc-server-address) to localhost
* Enable ["Built-in ad hoc server"](/docs/settings/network#enable-built-in-ad-hoc-server)
* Start a second instance (File -> Open New Instance on Windows).

Sharing controls between the two instances can be an issue though..

For playing with others, see the [Multiplayer quickstart](/docs/multiplayer/quickstart).

## Can I access and login to the PlayStation Store from within PPSSPP?

No, this is unfortunately not possible.

## Can PPSSPP play UMD video discs?

Yes, finally - in 1.21, if you have a PSP firmware installed. [More information here](/docs/reference/umd-video).

## Why are many of the graphics settings disabled?

Uncheck ["Software rendering"](/docs/settings/graphics#software-rendering). When that's active, many settings are not relevant (they don't do anything when the software renderer is on) and are thus disabled.

## Why do cutscenes and videos look so blurry?

The prerecorded video cutscenes on the PSP are of wildly varying quality, but the common denominator is that they were all judged to be "good enough" for the small low-resolution screen of the real actual PSP. They were never meant to be played on modern devices with large, bright screens, so quality is often just good enough to be passable on a real PSP screen, in order to save disk space for example, unfortunately. Not much that can be done.

<a name="xmb"></a>

## Can you get PPSSPP's menu to look like the real PSP?

From PPSSPP 1.21 (and current [development builds](/devbuilds)), you can run the real thing, the "Cross media bar" (XMB), from an installed PSP firmware. See [How to run the XMB](/docs/getting-started/how-to-run-the-xmb).

PPSSPP's own menu won't be made to look like it, though. The XMB design is Sony's, and it would be
hard to use on touchscreens or with a mouse. PPSSPP tries to have the same UI everywhere for practical reasons.

<a name="arm64win"></a>

## What is PPSSPP Windows for ARM64?

Since a few years, Windows is not only available for x86 and x86-64 compatible PCs, but also for so-called "Windows on ARM" laptops, such as the Surface Pro 9 with 5G, or the Lenovo ThinkPad X13s. These can run x86 apps but since they have to be runtime-translated, this has a performance penalty.

PPSSPP Windows for ARM64 is a native build of PPSSPP for these devices, enabling utilizing their full performance potential.

## Is it generally better to use stable or dev (git) builds?

Usually, git builds are pretty stable and include all the recent fixes, but sometimes they have bugs that haven't been fixed yet and weren't there in the last stable version. So it's up to you. Beware that save states saved in dev builds may not be compatible with the stable builds, see [Updating PPSSPP](/docs/reference/how-to-update#save-data-compatiblity).

## Save states seem slower in 1.12+. What can I do?

Disabling [save state backups](/docs/settings/system#savestate-slot-backups) will make save/load faster, but also disables save/load undo.

## Pressing Rewind says "No rewind save states available". How do I use it?

Rewind is off by default. Turn it on by setting *Rewind Snapshot Interval* in *Settings > System*. See [Rewind](/docs/reference/rewind) for how it works.

<a name="memstick"></a>

## Where is the Memory Stick folder with my save data?

The real PSP stored save data on a Memory Stick, similar to today's SD cards. PPSSPP simulates the Memory Stick with a folder. Inside, you'll find a PSP directory, and within there's SAVEDATA (for real PSP saves) and PPSSPP_STATE (save states), for example.

If you have PPSSPP 1.12 or later and are on desktop, you can open it directly from within the emulator. Just go to Settings/System and choose Open Memstick Folder.

Where it is depends on the platform:

* Windows: Either in the directory "memstick" in PPSSPP, or in your documents directory. There's also an additional shortcut, just choose "File->Open Memstick Folder..." to find it. You can also [move it](/docs/getting-started/save-data-and-storage-windows).
* Mac/Linux: Look in `.config/ppsspp` in your home directory. Some distributions may have it in other places.
* Android: In older versions it was always in the `/PSP` directory at the root of your shared storage. In Android 11 and later with PPSSPP 1.12 or later, it's configurable. [More information here](/docs/getting-started/save-data-and-storage).

## What are the PC CPU and GPU requirements?

Any reasonably modern CPU will be just fine (see [Recommended hardware](/docs/getting-started/recommended-hardware)), and any GPU that can handle OpenGL 3.0 should have no issue. You should make sure to install the latest graphics drivers available though. Windows Vista or later is required, Windows 7 or higher is recommended. Vulkan will likely help performance where available, also try D3D9 or D3D11 if OpenGL is slow by changing the [backend](/docs/settings/graphics#backend) in settings. On some older computers, you may need to use the D3D9 backend, but it should be a last resort as it's slightly less compatible than the others.

## Where are the "git" versions people are talking about?

[Here](/download#devbuilds).

## What are CSO files?

CSO are compressed ISO files that can be played directly, decompressing on the fly. Very useful to save space on your Android device, for example. [maxcso](https://github.com/unknownbrackets/maxcso/releases) is a great program to create CSO files. Of course, there are others around the web, too. See [Compressed ISO formats](/docs/getting-started/dumping-games#cso).

## What are CHD files?

That's just a different standard for compressed ISO. The format originally meant CHD, compressed hard drive, because it originated in the arcade emulator MAME to store dumped hard drives. Use the DVD setting when compressing to CHD, although it doesn't matter much. See [how to compress to CHD](/docs/getting-started/dumping-games#chd).

## I've managed to fix a bug, how do I get the fix into PPSSPP?

If you know GitHub, you know the drill - just make a pull request with the changes, in a clone of the [PPSSPP repository](https://github.com/hrydgard/ppsspp). If you don't know Git(Hub), feel free to [ask for help](/contact).

## My favorite game doesn't work in PPSSPP. What can I do?

First, check the [Troubleshooting](/docs/troubleshooting) guides, in case it's a settings problem. Otherwise, you can either [help out with fixing it](/docs/development), or wait until someone does.

## What is the JIT and why can't we use it on iOS?

To emulate advanced systems like the PSP fast, the emulator needs to translate the machine code language of the PSP to the machine code language of your PC or mobile device at runtime. This is done with a **"Just-In-Time recompiler"** or JIT, also known as a Dynarec. PPSSPP has JITs for x86 and ARM, 32-bit and 64-bit.

For a JIT to function, an app needs to have the ability to generate machine code at runtime. This is allowed on Windows, Mac, Linux and Android, while it is disallowed in App Store apps on iOS. See [PPSSPP for iOS](/docs/reference/ios-support#limitations).

## How do I turn off buffered rendering in PPSSPP 1.14 or later?

The option is still there, but now it's under "Speedhacks" and called ["Skip buffer effects"](/docs/settings/graphics#skip-buffer-effects).

Note that it may cause various rendering issues and missing graphics depending on the game, just like before.

## How do I get the IPEGA Red Knight (and similar IPEGA pads) to work with PPSSPP?

First, make sure you have charged it to the max once. If you don't, the normal Android mode will not work!

Then, just flip the power switch to on, and press Home+X to start it in Android mode. After that, things should just work! You may want to tweak the controls a little bit in Control Mapping but the defaults are mostly okay.

## My Android TV says "you don't have an app that can do this"

This means that your Android TV is missing a file browser app. These should normally be included with the OS. See [I can't pick a folder on Android](/docs/troubleshooting/cant-pick-folder) for workarounds.

It may work to install this app: [AnExplorer on Google Play](https://play.google.com/store/apps/details?id=com.tooltorule.filemanager.pro&hl=en&gl=US). Thanks to AMoose84 for the tip.

## How can I set a background image?

[Settings/System/Set UI background](/docs/settings/system#set-ui-background).

This is, however, currently not available on iOS due to current lack of support for the OS image file picker. Instead, you can use some file manager to copy your image to `PSP/SYSTEM` inside the PPSSPP app folder.

## My app is on the PPSSPP Homebrew Store and I do not approve!

Shoot me an e-mail (`hrydgard+ppsspp@gmail.com`) and I'll remove it. The apps that are currently in it, and their distribution terms, are listed [here](/docs/reference/homebrew-store-distribution).

## Where can I find the privacy policy?

Here: [The PPSSPP privacy policy](/privacy)

## Can PPSSPP play GTA 5?

No, it can't.

## Is it possible change the date/time of the emulated PSP clock?

No. You can change the date/time of your host device's clock though to get the same effect, though it's strongly recommended not to do that, due to a lot of weird things happening to savegames and stuff - many games are sensitive to wrong date/times.

## Does PPSSPP work on Chromecast?

This is not currently actively supported. In theory it should work, but many people have reported problems with [folder selection](/docs/troubleshooting/cant-pick-folder) and file permissions.

## Does PPSSPP work on Chromebooks?

Chromebooks can run the Android version of PPSSPP. However, it's not tested very actively.

## Is the .CHD file format supported for ISOs?

From version 1.17, yes. See [What are CHD files?](#what-are-chd-files) above, and the [CHD section](/docs/getting-started/dumping-games#chd) of the Dumping games page.

## The texture replacement pack for Tactics Ogre doesn't work on Steam Deck!

This is due to a mistake by the makers of the [texture pack](/docs/reference/use-texture-replacement), and the case-sensitivity of the file system on the deck.

Simply rename the UI folder to ui, and the Profile folder to profile, and it will work just fine.

## My SD card won't work for loading games after upgrading to Android 13!

There have been a couple of reports of this, and one person reported being able to solve the problem by reformatting the SD card from scratch, and copying back the stuff on it. Still unclear what was going on.

In general, SD cards are a bit iffy on the more recent Android versions and can have some really strange problems, unfortunately.

## Why is the screen shaking in Gran Turismo?

The game attempts to use the blurriness of the PSP's screen to implement an early form of TAA (temporal anti aliasing) by shaking the screen by half a pixel every frame.

This can be turned off inside the game itself, by going to "Options -> Display Settings -> Video Output" and enabling "External Video Output".

## Why can't I see the MSAA setting on my device?

[MSAA](/docs/settings/graphics#antialiasing-msaa) is only supported when the Backend setting is set to Vulkan (or Metal, from 1.21). Also, the Vulkan driver on your device must be modern enough to support the `VK_KHR_depth_stencil_resolve` extension - if it doesn't, the setting won't show up.

## How can I remove the touch screen menu button on iOS?

You can't, because iOS doesn't have a built-in back button, so there's no other way to go to the pause menu. And this is required functionality for using things like save states, changing settings etc. So, it's enforced. In a future version, we might make it movable.
