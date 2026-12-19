---
position: 2
---

# Ad hoc multiplayer

## What is it?

Ad hoc, in [PSP parlance](https://manuals.playstation.net/document/en/psp/current/settings/adhoc.html), refers to local Wi-Fi networks created by PSP systems, for local multiplayer in the room.

Nowadays, this isn't used much in the original sense, but in PPSSPP, we can redirect this type of multiplayer over the internet, providing online multiplayer functionality for games that don't support (or don't have revived servers for) [infrastructure mode](/docs/multiplayer/infrastructure-servers).

There are some issues with this though, as you will see when you read the guide, but in many games it can be made to work reasonably well.

For how it works under the hood, see the [ad hoc networking](/docs/development/adhoc/overview) developer
documentation.

## How to play - quickstart!

See the [Multiplayer quickstart](/docs/multiplayer/quickstart) page for instructions!

## Server list

See [Ad hoc servers](/docs/multiplayer/adhoc-servers). The [server status page](https://report.ppsspp.org/adhoc) shows which ones are up and how many players they have.

## Server-provided packet relay

This is a new feature in PPSSPP 1.20, implemented by Kethen in [#21116].

It uses the `aemu_postoffice` [protocol](https://github.com/Kethen/aemu_postoffice/blob/main/design.md) to route packets in a more reliable way than the usual direct connections. A server implementation can be found [here](https://github.com/Kethen/aemu_postoffice/releases), see [Setting up relay servers](/docs/multiplayer/setting-up-relay-servers).

### Users currently have access to reliable ad hoc in P2P mode

For those who have no issue using P2P mode with their current friend group, either with working opened internet ports, or using virtual LAN networks like Hamachi or Netmaker, this update is somewhat irrelevant to them, since they have things working just fine on P2P already.

Going for a relay server on the internet might even cause extra latency and timing issues that was not experienced before, since all communication go through the server first, especially when they are physically far away from the server, but are close to each other.

### Users struggling to get ad hoc working

Quite a number of users complain about not being able to setup port forwarding on their network, due to ISP router issues and restrictions, carrier grade NAT, user unfriendly router configuration UI, mobile internet, other people not wanting to setup virtual LAN with them etc.

For those users, it makes it much more simple to get started. With stable connection to the relay server, one can expect latency forgiving titles to just work, like the monster hunter series, ridge racer series, call of duty road to victory, maybe a bit of GTA as well. It also provides a much more simple way to cross-play with PSP/PSVitas, since relay server support is also available on those, one does not need to setup port forwarding/virtual LAN for consoles with this configuration.

Since the relay server code is also available to everyone, one with access to working port forwarding and the know-how can also setup their own relay for their friends to keep latency low. Those who are joining will only be required to enable relay mode, and change the ip address to the server, instead of going through setting up port forwarding / virtual LAN.

## Port offsets

This should almost always be set to `10000` nowadays.

The issue is that some games use network ports that are not allowed for general use on general Linux systems (like Android), where ports `1-1024` are considered *privileged*.

To get around this, PPSSPP supports adding an [offset](/docs/settings/network#port-offset) to all network port numbers. Note, this of course means that for two players to be able to play each other, they must all agree on and use the same port offset.
