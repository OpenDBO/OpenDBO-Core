# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teamdictionary.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teamdictionary.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMDICTIONARY_H  (preprocessor? i barely know her)
TEAMDICTIONARY_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

from teamlod import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
RpTeamDictionaryElement = struct RpTeamDictionaryElement
@dataclass  # was a struct
class RpTeamDictionaryElement:
    self.element: "TeamLODAtomic" = None
    self.type: "RpTeamElementType" = None
    self.refCount: "RwUInt32" = None

# ===========================================================================
# --- Public Types ----------------------------------------------------------*
# ===========================================================================
@dataclass  # was a struct
class RpTeamDictionary:
    self.numOfElements: "RwUInt32" = None
    self.elements: "RpTeamDictionaryElement" = None
    self.map: "RwUInt32" = None

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
RwBool: "extern" = None
_rpTeamDictionaryAtomicRights( void *object, RwInt32 offset, RwInt32 size, RwUInt32 extraData )

extern RpTeamDictionaryElement *
_rpTeamDictionaryDestroyElement( RpTeamDictionaryElement *element )

extern RpTeamDictionaryElement *
_rpTeamDictionaryDestroyLODElement( RpTeamDictionaryElement *element, RwUInt32 lodIndex )

extern RpTeamPlayer *
_rpTeamDictionarySetElement( RpTeamPlayer *player, RwUInt32 playerIndex, RwUInt32 dictionaryIndex )

extern RpTeamDictionary *
_rpTeamDictionaryDestroy( RpTeamDictionary *dictionary )

# #endif /* TEAMDICTIONARY_H */
