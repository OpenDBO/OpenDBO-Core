# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldRpLightManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldRpLightManager.h` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #pragma  once

import rwcore  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)

from ceventhandler import *  # noqa: F403 (it is fine)

#Light Mode 에서 사용할 더미 정보.
@dataclass  # was a struct
class SLightModeData:
    self.vPosision: "RwV3d" = None
    self.vRotation: "RwV3d" = None
    self.rgbafColor: "RwRGBAReal" = None

class CNtlWorldRpLightProxy:
    # protected:  (we are all consenting adults here)
    self.m_fLightValue: "RwReal" = None

    # public:  (we are all consenting adults here)
    def __init__(self):
        m_fLightValue = RwRealMINVAL
    def __del__(self):
        pass

    def OnAddRpLight(self, pRpLight) -> None:
        pass
    def OnRemoveRpLight(self, pRpLight) -> None:
        pass

    def OnRequestAddRpLight(self, pRpLight) -> None:
        pass
    def OnRequestRemoveRpLight(self, pRpLight) -> None:
        pass

    def OnUpdate(self, pRpLight, fElapsed) -> None:
        pass
    def OnRender(self, pRpLight) -> None:
        pass

    def GetLightValue(self) -> "RwReal":
        return m_fLightValue
    def SetLightValue(self, fLightValue) -> None:
        m_fLightValue = fLightValue

class CNtlWorldRpLightManager(RWS.CEventHandler):
    # protected:  (we are all consenting adults here)
    self.g_pNtlWorldRpLightManager: "CNtlWorldRpLightManager" = None

    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class SRpLightData:
        self.pRpLight: "RpLight" = None
        self.fDistance: "RwReal" = None

        self.pProxy: "CNtlWorldRpLightProxy" = None

        def __init__(self, _pRpLight, _pProxy):
            pRpLight = _pRpLight
            pProxy = _pProxy
            fDistance = 0.0

        def CalcDistance(self, pvPos) -> None:
            if RpLightGetType(pRpLight) == rpLIGHTAMBIENT or RpLightGetType(pRpLight) == rpLIGHTDIRECTIONAL:
                fDistance = RwRealMINVAL
            else:
                vTemp: "RwV3d" = None
                RwV3dSubMacro(vTemp, pvPos, RwMatrixGetPos(RwFrameGetMatrix(RpLightGetFrame(pRpLight))))
                fDistance = CNtlMath.MathRwV3dSquaredLength(vTemp)

    RPLIGHT_LIST = list
    RPLIGHT_LIST_IT = RPLIGHT_LIST.iterator

    # protected:  (we are all consenting adults here)
    self.m_listRpLight: "RPLIGHT_LIST" = None
    self.m_listRpLightStandBy: "RPLIGHT_LIST" = None

    self.m_listRpLightRealLoaded: "RPLIGHT_LIST" = None
    self.m_listRpLightDummyLoaded: "RPLIGHT_LIST" = None

    self.m_listRpLightRealLoadedStatic: "RPLIGHT_LIST" = None
    self.m_listRpLightDummyLoadedStatic: "RPLIGHT_LIST" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlWorldRpLightManager":
        return g_pNtlWorldRpLightManager
    def CreateInstance(self) -> None: ...
    def DestroyInstance(self) -> None: ...

    # public:  (we are all consenting adults here)
    def Create(self) -> None: ...
    def Destroy(self) -> None: ...

    def SaveSwap(self) -> None: ...
    def LoadSwap(self) -> None: ...

    def Update(self, fElapsed) -> None: ...
    def Render(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    def RequestAddRpLight(self, pRpLight, pProxy) -> None: ...
    def RequestRemoveRpLight(self, pRpLight) -> None: ...
    def RequestCreateRpLight(self, pRpLight, pProxy) -> None: ...
    def RequestDestroyRpLight(self, pRpLight) -> None: ...

    # protected:  (we are all consenting adults here)
    def AddRpLightList(self, listRpLight, pRpLight, pProxy) -> "RwBool": ...
    def RemoveRpLightList(self, listRpLight, pRpLight) -> "RwBool": ...
    def FindRpLightList(self, listRpLight, pRpLight, it) -> "RwBool": ...
    def SortRpLightList(self, listRpLight) -> None: ...
    def DistRpLightList(self, listRpLight) -> None: ...
    def UpdateRpLightList(self, listRpLight, fElapsed) -> None: ...
    def RenderRpLightList(self, listRpLight) -> None: ...

    def AddRpLight(self, sRpLightData) -> "RwBool": ...
    def RemoveRpLight(self, sRpLightData) -> "RwBool": ...

    # DUMMY DIRECTION SETTING
    # protected:  (we are all consenting adults here)
    self.m_pNtlPLLightObjectStaticDummy = [None] * 3  # was CNtlPLEntity[3]
    self.m_pAtomicCtlPt: "RpAtomic" = None

    # public:  (we are all consenting adults here)
    def GetStaticDummy(self, iIdx) -> "CNtlPLEntity":
        return m_pNtlPLLightObjectStaticDummy[iIdx]

    def PickLightMode(self, sLightModeData, fDist) -> "RwBool": ...
    def RenderLightMode(self, sLightModeData, bPick) -> None: ...

    def GetLightNumRealLoaded(self) -> "RwInt32":
        return m_listRpLightRealLoaded.size()
    def GetLightNumDummyLoaded(self) -> "RwInt32":
        return m_listRpLightDummyLoaded.size()

    def GetLightNumStaticRealLoaded(self) -> "RwInt32":
        return m_listRpLightRealLoadedStatic.size()
    def GetLightNumStaticDummyLoaded(self) -> "RwInt32":
        return m_listRpLightDummyLoadedStatic.size()
