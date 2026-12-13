---
position: 1
---
# Graphics settings

PPSSPP has a large amount of settings to change the way graphics are rendered, but most of them are generally fine to leave at their defaults.

See the [Recommended settings](/docs/settings/recommended) for ideas on how to optimize for low-end, high-end and latency.

## Rendering mode

### Backend

Lets you choose which rendering API PPSSPP should use to draw graphics.

We have implemented support for a few of the most common graphics APIs:

* Vulkan: The recommended backend on most devices, if available. On Mac, this will use MoltenVK if available.
* OpenGL: The compatibility option on Android, and available on a lot of other devices too.
* D3D11: Windows-only. Good alternative to Vulkan if you're on Windows, very fast and high compatibility.
* D3D9: Windows-only. Mainly useful on very old laptops with Intel GPUs. It's no longer available from PPSSPP 1.20.
* Metal: Mac and iOS only, from PPSSPP 2.0 (and current [development builds](/devbuilds)). It's not the default yet.

On some Android devices, you can also load [custom Vulkan drivers](/docs/reference/custom-drivers).

### Device

If you have multiple available GPU devices, they'll be listed here. Pick the fastest one, of course.

On AMD Zen machines with an NVIDIA GPU you might find an unexpected "AMD Graphics" device here. That's because these CPUs contain a very small integrated GPU. Don't bother with it.

### Rendering resolution

Sets the resolution to render at as a multiplier of the PSP's original resolution. Setting it to higher values
than 1x can affect performance, depending on your hardware, but will create a much nicer and sharper image.

4x is almost exactly equal to 1080p (1920x1088 vs 1920x1080), and if you have your monitor set to that, PPSSPP will automatically cut off 4 pixels (1 original PSP pixel) at the top and bottom of the screen to make it fit. The same goes for even multiplies of this case such as 4K resolution.

You might get a bit of extra antialiasing by setting the resolution higher than what your monitor can do, and letting the emulator downscale, there are also a few postprocessing filters that do a good job helping out with that. But it's better to use MSAA in Vulkan.

Not all games work perfectly in higher resolution, as PSP games were made to run at exactly 480x272 and only tested at that resolution. The most common artifact is thin lines between elements in menus and HUD (see [The graphics don't look right](/docs/troubleshooting/graphics-dont-look-right)). This can sometimes be worked around by using texture upscaling, but is not always practically fixable, and might have other problems.

Higher resolutions have obvious benefits for 3D games, but 2D games can benefit too, depending on their style. If it's mostly just pixel-aligned sprites art like in King of Fighters (typical of ports from 2D consoles) there won't be any benefits. If they scale and rotate stuff (think Patapon) or use vector graphics like loco roco, that will look better at higher rendering resolutions.

### Software rendering

The software renderer is mostly more accurate, but runs a lot slower than using the GPU to render. It also doesn't allow for rendering at higher resolutions, it's limited to 1x and ignores a lot of settings.

Can be useful for development, or a small number of games (like [Darkstalkers](/docs/reference/strange-games#darkstalkers), where it's forced on) and homebrew apps that the hardware renderers can't currently handle properly (Brooktown High for example) or if you just like the look of authentic PSP rendering with dithering and so on.

### Antialiasing (MSAA)

This is the best quality antialiasing you can get in PPSSPP, but it's currently only implemented in the Vulkan backend (and in Metal, from PPSSPP 2.0 (and current [development builds](/devbuilds))). On most Android GPUs (ARM Mali, Qualcomm Adreno, PowerVR) the MSAA levels are marked with a warning icon. Use if if it's available, crank it up to 8x if your GPU can handle it for ultra smooth edges on things.

### Replace textures

This is a more accessible location for the same setting over in Developer Tools. It allows loading texture packs with higher resolution textures, that fans have created for some games.

See [Using texture replacement packs](/docs/reference/use-texture-replacement) for more info.

## Display

### Fullscreen

Should be self-explanatory.

### Display layout & effects

Allows you to move around and stretch the actual PSP display on the screen as desired, and additionally
apply various optional post-processing effects, some of which are documented below:

* FXAA Antialiasing - a cheap but not that effective method of antialiasing
* Vignette - darkens the image towards the corners, which looks a bit filmic
* Scanlines - creates a CRT screen like effect by drawing horizontal lines. Note that this doesn't make
  that much sense because the real PSP had an LCD screen, but I guess could be cool for some arcade ports.

### VSync

Tries to avoid presenting a new image in the middle of your monitor's display refresh, by using whatever option is available to do so. From 1.20, on is almost always the best setting.

### Low latency display

In Vulkan, the "Mailbox" present mode is non-tearing and has almost as good latency as vsync off. That's what's used if this box is checked.

Unless you require "exclusive fullscreen" on your hardware (maybe you use VRR), it's recommended to use it, especially on 60hz displays. Framerate may be very slightly less consistent but it's generally worth it for the reduced latency.

However, if you are experiencing issues with framerate or smoothness, especially on Windows 10, try turning this off. See also [Minimizing latency](/docs/settings/recommended#minimizing-latency).

## Framerate control

### Frame skipping

Especially on mobile platforms, the graphics rendering can be the performance bottleneck. Hence, speed
can be improved by simply skipping the rendering process on every other frame, or more. The drawback
is of course that the framerate will decrease, and in some cases there can be flickering issues.

The sub-setting Frame Skipping Type, which was generally not very useful, was removed in PPSSPP 1.20.

### Auto frameskip

Not generally recommended for use, only use on very low-power devices. Will automatically vary frameskip from 0 up to the current frameskip setting.

### Alternative speed 1/2

Lets you set an alternative speed to play at, that can be toggled with a bindable key or button.

Useful for passing very tricky sections in games in slow motion, or for speeding things up in a
more predictable manner than using the unlimited fast-forward key.

Unfortunately due to how the way this works, audio will glitch and crackle at any other speed than 100%. This can be reduced by setting ["Playback mode"](/docs/settings/audio#playback-mode) to "Smooth" in Audio settings.

## Lens flare occlusion

Some games implement lens flare effects by having the CPU read directly from the Z buffer to check whether a pixel is occupied by say a building, or if the lens flare should be drawn. Reading from the Z buffer like this asynchronously using the CPU is not possible on PC or Android, it requires us to read back the entire Z buffer image to RAM which is very slow.

For this reason, we have implemented a Z-only software renderer that runs on the CPU, which lets these readbacks work. This takes quite a bit of CPU though so it's only enabled in affected games, like Wipeout Pure. If you rather have inaccurate lens flares than spend CPU on these, you can turn this setting down here.

## Speedhacks

These are settings that can speed things up in games. The effect ranges from none to large, depending
on which game you're trying to play, and the hardware you're trying to play it on.

### Skip buffer effects

  The PSP can render to any location in its VRAM and use as either the scanout buffer (what you see on the screen) or textures. Many games use this to implement various special effects. We simulate this by representing each detected PSP framebuffer with a native framebuffer image.

Disabling it, and thus skipping rendering of everything that's not rendering directly to the backbuffer, is a speed hack, that may or may not speed up some games, and may cause severe graphical artifacts and/or screen flickering.

### Skip GPU Readbacks

Similarly to the lens flare problem described above, some games use the CPU to read color buffers. MotorStorm uses it for its brightness adaptation effect, for example. Sometimes games will still run fine or have only minor graphical distortions with these turned off, so we provide a Skip setting here to make the tradeoff. Some games may work by having readbacks copy to another texture instead of reading all the way back to CPU accessible RAM - for this, you can experiment with the "Copy to texture" setting, which is much faster, but doesn't work for MotorStorm's problem, for example.

### Disable culling

The PSP will cull triangles that are outside a 4096x4096 clipping box, and also triangles crossing the Z=1 plane if clipping is enabled. Some games rely on this, but there are a few games where we get this subtly wrong. It can be useful to experiment with turning this off if you see missing or flickering geometry.

This setting is removed in PPSSPP 2.0 (and current [development builds](/devbuilds)), as no games are known to need it anymore.

### Vertex Cache

As of 1.17, this setting no longer exists. Previously, we used hashing to try to avoid decoding the same vertex data over and over again. But I managed to optimize things enough that the benefit was very small or negative, and given the graphical glitches that this setting caused, I deleted it.

## Spline/Bezier curves quality

The PSP is capable of drawing curves using splines and bezier curves. This is not widely used but there are a few games out there that use it heavily, like Pursuit Force and Loco Roco.

This setting allows reducing the visual quality of these curves for higher performance.

This setting is removed in PPSSPP 2.0 (and current [development builds](/devbuilds)).

## Performance

### Render duplicate frames

Does what it says - if a game runs at 30hz, we'll still push 60 frames to the monitor. A little more "work" for your device, but can improve timing on some (ie. reduce microstutter)

### Buffer graphics commands

How much latency is allowed between the CPU and GPU. A smaller value means that they might not be able to work in parallel as much, and you might get worse performance, but better latency. This may help in music games, such as Project Diva or Patapon. For more detail, see [Recommended settings](/docs/settings/recommended).

### Hardware transform

Do not turn this setting off, unless you are doing it for debugging purposes. With this enabled, PPSSPP runs the vertex transform pipeline (lighting, transform etc) on the GPU. Turning it off is always slower.

From PPSSPP 2.0 (and current [development builds](/devbuilds)), this setting is in Developer Tools instead.

### Software skinning

Runs "skinning" on the CPU instead of the GPU, which does sound like it would be slower but it means that draw calls from the game can more easily be combined, which often improves things, especially on older devices. However, in some games, hardware (vertex shader) skinning can be faster on some devices so we keep the option around.

From PPSSPP 2.0 (and current [development builds](/devbuilds)), software skinning is always on, and the setting is gone.

### Geometry shader culling

The PSP has some rather different behavior than PC GPUs about at what depth and in which positions triangles get "culled" (removed) and clipped.

Modern PC GPUs lets us emulate these behaviors efficiently if they support clip and cull planes, but not all GPUs do. For those that don't, we have added this option to use "geometry shaders" to get the same behavior. Unfortunately these have some performance overhead, so we offer the option to turn them off - most games don't in fact need this, though some do - if weird geometry is obscuring the camera, you're going to want to enable this.

This option is not visible if the hardware has the sufficient clip and cull plane features.

This option is removed in PPSSPP 2.0 (and current [development builds](/devbuilds)).

### Lazy texture caching

PPSSPP needs to convert PSP-format textures to host GPU textures. To avoid doing this every frame, we cache them. This skips some checks that textures have changed before reusing textures from the cache. Enabling this setting may improve performance slightly, but may break some things like text rendering in certain games.

This setting is removed in PPSSPP 2.0 (and current [development builds](/devbuilds)).

## Texture Scaling

Texture scaling improves texture detail. However, it is an expensive process and can cause slowdown.

PSP games generally have quite low texture detail, as more isn’t needed due to the low resolution of
the PSP display, and the lack of RAM and VRAM available. The Texture Scaling feature uses an upscaling
filter to give the illusion of sharper texture detail. Doesn’t work great with all art styles but
some games are very much improved.

There is generally no point in going beyond 4x texture scaling unless you are running at very high
resolutions.

If you are using the Vulkan backend (or Metal, from PPSSPP 2.0 (and current [development builds](/devbuilds))), try the "GPU texture upscaler (fast)" option for some GPU upscaling method,
than run without the performance penalty.

Types of algorithms for the "CPU texture upscaler (slow)":

* xBRZ - a sharpening upscale algorithm. [See here for examples](https://docs.libretro.com/shader/xbrz/).
* Bicubic - a smooth look
* Hybrid - uses bicubic for smooth areas. Can greatly improve sky textures over plain xBRZ.
* Hybrid + Bicubic

## Texture Filtering

### Anisotropic Filtering

Improves sharpness of textures at shallow angles. See [Wikipedia](https://en.wikipedia.org/wiki/Anisotropic_filtering) for some example pictures. There are generally no drawbacks to using it - PPSSPP's performance is rarely bottlenecked by texture sampling.

### Texture Filtering

* Auto - follows what the game sets
* Nearest - pixellates textures like on the PS1
* Linear - force all textures to be filtered smoothly
* Auto Max Quality - Like auto, but will generate extra mipmaps where the game doesn't supply them. Can cause artifacts with things like fence textures, but will generally give you a smoother look in the distance in 3D games, especially combined with anisotropic filtering.

For most games, max anisotropic + auto max quality will give you the best results. For a few games like Pursuit Force, switch back to just Auto. This may be made automatic in the future.

### Smart 2D texture filtering

Many 2D games render graphics with linear filtering enabled, even when drawing 2D where each texel maps exactly to a pixel, which we call "pixel-mapped". In this case, the filtering mode doesn't matter, but it does start to matter when you scale up the rendering to higher resolution.

With this option enabled we try to detect this case and switch to "nearest" (pixellated) filtering, which looks better than linear filtering for a lot of 2D art. Some more information can be found [in this PR](https://github.com/hrydgard/ppsspp/pull/18646). The detection is not working in all games yet though.

## Hack settings

### Lower resolution for effects

Sometimes games will draw effects that are meant to blur the screen in various ways, such as light bloom effects. PSP games are all designed for 480x272 though, so when it does the blurring, it basically just resizes the things it wants to blur down by a certain %. Now, enter PPSSPP: let's say we renders at 4x or even 8x the original resolution. That means that the "blurred" version is actually still pretty sharp and detailed. So then the supposedly blurred image is applied to the screen and... it kinda looks like a strange outline, after image or ghosting.

Lower resolution for effects forces images other than the main render targets to render at low resolution just like on the real PSP, working around the problem pretty well.

The different levels just represents a series of checks we add to identify this situation, with varying confidence.

For more details, see [The Bloom Problem](/docs/troubleshooting/the-bloom-problem).

## 3D projection hacks

These change how the game projects its 3D world onto the screen. They are available from PPSSPP 2.0.1 (and current [development builds](/devbuilds)), on all rendering backends. 2D graphics like the HUD are usually left alone.

To compare with the game's original view, hold the PSP Screen button. Outside the VR build it has no default key, so map it in the control settings first.

### Field of view scale

Widens or narrows the 3D view, from 50% to 200% of the game's own field of view. A wider view can make games like Monster Hunter, or first person games, more comfortable to play on a big screen.

The game itself still decides what to draw, and skips whatever it thinks is off screen. So in a wider view, objects near the edges may pop in late, and parts of the scenery may be missing at the sides.

People used to get this effect by turning on the "VR camera" developer setting. That setting is gone, and in the VR build, the field of view setting has moved here too.

### Aspect ratio

Widens or narrows the 3D view horizontally only, as a multiple of the PSP's 480:272 shape. For a proper widescreen picture, set the aspect ratio in "Display layout & effects" to the same value, so the wider view gets stretched back to the right proportions instead of looking squeezed.

## Overlay Information

### Show FPS Counter

Shows FPS at the top right corner in-game.

### Show Speed / Show Battery %

Show the emulation speed, and on devices where it can be read, the battery level, in the same place.

### Debug overlay

Lets you choose one of a variety of overlays that shows various shows realtime information which can be useful for debugging games. It is primarily a developer option.
