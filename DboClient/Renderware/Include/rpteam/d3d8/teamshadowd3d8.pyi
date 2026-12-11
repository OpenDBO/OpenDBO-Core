# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/teamshadowd3d8.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/teamshadowd3d8.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMSHADOWD3D8_H  (preprocessor? i barely know her)
TEAMSHADOWD3D8_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

void: "extern" = None
_rwTeamD3D8SkinnedShadowsRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

void: "extern" = None
_rwTeamD3D8StaticShadowsRenderCallback( RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)


# #endif /* TEAMSHADOWD3D8_H */
