# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d9/teamshadowd3d9.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d9/teamshadowd3d9.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMSHADOWD3D9_H  (preprocessor? i barely know her)
TEAMSHADOWD3D9_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

void: "extern" = None
_rwTeamD3D9SkinnedShadowsRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

void: "extern" = None
_rwTeamD3D9StaticShadowsRenderCallback( RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)


# #endif /* TEAMSHADOWD3D9_H */
