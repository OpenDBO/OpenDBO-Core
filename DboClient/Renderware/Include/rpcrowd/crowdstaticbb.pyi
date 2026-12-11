# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcrowd/crowdstaticbb.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpcrowd/crowdstaticbb.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# crowdstaticbb.h
#
# Static billboard geometry system for RpCrowd. Used by various platforms.
# Other platforms (GCN and PS2) generate billboards from the base quads on
# the fly.

# #ifndef CROWDSTATICBB_H  (preprocessor? i barely know her)
CROWDSTATICBB_H = True

from rwcore import *  # noqa: F403 (it is fine)
from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpcrowd import *  # noqa: F403 (it is fine)

#
# Types
@dataclass  # was a struct
class _rpCrowdStaticBB:
    self.atomic: "RpAtomic" = None
    self.splitTextures: "RpCrowdTexture" = None
    /* Array of Arrays of texture pointers. */
    self.materials: "RpMaterial" = None
    /* Crowd Materials */
    self.numMatPerSeq: "RwUInt32" = None
rpCrowdStaticBB = struct _rpCrowdStaticBB


#
# Functions
def _rpCrowdStaticBBCreate(crowd, staticBB, numMatPerSeq) -> "RpCrowd": ...

def _rpCrowdStaticBBDestroy(crowd, staticBB) -> "RwBool": ...

def _rpCrowdStaticBBSetTextures(crowd, staticBB) -> "RpCrowd": ...

# 
extern RpMaterial **
_rpCrowdStaticBBCreateCrowdMaterials(RwUInt32 numMaterials)

extern RpGeometry *
_rpCrowdStaticBBCreateCrowdGeometry(RpCrowd *crowd)

RwBool: "extern" = None
_rpCrowdStaticBBAssignCrowdMaterials(RpMaterial **materials, RwUInt32 numMaterials, RpGeometry *geometry)


# #endif /* CROWDSTATICBB_H */
