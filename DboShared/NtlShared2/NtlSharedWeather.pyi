# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlSharedWeather.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlSharedWeather.h` (242 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import stdint  # surely this is on PyPI
import map  # surely this is on PyPI
import set  # surely this is on PyPI
import string  # surely this is on PyPI

# Server-driven weather shared by every player of a world, on every channel.
# Visual only: no combat, drop, table or character state depends on it.
#
# The server picks the weather of each world zone from the UTC time, so all
# channels and late joiners agree without any synchronization. Clients that
# announce the capability on UG_GAME_ENTER_REQ receive GU_SHARED_WEATHER_NFY;
# other clients keep the weather of the map's field properties.
class NtlSharedWeather:  # namespace (namespaces are just classes if you squint)
    CapabilityMagic = 0x31544857  # "WHT1", little endian
    Version = 1
    InvalidId = 0xffffffff
    MaxFadeMs = 60000

    # Values are the emitter ids of the client's native weather property.
    class Weather(IntEnum):
        Clear = 0
        Rain = 1
        HeavyRain = 2
        Snow = 3
        HeavySnow = 4
        WindSnow = 8
        HeavySand = 9
        Sand = 10
        WindRain = 11
        LightWindSnow = 16
        Fog = 17
        Dust = 18
        Native = 255  # no override: the map's own weather

    def ValidWeather(weather) -> "bool":
        match weather:
            case Clear:
                case Rain: case HeavyRain: case Snow: case HeavySnow:
                    pass  # TODO(snake): port the rest of this
            case WindSnow:
                case HeavySand: case Sand: case WindRain:
                    pass  # TODO(snake): port the rest of this
            case LightWindSnow:
                case Fog: case Dust: case Native:
                    pass  # TODO(snake): port the rest of this
            return True
            case _:
                return False

    def Trim(value) -> "str":
        first = value.find_first_not_of(" \t")
        if first == str.npos:
            return str()
        return value.substr(first, value.find_last_not_of(" \t") - first + 1)

    def ParseUnsigned(value, minimum, maximum, result) -> "bool":
        if value.empty() or value.size() > 10:
            return False
        number = 0
        for i in range(0, value.size()):
            if value[i] < '0' or value[i] > '9':
                return False
            number = number * 10 + (value[i] - '0')
            if number > maximum:
                return False
        if number < minimum:
            return False
        result = uint32_t(number)
        return True

    # Splits "a, b, c" into trimmed tokens. Fails on an empty token.
    # template <typename Fn>  (duck typing has entered the chat)
    def ForEachToken(list, fn) -> "bool":
        begin = 0
        while True:
            end = list.find(',', begin)
            token = Trim(list.substr(begin, end == str.npos ? end : end - begin))
            if token.empty() or not fn(token):
                return False
            if end == str.npos:
                return True
            begin = end + 1

    class Biome(IntEnum):
        Temperate = auto()
        SnowBiome = auto()
        DesertBiome = auto()
        NativeBiome = auto()

    class Policy:
        # public:  (we are all consenting adults here)
        class Mode(IntEnum):
            Rotation = auto()
            Variety = auto()

        def __init__(self, fadeMs):
            pass

        # flag: "0" or "1". worlds: "*" or a list of WorldTable indices.
        # mode: "rotation" (clear, rain, heavy rain; snow and sand in bound biomes)
        #       or "variety" (every native weather effect).
        # biomes: "world:zone:biome, ..." with biome = temperate, snow, desert or native.
        def Configure(self, flag, worlds, interval, fade, modeName, biomeList) -> "bool":
            enabled = False
            allWorlds = False
            worldIndices.clear()
            biomes.clear()
            if flag == "0":
                return True
            if flag != "1":
                return False
            if not ParseUnsigned(interval, 60, 86400, intervalSeconds) or not ParseUnsigned(fade, 0, MaxFadeMs, fadeMs):
                return False
            if modeName == "rotation":
                mode = Rotation
            elif modeName == "variety":
                mode = Variety
            else:
                return False

            if Trim(worlds).empty() or Trim(worlds) == "*":
                allWorlds = True
            else if (not ForEachToken(worlds, [self](const str& token)
            return False

            if (not Trim(biomeList).empty() and not ForEachToken(biomeList, [self](const str& token)
            return False

            enabled = True
            return True

        def Eligible(self, worldIndex, dynamicWorld, normalRule) -> "bool":
            return enabled and not dynamicWorld and normalRule and (allWorlds or worldIndices.count(worldIndex) != 0)

        # Changes once per interval; never 0.
        def Cycle(self, utcSeconds) -> "uint64_t":
            return utcSeconds / intervalSeconds + 1

        def Resolve(self, cycle, worldIndex, zone) -> "uint8_t":
            if not enabled or cycle == 0:
                return uint8_t(Native)
            dict.const_iterator it = biomes.find(Key(worldIndex, zone))
            biome = it == biomes.end() ? Temperate : it.second
            if biome == NativeBiome:
                return uint8_t(Native)

            seed = Mix(cycle, worldIndex, zone)
            if mode == Variety:
                # 25% clear; otherwise one of the eleven native effects.
                pool = [ Rain, HeavyRain, Snow, HeavySnow, WindSnow, HeavySand,
                Sand, WindRain, LightWindSnow, Fog, Dust }
                return seed % 100 < 25 ? uint8_t(Clear) : pool[(seed / 100) % 11]

            # 45% clear, 35% light, 20% heavy.
            roll = unsigned(seed % 100)
            strength = roll < 45 ? 0 : roll < 80 ? 1 : 2
            weather = Clear
            if strength != 0 and biome == SnowBiome:
                weather = strength == 1 ? Snow : HeavySnow
            elif strength != 0 and biome == DesertBiome:
                weather = strength == 1 ? Sand : HeavySand
            elif strength != 0:
                weather = strength == 1 ? Rain : HeavyRain
            return uint8_t(weather)

        self.enabled: "bool" = None
        self.allWorlds: "bool" = None
        self.mode: "Mode" = None
        self.intervalSeconds: "uint32_t" = None
        self.fadeMs: "uint32_t" = None
        self.worldIndices: "set" = None
        dict biomes

        # private:  (we are all consenting adults here)
        def Key(self, world, zone) -> "uint64_t":
            return (uint64_t(world) << 32) | zone

        # splitmix64 over (cycle, world, zone): deterministic on every channel.
        def Mix(self, cycle, world, zone) -> "uint64_t":
            seed = cycle ^ Key(world, zone)
            seed += UINT64_C(0x9e3779b97f4a7c15)
            seed = (seed ^ (seed >> 30)) * UINT64_C(0xbf58476d1ce4e5b9)
            seed = (seed ^ (seed >> 27)) * UINT64_C(0x94d049bb133111eb)
            return seed ^ (seed >> 31)

    # Server side, one per connection: sends only when something changed.
    class Delivery:
        # public:  (we are all consenting adults here)
        def __init__(self):
            Reset()
        def Reset(self) -> None:
            sequence = 0
            world = zone = InvalidId
            weather = Native
        # Returns false when the client already shows this state.
        def Prepare(self, nextWorld, nextZone, nextWeather, force) -> "bool":
            if not force and sequence != 0 and world == nextWorld and zone == nextZone and weather == nextWeather:
                return False
            sequence += 1
            world = nextWorld
            zone = nextZone
            weather = nextWeather
            return True
        self.sequence: "uint64_t" = None
        uint32_t world, zone
        self.weather: "uint8_t" = None

    # Client side: last accepted state for the current world instance.
    class Inbox:
        # public:  (we are all consenting adults here)
        def __init__(self, revision):
            Reset()
        # revision keeps counting across resets, so a renderer never mistakes a new state for one it saw.
        def Reset(self) -> None:
            world = zone = InvalidId
            sequence = 0
            weather = Native
            fadeMs = 0
            revision += 1
        # A packet for another world instance is never applied.
        def SetWorld(self, next) -> None:
            if (world != next) { Reset()
            world = next
            }
        def Receive(self, version, packetWorld, packetZone, nextSequence, nextWeather, nextFade) -> "bool":
            if version != Version or world == InvalidId or packetWorld != world or nextSequence == 0 or nextSequence <= sequence or not ValidWeather(nextWeather) or nextFade > MaxFadeMs:
                return False
            sequence = nextSequence
            zone = packetZone
            weather = nextWeather
            fadeMs = nextFade
            revision += 1
            return True
        def HasOverride(self) -> "bool":
            return sequence != 0 and weather != Native

        uint32_t world, zone
        self.sequence: "uint64_t" = None
        self.revision: "uint32_t" = None  # bumps on every reset and accepted packet; the renderer polls it
        self.weather: "uint8_t" = None
        self.fadeMs: "uint16_t" = None

    # One instance shared by the client and its statically linked libraries.
    def ClientInbox() -> "Inbox":
        inbox: "Inbox" = None
        return inbox
