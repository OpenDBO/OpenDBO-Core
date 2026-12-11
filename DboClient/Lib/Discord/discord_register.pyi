# -*- coding: utf-8 -*-
"""
DboClient/Lib/Discord/discord_register.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Discord/discord_register.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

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

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    DISCORD_EXPORT void Discord_Register(const char* applicationId, const char* command)
    DISCORD_EXPORT void Discord_RegisterSteamGame(const char* applicationId, const char* steamId)

    # #ifdef __cplusplus
# #endif
