# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviDetour.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviDetour.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_DETOUR_H_  (preprocessor? i barely know her)
_NTL_NAVI_DETOUR_H_ = True

#////////////////////////////////////////////////////////////////////////
#
# Detour navigation backend ([Navigator] Backend=detour|shadow).
#
# Answers the INtlNavi calls from baked Recast/Detour data
# (DetourDataPath/<world>/, see NtlNaviDetourFormat.h) and takes world info and
# properties (attribute / zone / text index) from the same path_navi_data
# folder PathEngine uses, through CNtlNaviDataMng (no PathEngine involved).
#
# Built only when Recast/Detour is present (third_party/recastnavigation-1.6.0,
# scripts/deps/fetch-deps.py). Otherwise NaviGetDetourBackend() returns NULL and
# the router keeps every world on PathEngine.
#
#////////////////////////////////////////////////////////////////////////

class INtlNaviDetourBackend(INtlNavi):
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass

    # Root of the baked data (one folder per world id). Call before LoadWorlds().
    @abstractmethod
    def SetDataPath(self, pszDetourRoot) -> None: ...

    # Baked data exists (and its index is readable) for this world
    @abstractmethod
    def HasWorldData(self, uiWorldID) -> "bool": ...

    # Loads world info + properties from pszNaviRoot/<world>/ and opens the baked data of each world.
    # Navmesh tiles themselves load lazily on first use.
    @abstractmethod
    def LoadWorlds(self, pszNaviRoot, defWorlds, byLoadFlags) -> "bool": ...

# NULL when this build has no Recast/Detour
def NaviGetDetourBackend() -> "INtlNaviDetourBackend": ...

# Folder names under a directory that are plain numbers (world ids). Portable (Windows / Linux).
def NaviListNumericFolders(pszRoot, vecOut) -> None: ...

# #endif
