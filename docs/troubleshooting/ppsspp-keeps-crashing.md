# PPSSPP keeps crashing!

## Step 1: Don't panic

There are still some games that just don't work yet in PPSSPP, and we're always fixing bugs.

If PPSSPP crashes right away, before you even start a game, [scroll down to the bottom](#crashing-on-startup).

## Step 2: Change your settings

Some settings, especially ones meant for speed, can cause crashes.  Under System, there's a way to reset PPSSPP's settings to defaults.  Try this first of all.

Otherwise, try turning off (in order):

* Enable cheats (under System)
* Enable networking/WLAN (under Network)
* [Fast memory](/docs/settings/system#fast-memory) (under System)
* [Change CPU Clock speed](/docs/settings/system#change-emulated-psp-s-cpu-clock-unstable) (under System)
* Anything under Speed hacks (under Graphics)
* Frameskipping (under Graphics)

The first four are the most common causes, by far.

If you had to turn off "Frameskipping" or "Fast memory" - you've found a bug.  The other settings can be unstable.

## Step 3: Check your disc file

[Check the CRC of your ISO](/docs/troubleshooting/game-wont-load#make-sure-your-iso-file-is-ok), and make sure it's a good copy.  Sometimes files can become corrupt, and if you downloaded it, you may easily get a hacked/broken/partial disc.  See [How to get games](/docs/getting-started/how-to-get-games) to learn how to get games that will work properly.

## Step 4: Update your drivers (PC only)

Even if you play other amazing games which don't crash, your video drivers can still be the problem.  Emulators tend to use features of video drivers that most other games don't.  Authors of emulators routinely discover bugs in video drivers for this reason.

Updating your operating system or drivers (if they come separately) often tends to help.  With some old video cards, there may be specific versions that work best - search the forum or Google for your card.

Also, if you changed graphics cards - especially from an AMD or ATI card - you may have old drivers on your system that can cause problems.  There are driver removal tools to uninstall these drivers, which may fix issues.

## Step 5: Try the latest version

PPSSPP often gets fixes and updates.  Even if you're using the latest stable version, the [latest git build](/download#devbuilds) may work even better, and may have already fixed any issue you're hitting.

## Step 6: Check the forum and reports

[PPSSPP's forum](https://forums.ppsspp.org/) has info on whether the game works for other people, and [PPSSPP's reporting section](http://report.ppsspp.org/games) logs reports people made from PPSSPP, along with their system details.

This can help you find if there's a certain version of PPSSPP that used to work, or a certain CRC that's known broken, or even if it just has never worked for anyone.

## If all else fails

Try to find a good way to reproduce the crash, and create a log of the crash.  On Android, an ["adb logcat"](/docs/troubleshooting/gettings-logs) can help a lot, and on Windows, running DebugLog from a git build will generate a log.

Make sure to search for an issue first, and if you can't find one, create one.  Remember to include as much information as you can.

## If you can't get any log/error message

### For Windows

Try to run PPSSPP in safe mode or with clean boot enabled

Turn off any programs that might cause issues

### For Android/iOS

Turn off any apps that might cause issues. Turn off accessibility settings.

Restart your Device

## Crashing on startup?

If you're getting crashes on startup, before even launching a game, the best things to try are:

1. [Try the latest version](#step-5-try-the-latest-version) - it may already be fixed
2. Restart your device
3. PC only - [update your drivers](#step-4-update-your-drivers-pc-only), and uninstall drivers from all devices
4. Linux only - check for platform bugs, often Mesa or driver issues are known
