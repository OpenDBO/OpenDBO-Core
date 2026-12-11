# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/null/multiTexNull.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/null/multiTexNull.c` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# multiTexNull.c
#
# Support for xbox and GameCube multitexturing data in null builds.
# This just means that we can access a texture array and the name of
# an effect. We do not have access to the effect data itself.

#
# Includes

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
from rwcore import *  # noqa: F403 (it is fine)

from multiTex import *  # noqa: F403 (it is fine)

#
@dataclass  # was a struct
class BlindEffect:
    self.size: "RwUInt32" = None
    self.version: "RwUInt32" = None
    self.data: "void" = None


#
RwInt32: "static" = None
def NullEffectGetSize(effect):
    blind: "BlindEffect" = None

    RWFUNCTION(RWSTRING("NullEffectGetSize"))
    RWASSERT(effect)

    blind = (effect + 1)

    RWRETURN(blind.size)

#
static const RpMTEffect *
def NullEffectWrite(effect, stream):
    blind: "BlindEffect" = None

    RWFUNCTION(RWSTRING("NullEffectWrite"))
    RWASSERT(effect)
    RWASSERT(stream)

    blind = (effect + 1)

    # Write the chunk header
    if not _rwStreamWriteVersionedChunkHeader( stream, rwID_EXTENSION, blind.size, blind.version, RWBUILDNUMBER):
        RWRETURN(None)

    # Write the data
    if not RwStreamWrite(stream, blind.data, blind.size):
        RWRETURN(None)

    RWRETURN(effect)


#
static RpMTEffect *
def NullEffectRead(stream, platformID, version, length):
    effect: "RpMTEffect" = None
    blind: "BlindEffect" = None
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("NullEffectRead"))
    RWASSERT(stream)

    # Allocate memory for the effect
    size = len(RpMTEffect) + len(BlindEffect) + length
    effect = RwMalloc(size, rwID_MULTITEXPLUGIN | rwMEMHINTDUR_EVENT)
    if not effect:
        RWERROR((E_RW_NOMEM, size))
        RWRETURN(None)

    # Initialize - we need to store the stream version for streaming out
    # later. This prevents interference with any necessary conversion to
    # be done on the target platform.
    _rpMTEffectInit(effect, platformID)
    blind = (effect + 1)
    blind.version = version
    blind.size = length

    # Read the blind data
    if length != RwStreamRead(stream, blind.data, length):
        RwFree(effect)
        RWRETURN(None)

    RWRETURN(effect)


#
RwBool
_rpMultiTexturePlatformPluginsAttach(void)
    RWFUNCTION(RWSTRING("_rpMultiTexturePlatformPluginsAttach"))

    # Attach multitexture plugin system
    if not _rpMultiTexturePluginAttach():
        RWRETURN(False)

    # Register a multitexture plugin specific to GameCube
    if not _rpMaterialRegisterMultiTexturePlugin( rwID_GAMECUBE, rwID_GCNMATPLUGIN, 0):
        RWRETURN(False)

    # Register gamecube effects - just streams blind data
    if not _rpMTEffectRegisterPlatform(rwID_GAMECUBE, NullEffectRead, NullEffectWrite, NullEffectGetSize, None):
        RWRETURN(False)

    # Register a multitexture plugin specific to XBOX
    if not _rpMaterialRegisterMultiTexturePlugin( rwID_XBOX, rwID_XBOXMATPLUGIN, 0):
        RWRETURN(False)

    # Register xbox effects - just streams blind data
    if not _rpMTEffectRegisterPlatform(rwID_XBOX, NullEffectRead, NullEffectWrite, NullEffectGetSize, None):
        RWRETURN(False)

    RWRETURN(True)
