# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBrushController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBrushController.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ntlworldbrushcontroller import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlWorldBrushCircle import *  # noqa: F403 (it is fine)
from NtlWorldBrushRectangle import *  # noqa: F403 (it is fine)


#CUSTOM_RTTI_SYSTEM_IMPL_NOPARENT(CNtlWorldBrushController);
#CUSTOM_RTTI_SYSTEM_IMPL(CNtlWB_Circle<CNtlWorldFieldManager>, CNtlWorldBrushController);
#CUSTOM_RTTI_SYSTEM_IMPL(CNtlWB_Rectangle<CNtlWorldFieldManager>, CNtlWorldBrushController);


def __init__(self):
    m_PosWorldMin.x = RwReal(dGET_WORLD_PARAM().WorldValueMin)
    m_PosWorldMin.y = RwReal(dGET_WORLD_PARAM().WorldValueMin)

    m_ExtWorldHSize = dGET_WORLD_PARAM().WorldSizeHalf
    m_Seam2Surface = 0.5

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetID(self) -> "eNTL_BRUSH_TYPE":
    NTL_FUNCTION("CNtlWorldBrushController::GetID")

    NTL_RETURN(m_ID)
