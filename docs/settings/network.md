---
position: 4
---

# Networking / Multiplayer

## Quick start guide

To get started with multiplayer in PPSSPP: [Quick-start guide](/docs/multiplayer/quickstart).

Below is the detailed documentation for all the settings.

## Networking

### Enable networking/WLAN

This corresponds to the physical WLAN switch on the real PSP. Just turn it on if you want to try multiplayer. However, if you're only going to play single player, it's recommended to turn this off - a few games like Obscure will enable networking if this is on, which disables save states.

### Send Discord "Rich Presence" information

This setting is currently only available on desktop (Windows, Mac and Linux). It will send information to a Discord client running on the same computer, showing it as "currently playing" if you are currently sharing your status.

### Change MAC address

In newer builds, just "MAC address", with a Randomize button next to it.

You can change the MAC address of the emulated PSP here. However, it's not recommended to change it once you have set it - since some games will [lock savegames to the specific address](/docs/troubleshooting/my-saves-wont-load#is-the-save-data-device-locked), invalidating them if you change it!

### WLAN channel

This setting doesn't really do anything meaningful, considering removing it.

## Ad hoc multiplayer

### Change ad hoc server address

In newer builds, just "Ad hoc server address".

This lets you select what server to use. See the [Ad hoc server list](/docs/multiplayer/adhoc-servers).

### Try to use server-provided packet relay

Relay mode is the new way of playing ad hoc which is very easy to set up. See [How to play](/docs/multiplayer/how-to-play) for more information.

### Change nickname

In newer builds, just "Nickname".

Lets you set the Nickname setting of the emulated PSP. This is what shows up as your username when playing in ad hoc mode.

### Enable built-in ad hoc server

This is used for local play on LAN or Wi-Fi. See [How to play](/docs/multiplayer/how-to-play) for more information.

### Connect to adhoc server using UDP (ENet) instead of TCP

From PPSSPP 1.21 (and current [development builds](/devbuilds)). Try switching between TCP and UDP if you suffer frequent ad hoc server disconnects. Some network environments favor TCP and some UDP.

### Reliable datagram packet delivery on packet relay in UDP mode

From PPSSPP 1.21 (and current [development builds](/devbuilds)). Only used in UDP mode. When disabled, packet loss on datagram ad hoc sockets will be exposed to the game's netcode. Keep this enabled if you don't know what that means.

## Infrastructure

This is the setup to use when playing on infrastructure revival servers.

### Username

This is your player name when playing on infrastructure servers.

Try to make it as unique as possible, as there's no global registry of these and no registration mechanism.

### Autoconfigure

See [infrastructure servers](/docs/multiplayer/infrastructure-servers) for more information.

## UPnP (port forwarding)

This is used when playing ad hoc in the old [P2P (non-relay) mode](/docs/multiplayer/quickstart#ad-hoc-in-p2p-mode-and-other-setups).

## Chat / Quick chat

Configure multiplayer chat here. From PPSSPP 1.21 (and current [development builds](/devbuilds)), chat messages can also show timestamps.

## Miscellaneous

### Port offset

Leave at 10000. Both PPSSPP and aemu (software for modified PSPs) use a port offset of 10000 by default. If you want to try to connect to an unmodified PSP, this should be set to 0, but otherwise the default is best.

If you want to try connecting to a real PSP, use 0 here. Otherwise, unless you have a very specific an unusual use case, always leave this at the default of 10000. Players who want to play together need to have the same port offset for connections to succeed. See [Port offsets](/docs/multiplayer/how-to-play#port-offsets) for why it exists.

### Allow speed control while connected

This lets you use fast-forward while connected. This frequencly leads to desyncs and disconnections so it's not recommended for use. There are a few games that are resilient to this though, like Phantasy Star Online.