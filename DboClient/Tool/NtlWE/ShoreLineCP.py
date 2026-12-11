# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/ShoreLineCP.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/ShoreLineCP.cpp` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ShoreLineCP import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)


def __init__(self, Pos):
    m_pCPUIObj = None

    PLEntityCreateParam: "SPLEntityCreateParam" = None
    PLEntityCreateParam.pPos = Pos

    m_pCPUIObj = CNtlPLObject(GetSceneManager().CreateEntity(PLENTITY_OBJECT, "CONTROL_POINT_DUMMY", PLEntityCreateParam))
    DBO_ASSERT(m_pCPUIObj, "Entity create failed.")

    m_pCPUIObj.SetFadeEnable(False)

    m_NmlFixed = False

def __del__(self):
    GetSceneManager().DeleteEntity(m_pCPUIObj)
    m_pCPUIObj = None

def GetPosition(self) -> "RwV3d":
    return m_pCPUIObj.GetPosition()

def SetPosition(self, Pos) -> "VOID":
    m_pCPUIObj.SetPosition(Pos)
