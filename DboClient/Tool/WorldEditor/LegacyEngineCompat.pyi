# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/LegacyEngineCompat.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/LegacyEngineCompat.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# LegacyEngineCompat.h
#
# The editor was written against an older NTL presentation layer. The few engine concepts it still relies on
# and that no longer exist are kept here, so the editor sources stay close to the original.

# pragma once: Python only imports a module once, so this is now a feature

# shadow options of an atomic: the engine only keeps an on/off flag per object now
class EShadowOption(IntEnum):
    E_SHADOW_OPTION_NONE = 0x00
    E_SHADOW_OPTION_TERRAIN = 0x01
    E_SHADOW_OPTION_OBJECT = 0x02

CNtlPLObjectProperty = object  # forward declaration (python: "what is a forward declaration")

def PlObjectGetShadowProjectOption(pProperty) -> "EShadowOption":
    return pProperty.GetEnableShadow() ? E_SHADOW_OPTION_TERRAIN : E_SHADOW_OPTION_NONE

def PlObjectGetShadowSubjectOption(pProperty) -> "EShadowOption":
    return pProperty.GetEnableShadow() ? E_SHADOW_OPTION_TERRAIN : E_SHADOW_OPTION_NONE

def PlObjectHasAnimation(pProperty) -> "bool":
    return not pProperty.m_strAnimFileName.empty()

def PlObjectGetDefaultAnimationSpeed(CNtlPLObjectProperty) -> "float":
    return 1.0

# the old engine headers pulled in these helpers
# #ifndef Min  (preprocessor? i barely know her)
Min = lambda  a, b : ( ( (a) < (b) ) ? (a) : (b) )
# #endif
# #ifndef Max
Max = lambda  a, b : ( ( (a) > (b) ) ? (a) : (b) )
# #endif
