# How to run the XMB

The **Xross Media Bar**, or **Visual Shell (VSH)** is the PSP's main UI.

<video class="video" preload="metadata" controls playsinline>
    <source src="/video/vshdemo.mp4" type="video/mp4">
    <p>Your browser does not support HTML video.
        Here is a direct <a href="/video/vshdemo.mp4" download>link to the video</a> instead.
    </p>
</video>

From version 2.0, PPSSPP supports running the XMB, or VSH (Visual Shell) as it's known internally.

You can also download the latest [development build](/devbuilds), which does include this functionality.

## Getting the firmware

The XMB is part of the PSP's firmware. If you're running 2.0 and have tried some games in it, you probably already have it installed. It can be installed the following ways:

* **Automatically from your games.** Almost every PSP game disc carries a firmware updater. From 2.0, when you start a game, PPSSPP installs the firmware from its disc if you don't have one yet, or if the disc's is newer than the one you have. You can turn this off in [Settings/Tools/PSP Firmware](/docs/settings/tools#psp-firmware). A game's info screen also has an "Install PSP firmware update" choice.
* **From an official update.** You can download the latest one, 6.61, [directly from Sony](http://du01.psp.update.playstation.org/update/psp/image/us/2014_1212_6be8878f475ac5b1a499b95ab2f7d301/EBOOT.PBP). Open the update in PPSSPP, and it'll offer to install it. You can also use "Install PSP firmware update" in Settings/Tools/PSP Firmware.

## Running it

1. Go to Settings / Tools / PSP Firmware and choose **Launch XMB**. On Windows and Mac, you can also choose `File -> Load XMB (VSH)` from the menu bar.

1. Enjoy playing around! You can launch homebrew and PS1 games from the Game menu, and they return to the XMB when you quit them. To put a UMD game or [UMD Video](/docs/reference/umd-video) disc in the drive, use Insert UMD on the pause screen.

Save states don't work while the XMB is running.

NOTE: None of this will work on PPSSPP versions before 2.0, except late development builds before it.

## File locations on the memory stick

If you want to use the XMB as a media player, you can, although it doesn't make too much sense to do so on modern hardware, unless you really like the PSP's music visualizer, for example.

NOTE: Folders directly under the root is only possible on Android if your memstick directory is NOT named PSP (see [Pitfalls](/docs/getting-started/save-data-and-storage#pitfalls)).
Otherwise the PSP directory is the PSP directory inside the memstick, so you can't place stuff outside (it's a bit complicated for legacy reasons).

### Downloadable apps

The app download mechanism isn't currently working, but you can for example install SensMe (obtained separately) to the memory stick the normal way (put its two files, EBOOT.PBP and SENSME.DAT in `PSP/APP/NPIA00013`), and it will launch, both from the XMB and from the Homebrew and Demos tab in PPSSPP.

### Music

Put your MP3 and other music files in any of these memstick locations:

* `/PSP/MUSIC`
* `/MUSIC`

The supoorted formats are:

* MP3 
* MP4 (AAC)
* WAVE (LPCM)
* WMA (only when activated)

For cover arts to be visible in playlists, you need to embed a 600x600 JPEG onto them, using a program that supports ID3v2.

### Pictures

* `/PICTURE`
* `/PSP/PHOTO`

Photos/pictures/images must be in 24-bit depth.
The supported formats are:
* JPEG (DCF 2.0 / Exif 2.21)
* TIFF
* GIF
* PNG
* BMP

### Video

* `/VIDEO`

Possibly more directories work. Files must have dimensions lower or equal to 720x480. Must be an:

* MP4 H.264 Baseline/Main with AAC audio
* AVI MJPEG with μ-Law(mulaw) or LPCM audio
* MP4 MPEG-4 Part 2 Simple Profile (Not tested!), AAC audio

So not that many video will actually work.

Thumbnails are JPEGs with filenames corresponding to video and with .THM extension instead of .JPG (e.g. output.mp4 - output.thm), dimensions 160x120.

#### Encoding video
##### AVI
If you want to encode a video to **AVI** format with PPSSPP playback, use this ffmpeg command line:

Encoding example by mavemvl with thumbnail:

```ffmpeg -i input.mp4 -c:v mjpeg -c:a pcm_s16le -s 480x272 output.avi -vf "thumbnail,scale=160:120" -c:v mjpeg -frames:v 1 -f image2 output.thm```

Without:

```ffmpeg -i input.mp4 -c:v mjpeg -c:a pcm_s16le -s 480x272 output.avi```


##### AVC
If you want to encode video to **AVC** for playback in PPSSPP and on the PSP, use these ffmpeg command lines.


Encoding example by Ahayri:

```ffmpeg -i "input.mp4" -c:v libx264 -profile:v main -level 3.0 -pix_fmt yuv420p -x264-params "ref=3:bframes=1:b-pyramid=none" -b:v 700k -vf "scale=480:272" -c:a aac -b:a 128k -movflags +faststart -f psp output.mp4```

With thumb:

```ffmpeg -i "input.mp4" -c:v libx264 -profile:v main -level 3.0 -pix_fmt yuv420p -x264-params "ref=3:bframes=1:b-pyramid=none" -vf "scale=480:272" -movflags +faststart -f psp output.mp4 -ss 00:01:00 -vframes 1 -s 160x120 -f image2 -c:v mjpeg output.thm```

Tweaked by mavemvl, also generates a thumbnail:

```ffmpeg -i input.mp4 -c:v libx264 -profile:v main -level 3.0 -bf 1 -s 480x272 -movflags +faststart -f psp output.mp4 -vf "thumbnail,scale=160:120" -frames:v 1 -f image2 -c:v mjpeg output.thm```
### Themes
You can customize your VSH with custom themes made by community.
Simply put them in `/PSP/THEME/` and select them in the **Theme Settings** in the VSH.
Oficially only PTF is supported. You can use plugins such as [ppsspp_simple_ctf_loader](https://github.com/Kethen/ppsspp_simple_ctf_loader/releases) to make CTF themes work. CXMB will not work even with CFW.
