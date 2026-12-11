# -*- coding: utf-8 -*-
"""
DboClient/Lib/Discord/discord_rpc_minimal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Discord/discord_rpc_minimal.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef DISCORD_RPC_MINIMAL_H  (preprocessor? i barely know her)
DISCORD_RPC_MINIMAL_H = True

@dataclass  # was a struct
class DiscordUser:
    self.userId: "char" = None
    self.username: "char" = None
    self.discriminator: "char" = None
    self.avatar: "char" = None

# typedef void (*DiscordReadyHandler)(const DiscordUser* connectedUser)
# typedef void (*DiscordDisconnectedHandler)(int errcode, const char* message)
# typedef void (*DiscordErrorHandler)(int errcode, const char* message)
# typedef void (*DiscordJoinGameHandler)(const char* joinSecret)
# typedef void (*DiscordSpectateGameHandler)(const char* spectateSecret)
# typedef void (*DiscordJoinRequestHandler)(const DiscordUser* request)

@dataclass  # was a struct
class DiscordEventHandlers:
    self.ready: "DiscordReadyHandler" = None
    self.disconnected: "DiscordDisconnectedHandler" = None
    self.errored: "DiscordErrorHandler" = None
    self.joinGame: "DiscordJoinGameHandler" = None
    self.spectateGame: "DiscordSpectateGameHandler" = None
    self.joinRequest: "DiscordJoinRequestHandler" = None

DISCORD_REPLY_NO = 0
DISCORD_REPLY_YES = 1
DISCORD_REPLY_IGNORE = 2

def Discord_Initialize(applicationId, handlers, autoRegister, optionalSteamId) -> None: ...
def Discord_Shutdown() -> None: ...
def Discord_RunCallbacks() -> None: ...
def Discord_UpdatePresence(presence) -> None: ...
def Discord_ClearPresence() -> None: ...
def Discord_Respond(userid, reply) -> None: ...

@dataclass  # was a struct
class DiscordRichPresence:
    self.state: "char" = None
    self.details: "char" = None
    long long startTimestamp
    long long endTimestamp
    self.largeImageKey: "char" = None
    self.largeImageText: "char" = None
    self.smallImageKey: "char" = None
    self.smallImageText: "char" = None
    self.partyId: "char" = None
    self.partySize: "int" = None
    self.partyMax: "int" = None
    self.matchSecret: "char" = None
    self.joinSecret: "char" = None
    self.spectateSecret: "char" = None
    self.instance: "int" = None

# #endif
