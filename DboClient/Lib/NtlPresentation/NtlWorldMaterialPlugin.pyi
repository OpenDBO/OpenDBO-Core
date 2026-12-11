# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldMaterialPlugin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldMaterialPlugin.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldmaterialplugin.h
#
# copyright (c) 2005 ntl-inc Ltd.
#
# author : woody1019
#
# purpose : expand material plugin 2 use multitextures
#

# #ifndef ntlworldmaterialplugin_h  (preprocessor? i barely know her)
ntlworldmaterialplugin_h = True


#
# headers
from ntlworldcommon import *  # noqa: F403 (it is fine)

CNtlWorldSector = object  # forward declaration (python: "what is a forward declaration")

#
# structures
sRpNtlWorldSectorSplat = struct sRpNtlWorldSectorSplat
@dataclass  # was a struct
class sRpNtlWorldSectorSplat:
    self.pNtlWorldSector: "CNtlWorldSector" = None

#
# definition
rwID_NTL_WORLD_MATERIAL_PLUGIN = (0x77)
dGetNtlWorldSectorSplatInfo = lambda material, offset: ((material + offset))
dGetNtlWorldSectorSplatInfoConst = lambda material, offset: ((material + offset))

#
# prototypes
def RpNtlWorldMaterialPluginAttach() -> "RwInt32": ...
def RpNtlWorldSetSectorSplat(pMaterial, pSectorSplat) -> "RwBool": ...
def RpNtlWorldGetSectorSplat(pMaterial) -> "sRpNtlWorldSectorSplat": ...

# globals
LocalOffset: "RwInt32" = None


# #endif /* ntlworldmaterialplugin_h */
