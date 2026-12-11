# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobVehicleProxy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobVehicleProxy.h` (110 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: CNtlSobVehicleProxy
# Author		: JeongHo, Rho
# Copyright		: (주)NTL
# Date			: 2008. 11. 4
# Abstract		: Simulation vehicle Proxy
#
# Desc         :
#

# #ifndef __NTL_SOB_VEHICLE_PROXY_H__  (preprocessor? i barely know her)
__NTL_SOB_VEHICLE_PROXY_H__ = True


from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)


CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")


class CNtlSobVehicleProxy(CNtlSobProxy):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this


        # private:  (we are all consenting adults here)

    self.m_pPLVehicle: "CNtlPLCharacter" = None


    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, uiCompType) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def HandleEvents(self, msg) -> None: ...

    def GetPLMainEntity(self) -> "CNtlPLEntity": ...


    # public:  (we are all consenting adults here)

    #
    # transform에 관현된 함수.

    def SetPosition(self, pPos) -> None: ...

    def SetDirection(self, pDir) -> None: ...

    def GetDirection(self) -> "RwV3d": ...

    def SetAngleY(self, fAngle) -> None: ...

    #
    # animation에 관련된 함수.

    def SetBaseAnimation(self, uiAnimKey, bLoop=True, fStartTime=0.0) -> None: ...

    def IsExistBaseAnimation(self, uiAnimKey) -> "RwBool": ...

    def GetBaseAnimationKey(self) -> "RwUInt32": ...

    def IsBaseAnimationEnd(self) -> "RwBool": ...

    def SetAnimSpeed(self, fAniSpeed) -> None: ...
    def GetAnimSpeed(self) -> "RwReal": ...

    #
    # entity에 관련된 함수.

    def GetPLEntityHeight(self) -> "RwReal": ...
    def GetPLEntityWidth(self) -> "RwReal": ...
    def GetPLEntityDepth(self) -> "RwReal": ...
    def GetPLEntityBaseScale(self) -> "RwReal": ...
    def GetScale(self) -> "RwReal": ...

    #
    # visible에 관련된 함수.

    def EnableVisible(self, bEnable) -> None: ...


    # protected:  (we are all consenting adults here)

    def CreateVehicleEntity(self, vLoc, vDir, uiVehicleTblIdx, bForChild) -> "CNtlPLCharacter": ...

    def DeleteVehicleEntity(self, pPLVehicle) -> None: ...

def GetPLMainEntity(self) -> "CNtlPLEntity":
    return CNtlPLEntity( m_pPLVehicle )


# #endif
