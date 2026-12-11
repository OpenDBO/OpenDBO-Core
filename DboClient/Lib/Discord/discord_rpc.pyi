# -*- coding: utf-8 -*-
"""
DboClient/Lib/Discord/discord_rpc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Discord/discord_rpc.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# clang-format off

# #if defined(DISCORD_DYNAMIC_LIB)  (preprocessor? i barely know her)
# #if defined(_WIN32)
# #if defined(DISCORD_BUILDING_SDK)
DISCORD_EXPORT = __declspec(dllexport)
# #else
DISCORD_EXPORT = __declspec(dllimport)
# #endif
# #else
DISCORD_EXPORT = __attribute__((visibility("default")))
# #endif
# #else
DISCORD_EXPORT = True
# #endif

# clang-format on

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    @dataclass  # was a struct
    class DiscordRichPresence:
        self.state: "char" = None
        /* max 128 bytes */
        self.details: "char" = None
        /* max 128 bytes */
        long long startTimestamp
        long long endTimestamp
        self.largeImageKey: "char" = None
        /* max 32 bytes */
        self.largeImageText: "char" = None
        /* max 128 bytes */
        self.smallImageKey: "char" = None
        /* max 32 bytes */
        self.smallImageText: "char" = None
        /* max 128 bytes */
        self.partyId: "char" = None
        /* max 128 bytes */
        self.partySize: "int" = None
        self.partyMax: "int" = None
        self.matchSecret: "char" = None
        /* max 128 bytes */
        self.joinSecret: "char" = None
        /* max 128 bytes */
        self.spectateSecret: "char" = None
        /* max 128 bytes */
        self.instance: "char" = None

    @dataclass  # was a struct
    class DiscordUser:
        self.userId: "char" = None
        self.username: "char" = None
        self.discriminator: "char" = None
        self.avatar: "char" = None

    @dataclass  # was a struct
    class DiscordEventHandlers:
        void (*ready)(const DiscordUser* request)
        void (*disconnected)(int errorCode, const char* message)
        void (*errored)(int errorCode, const char* message)
        void (*joinGame)(const char* joinSecret)
        void (*spectateGame)(const char* spectateSecret)
        void (*joinRequest)(const DiscordUser* request)

    DISCORD_REPLY_NO = 0
    DISCORD_REPLY_YES = 1
    DISCORD_REPLY_IGNORE = 2

    DISCORD_EXPORT void Discord_Initialize(const char* applicationId, DiscordEventHandlers* handlers, int autoRegister, const char* optionalSteamId)
    DISCORD_EXPORT void Discord_Shutdown(void)

    # checks for incoming messages, dispatches callbacks
    DISCORD_EXPORT void Discord_RunCallbacks(void)

    # If you disable the lib starting its own io thread, you'll need to call this from your own
    # #ifdef DISCORD_DISABLE_IO_THREAD
    DISCORD_EXPORT void Discord_UpdateConnection(void)
    # #endif

    DISCORD_EXPORT void Discord_UpdatePresence(const DiscordRichPresence* presence)
    DISCORD_EXPORT void Discord_ClearPresence(void)

    DISCORD_EXPORT void Discord_Respond(const char* userid, /* DISCORD_REPLY_ */ int reply)

    DISCORD_EXPORT void Discord_UpdateHandlers(DiscordEventHandlers* handlers)

    # #ifdef __cplusplus
/* extern "C" */
# #endif
