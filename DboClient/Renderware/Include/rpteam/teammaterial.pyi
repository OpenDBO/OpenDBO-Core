# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teammaterial.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teammaterial.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMMATERIAL_H  (preprocessor? i barely know her)
TEAMMATERIAL_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from team import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
TeamMaterialTeamExt = struct TeamMaterialTeamExt
@dataclass  # was a struct
class TeamMaterialTeamExt:
    self.team: "RpTeam" = None
    self.teamTexture: "RwTexture" = None
    self.numOfPlayerSpecifics: "RwUInt32" = None
    self.playerTextures: "RwTexture" = None
    self.playerColors: "RwRGBA" = None

TeamMaterialData = struct TeamMaterialData
@dataclass  # was a struct
class TeamMaterialData:
    self.numOfTeams: "RwUInt32" = None
    self.teams: "TeamMaterialTeamExt" = None

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================
TeamMaterialDataOffset: "RwInt32" = None

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ---- Team Material data ----
TEAMMATERIALGETDATA = lambda material: None
(((material)+ \ TeamMaterialDataOffset))

TEAMMATERIALGETCONSTDATA = lambda material: None
(((material)+ \ TeamMaterialDataOffset))

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
extern void *
_rpTeamMaterialConstructor(void *object, RwInt32 offset, RwInt32 size)

extern void *
_rpTeamMaterialDestructor(void *object, RwInt32 offset, RwInt32 size)

extern void *
_rpTeamMaterialCopy( void *dstObject, const void *srcObject, RwInt32 offset, RwInt32 size )

# #endif /* TEAMMATERIAL_H */
