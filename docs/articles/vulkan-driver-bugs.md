# Graphics Driver Bugs

A few years ago, I meant to start a website that documented Vulkan driver bugs. Never got around to it, but I did some writing for it, which I've collected here. It has since grown an OpenGL ES section too.

I've updated it slightly but there's more to be done.

## Introduction

Vulkan is the present and future of graphics, at least on some platforms. But closing in on seven years old at time of writing, it also has a past - early drivers for a new API often have crippling bugs, and Vulkan is no exception. Worse, drivers for mobile devices often stick around a long time in consumer devices due to the lack of updates on Android. This page is an incomplete attempt to collect information about driver bugs and performance advice for the whole ecosystem of Vulkan-enabled devices.

In the spirit of Vulkan, this site is meant to receive contributions from the community. If you have a bug that is not listed on this site,
feel free to open a pull request against this website [here](https://github.com/hrydgard/ppsspp-site/).

## Vulkan bugs

### Fragment discard broken when stencil test on, depth off

If you draw using a fragment shader that conditionally does a discard; operation, while having a pipeline bound that sets `pDepthStencilState->depthTestEnabled` to `false` and `stencilTestEnabled` to `true`, the discard operation will be ignored when the rasterizer writes to the stencil buffer on Adreno 500, a very common GPU in modern Android phones, and also multiple ARM Mali GPUs (though the condition is a bit more complex there).

This has caused multiple issues in PPSSPP:

[Graphic regression on Legend of Heroes III - Song of the ocean](https://github.com/hrydgard/ppsspp/issues/11535)

And many more, will collect the links at some point.

[Adreno forums report](https://developer.qualcomm.com/forum/qdn-forums/software/adreno-gpu-sdk/66526)

Reproduces in the GPU driver test screen of PPSSPP, on a multitude of older devices.

#### Workaround

Also enable depth test/write - or do the following:

```glsl
layout (depth_unchanged) out float gl_FragDepth;
...
gl_FragDepth = gl_FragCoord.z
```

Note that on all affected models of both Adreno and Mali, the above fixes the problem entirely, without
even having to enable depth on the pipeline state (!). Pretty remarkable coincidence.

None, unless you can get away with also writing depth.

Checking for affected hardware and/or drivers on Adreno:

```cpp
if (deviceProps.deviceID >= 0x05000000 && deviceProps.deviceID < 0x06000000) {
    if (deviceProps.driverVersion < 0x80180000) {
        // Affected by bug
    }
}
```

Checking for affected hardware and/or drivers on ARM Mali:

```cpp
int majorVersion = VK_API_VERSION_MAJOR(deviceProps.driverVersion);
if (majorVersion < 40) {
    // Affected by bug
}
```

#### Status

Fixed in the latest Adreno drivers since some time, supposedly fixed by Mali (but not yet confirmed).

#### Lost device when writing to gl_FragDepth with depth test set to NEVER

The workaround for the above bug eventually led to this one - UFC 2010 does the stencil+discard thing, with depth test set to NEVER.

### Color mask not applied

The color mask controls which channels of a color attachment are written. It's possible to write to only the depth buffer while still having both a color buffer and a depth buffer bound by setting the color mask to 0. Unfortunately, on older Adreno drivers, this does not produce the expected results.

It's unclear what exactly happens but it's clear that it doesn't work properly. See PPSSPP issue [#10421](https://github.com/hrydgard/ppsspp/issues/10421).

What looks like the same bug also hits draws that do write color: see [the next section](#unblended-draws-turn-blocks-black-where-they-fail-the-depth-test).

#### Workaround

Simply enable alpha blending if you haven't already, and set `srcColorBlendFactor` to `VK_BLEND_FACTOR_ZERO` and `dstColorBlendFactor` to `VK_BLEND_FACTOR_ONE` (and the same for alpha if desired) in `pColorBlendState->pAttachments[i]`.

#### Affected hardware

* Adreno 5xx generation, all drivers. No fix.
* Adreno 6xx with drivers before 512.490 (0x801EA000).

#### Checking for affected hardware and/or drivers

```cpp
if (deviceProps.driverVersion < 0x801EA000 || deviceProps.deviceID < 0x06000000) {
    // Affected by bug
}
```

### Unblended draws turn blocks black where they fail the depth test

If a draw with blending off comes after draws with blending on in the same render pass, whole blocks of pixels where it
fails the depth test can turn black. They should keep the color they had. The depth buffer is still right afterwards,
only the color is wrong.

This happens with a normal color write mask, but the affected drivers are the same as for the color mask bug above, and
so is the cure, so it's probably the same bug. A guess at the cause: since the draw is opaque, the GPU doesn't bother
to fetch the old color of a block, and then writes the block back even if every pixel in it failed the depth test.
That doesn't explain why there has to be a blended draw first, though.

Seen in PPSSPP in M.A.C.H. Modified Air Combat Heroes, which got black squares on the water. It draws the water with
blending, and then mirrored road signs below the surface, without blending, that the water should hide.

#### Workaround

Once something has been drawn with blending in the render pass, enable blending for the unblended draws too, with
factors that change nothing: `VK_BLEND_FACTOR_ONE` for the source and `VK_BLEND_FACTOR_ZERO` for the destination.

#### Affected hardware

* Adreno 506, Vulkan 1.0.20 (Redmi Note 4). In the scene we tested, only at one of the resolutions.
* Adreno 630, driver 512.415 (Pocophone F1), at every resolution.

Not affected: Adreno 615 with driver 512.490 (Pixel 3a), and Adreno 840. So the check for the color mask bug above
works for this too.

### Dual-source blending broken

Dual source blending modes are not working on some drivers that claim to expose the feature.

Dual source blending is an optional feature that represents a path for fragment shaders to output an additinal color, which can then be used in the blend equation through VK_BLEND_FACTOR_SRC1_COLOR and its cousins. SRC1 signifies that it's the second color output, there's similarly ALPHA1 and their inverses. This is useful for, among other things, implementing ClearType-style font rendering where you need separate alpha values for each color component, or simulating strange blender behaviour in ideo game console emulators (Dolphin and PPSSPP both use dual source blending for this purpose).

#### Workaround

Simply avoid dual source blending through multipass tricks. You likely have a fallback path anyway, especially if you support mobile hardware.

#### Affected hardware

AMD: all drivers with deviceProps.driverVersion <= 0x00407000.
Intel: Old drivers, fix version unknown.

### Different behavior in vertex shader triangle culling on Mali

There's a pretty common (but unofficial), technique to cull triangles already in the vertex shader, by setting the w coordinate of
one of the output vertices to NaN. This works on all PC GPUs and most mobile GPUs that are not ancient. This turned out to be very useful when implementing a behavior of the PSP where triangles that have a point sticking out of a certain coordinate rectangle simply get dropped.

Setting just the w coordinate to NaN on all other modern GPUs confuses the rasterizer enough to drop the triangle, but on Mali chips, you have to set all four coordinates (xyzw) to NaN to avoid getting garbage triangles everywhere on the screen.

### Inverse depth in viewport not functioning correctly

If you set .minDepth to a larger value than .maxDepth when creating a VkViewport, depth is crushed to one of the values, or otherwise corrupted, resulting in bad or no rendering.

Expected result would be that values are simply inverted in a consistent way such that things will work the same if you just substitute VK_COMPARE_GREATER for VK_COMPARE_LESS in your VkPipeline depth config, and swap minDepth and maxDepth.

#### Affected hardware

* ARM Mali before R12
* AMD Radeon before some time in 2017.
* NVIDIA before 387.92 ( dolphin-emu/dolphin#6067 )

#### Current status

Fixed on all drivers.

### Primitive Restart broken for 16-bit indices

Repro
Draw using primitive restart with 16-bit indices and a vertexOffset that's non-zero.

Similar issue happens if you use indirect indexed draws (which might need vertex offset).

Workaround
Use vertexOffset = 0 and bind your vertex buffers at the appropriate offset.

Affected GPUS:
ARM Mali before R22 (Midgard) and R10 (Bifrost)
Current status
Fixed.

### `VK_REMAINING_*` enums broken

#### Description

Older Mali drivers do not handle these enums correctly in barriers.

`VK_REMAINING_ARRAY_LAYERS` and `VK_REMAINING_MIP_LEVELS` are both affected.

Example:

`image_memory_barrier.subresourceRange.levelCount = VK_REMAINING_MIP_LEVELS;`

#### Workaround

Simply specify the actual number of mip levels.

#### Source

[Report thread on ARM forums (requires login)](https://community.arm.com/support-forums/f/graphics-gaming-and-vr-forum/9344/vulkan-driver-issues---workaround-collection-thread/33606)

#### Current status

Fixed.

### Clear-only renderpass causes rendering artifacts

erpasses that are empty apart from the initial `CLEAR` operation cause corrupt rendering on certain Mali drivers.

That is, if you just do `vkCmdBeginRenderPass` and immediately afterwards `vkCmdEndRenderPass`, with a render pass where the attachment description has `loadOp=VK_ATTACHMENT_LOAD_OP_CLEAR`, things can break. Usually you get black blocky artefacts.

Additionally, similar things can happen if you mix `LOAD_OP_CLEAR` with `LOAD_OP_LOAD` in depth/stencil on Mali - use the same value for both depth and stencil channels.

#### Workaround

Combine your clearing renderpass with your rendering (as you should have been doing anyway),

Alternatively, use `VK_IMAGE_LAYOUT_GENERAL` on your framebuffers for a fix and slight performance penalty (prevents the driver hardware optimization that the bug breaks).

#### Source

[Report thread on ARM forums (requires login)](https://community.arm.com/support-forums/f/graphics-gaming-and-vr-forum/9344/vulkan-driver-issues---workaround-collection-thread/33606)

#### Affected drivers

Empty renderpasses: R14 (Bifrost) and R26 (Midgard). Notable devices: Galaxy S8/S8+.

Mixed LOAD/CLEAR: Unknown fix version.

#### Current status

Fixed.

### Passing samplers as parameters to functions doesn't work.

Passing samplers as parameters to functions doesn't work, and `textureQueryLod()` crashes the driver.

#### Workaround

Sampler: Avoid these constructs, or use SPIRV-Opt to inline all functions before calling `vkCreateShaderModule`.

`textureQueryLod()`: Don't use, or blacklist driver.

#### Affected GPUS:

ARM Mali and including R12 (Midgard) and R10 (Bifrost)

#### Current status

Fixed.

### Swapchain broken if width not divisible by 32

This is a bug only affecting older PowerVR Android drivers, which I'm really curious on how it got through
any kind of testing. If the width of the swapchain is not divisible by 32, the display output will be heavily corrupted.

#### Workaround

Force swapchain width to be divisible by 32 (!)

```cpp
swapChainExtent.width &= ~31;
```

This has some unfortunate consequences, like the scissor rectangle and viewport being off by a few pixels, leading to minor UI bugs. Better than crashing though!

### Rendering does not clip to viewport

Rendered geometry is not clipped properly to the current viewport.

Curiously, this is actually desired behavior when emulating the PSP, as its viewport also does not clip.

Affects Mali Midgard devices only, before driver version 15.

#### Workaround

Clip your scissor rectangle to the viewport rectangle.
This applies both for dynamic state and preset scissor/viewport rectangles.

```cpp
int majorVersion = VK_API_VERSION_MAJOR(deviceProps.driverVersion);
if (majorVersion < 15) {
    // Affected by bug
}
```

### EQUAL depth test fails on blended draws

A common technique redraws geometry that's already in the depth buffer with `VK_COMPARE_OP_EQUAL`, depth writes off, to
add lighting or other effects onto exactly the visible surfaces. On PowerVR, when such a draw also blends with the
destination (additive `ONE`/`ONE`, or `VK_BLEND_OP_SUBTRACT`), most of its fragments fail the depth test, even though
the vertex shader produces the same depth as the draw that wrote it. With blending off, or with a blend that doesn't
read the destination (`ONE`/`ZERO`), the same draws pass. Depth writes, the stencil test and the color write mask make
no difference, and neither do snapping the vertex positions or quantizing the fragment depth.

`VK_COMPARE_OP_GREATER_OR_EQUAL` passes the same fragments, so the depth values really are equal; with
`VK_COMPARE_OP_LESS_OR_EQUAL` they fail like EQUAL, as if the tested depth came out a hair higher than the stored one
(about a hundredth to a twentieth of 1/65536 of the depth range).

Seen in PPSSPP in the flashlight lighting of Silent Hill: Origins and Silent Hill: Shattered Memories, which redraw the
scene with EQUAL and blend the light on (adding) and shadows off (subtracting).

It isn't limited to the blended draws, either: in a pass that mixes blended and unblended EQUAL redraws, switching
only the blended ones to `GREATER_OR_EQUAL` (or only some of them) fixed part of the image at best. The behavior
seems to depend on the other draws in the tile.

#### Workaround

Test every EQUAL draw with `GREATER_OR_EQUAL`, and do the other half of the test in the fragment shader: copy the
depth buffer (`vkCmdCopyImage`, which is exact), bind the copy as a texture, and discard fragments that are more
than a small tolerance in front of the depth it holds. Draws that test EQUAL don't change the depth (or write the
same values), so one copy can serve a whole run of them.

`GREATER_OR_EQUAL` alone, optionally with the redrawn geometry's Z raised a little, fixes redraws of identical
geometry, but also lets through EQUAL-tested geometry that is in front of the stored depth, which a real EQUAL
test rejects.

#### Affected hardware

PowerVR Rogue GE8320, Vulkan 1.1.131 (driver build 1.13@5776728, Android 11, Redmi 9A). OpenGL ES on the same device
is not affected.

### Stencil-only clear after a draw faults the GPU

Inside a render pass, a draw that only writes color, followed by `vkCmdClearAttachments` with only
`VK_IMAGE_ASPECT_STENCIL_BIT`, makes the kernel driver reject the command buffer. Nothing comes back through Vulkan:
`vkQueueSubmit` succeeds and fences signal, but the rest of the submission never runs, so everything drawn after that
point in the frame is missing. The only sign is in logcat:

```
W Adreno-GSL: <gsl_ldd_control:467>: ioctl fd 4 code 0xc040094a (IOCTL_KGSL_GPU_COMMAND) failed: errno 71 Protocol error
```

Removing either the draw or the clear avoids the fault. Making the clear smaller, or clearing depth along with
stencil, doesn't. It doesn't happen every time, either: the same sequence (the same draw, then a stencil clear of the
whole framebuffer) on a 480x272 framebuffer earlier in the same frame ran fine, while on a newly created 256x272 one
it faulted. The validation layers, synchronization validation included, report nothing.

Seen in PPSSPP in Ridge Racer 2 (UCES00422), which lost its speedometer, the pause menu and its darkening overlay.
The draw uploads the game's pixels into a framebuffer that a palette is then read from. The workaround below also
fixed rendering of Brave Story: New Traveler, Hexyz Force and the first Ridge Racer's speedometer on the same phone.

#### Workaround

Clear in the render pass's load op instead (`loadOp = VK_ATTACHMENT_LOAD_OP_CLEAR` for depth and stencil). That's
equivalent as long as nothing earlier in the pass has used depth or stencil, which is the case here, since the draw
before the clear only writes color. It's also faster on tilers. PPSSPP now always merges such clears into the load op.

#### Affected hardware

Qualcomm Adreno 506, Vulkan 1.0.20 (driver build from December 2016, Android 7, Redmi Note 4). Unknown whether later
drivers or other Adreno 5xx are affected.

### Broken pipelines when creating them on several threads

Vulkan allows creating shader modules and pipelines on several threads at once, but we've found two drivers where
that goes wrong:

* **PowerVR Rogue:** Crashes in the driver's shader compiler (`BILParseStream` in `libufwriter.so`), or gives garbage
  colors. The compiler hands out its internal IDs from a global counter that isn't locked, so two threads can get the
  same ones, which probably explains it.
* **Adreno 615, driver 512.490:** Now and then some pipelines come out broken, though `vkCreateGraphicsPipelines`
  returns `VK_SUCCESS`. Draws go missing, or lose their blending or textures, and different ones each time. After
  compiling the shaders, the driver collects the pipeline's register values (blending, color outputs, shader inputs)
  in a static array, without a lock, and then copies them to the pipeline. Two threads doing that at once can get each
  other's values.

On the Adreno, 23 of 420 cold starts that created 35 pipelines on 8 threads gave a wrong image. To check the cause, we
patched the driver in memory to put a lock around only the function with the static array: no failures in 172 runs,
against 10 in 172 with the same patch and no lock. Not passing a `VkPipelineCache` made it much rarer (1 of 220), but
probably only because it changes the timing. Giving each thread its own cache didn't help.
We've only seen it in automated tests that start from nothing over and over, and have no reports from players that
sound like it.

#### Workaround

Hold a lock around both `vkCreateShaderModule` and `vkCreateGraphicsPipelines`. On PowerVR, a lock around only the
pipelines isn't enough. The price is that pipelines take longer to be ready: on the Adreno, 35 of them took about
760 ms instead of 150.

#### Affected hardware

* PowerVR GE8320 (driver 1.13) and BXM-8-256 (driver 1.15). Crash reports come from several other Rogue GPUs as well.
* Adreno 615, driver 512.490 (Pixel 3a). Other 6xx drivers from around then may have it too, we haven't checked them.

Not affected: Adreno 630 with the older driver 512.415, and Adreno 840 with the much newer 512.842. Those drivers keep
the values on the stack. 512.415 has a different problem with several threads, though, see the next section.

### Crash when several threads share a pipeline cache

Several threads are allowed to pass the same `VkPipelineCache` to `vkCreateGraphicsPipelines` at once. The driver is
supposed to do the locking (unless the cache was created with
`VK_PIPELINE_CACHE_CREATE_EXTERNALLY_SYNCHRONIZED_BIT`), but some old Adreno drivers don't, and now and then
`vkCreateGraphicsPipelines` crashes on a null pointer.

The cache has an entry for each shader (looked up by a checksum of its SPIR-V) and one for each linked pair of shaders.
To add an entry, driver 512.415 first marks a slot as used, and then fills in the pointer to the data. A thread that
looks for the same shader in between finds the entry, and reads through a pointer that isn't there yet. So it takes two
pipelines that share a shader, compiled at the same time, which is common when a game starts.

It's rare: we saw it a handful of times in several hundred cold starts. To check the cause, we patched the driver in
memory to wait 2 ms between the two steps. Then 10 of 20 cold starts crashed, all at the same instruction. With the
wait before the first step instead, or without a cache, or with a lock around the pipeline creation, none of 20 did.

#### Workaround

Don't let two threads use the same `VkPipelineCache` at the same time. PPSSPP keeps a few caches, and each compile takes
one that's free, preferably one that already has its shaders. With the 2 ms wait in the driver, none of 15 cold
starts crashed that way, and 4 of 15 did with a shared cache.

This costs very little, about 3% more compile time in total on the Adreno 630, and the pipelines are ready just as soon.
Creating the pipelines without a cache also avoids the crash, but took about 50% more compile time.

#### Affected hardware

Adreno 630, driver 512.415 (Pocophone F1).

Adreno 506 with the driver from December 2016 (Redmi Note 4) is missing the same lock, but didn't crash, even with the
wait added.

Not affected: Adreno 615, driver 512.490 (Pixel 3a), which locks the cache. PPSSPP uses the workaround on all of
Qualcomm's drivers before 512.490, since we don't know which other versions have the bug.

## OpenGL ES bugs

### Depth copied by drawing it isn't exact

A common way to copy depth from one framebuffer to another is to bind the source depth buffer as a texture and draw a
quad that writes what it samples to `gl_FragDepth`. On some GPUs the copy comes out slightly off from the original,
even with `highp` everywhere. That's invisible until something tests depth with `GL_EQUAL` against the copy, for
example a lighting pass that redraws the scene's geometry: then most fragments fail. Testing the same pass with
`GL_LEQUAL` and `GL_GEQUAL` gives exactly complementary stripes along the depth contours, so the copy is rounded by
part of a step, up in some places and down in others.

Seen in PPSSPP in Colin McRae Rally (the shading it multiplies onto its ground went missing) and in Silent Hill:
Origins (the flashlight lost its shadows, after the depth was carried over into a wider buffer).

Strictly speaking the spec may not promise that a 24-bit depth value survives the trip through a float sample and back,
but other GPUs, and Vulkan on the same Mali, copy it exactly.

#### Workaround

Copy depth with `glBlitFramebuffer(..., GL_DEPTH_BUFFER_BIT, GL_NEAREST)`, which is exact.

#### Affected hardware

* Qualcomm Adreno 630 and 506
* ARM Mali-G57, OpenGL ES 3.2 v1.r54p1 (Android 16)
