# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMVehicleActLayer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMVehicleActLayer.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMVehicleActLayer.h
# Author		: JeongHo, Rho
# Copyright	: (주)NTL
# Date			: 2008. 11. 12
# Abstract		: fsm vehicle act layer
#
# Desc         :
#

# #ifndef __NTL_FSM_VEHICLE_LAYER_H__  (preprocessor? i barely know her)
__NTL_FSM_VEHICLE_LAYER_H__ = True


from NtlFSMLayer import *  # noqa: F403 (it is fine)


class CNtlFSMVehicleActLayer(CNtlFSMLayer):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    def CreateController(self, uiController) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # 이 class가 생성된 후 바로 호출하는 함수
    #
    def Create(self, uiController) -> "RwBool": ...

    #
    # 이 class가 소멸되기 전에 호출하는 함수
    #
    def Destroy(self) -> None: ...

    #
    # layer update 함수.
    #
    def Update(self, fElapsed) -> None: ...

    #
    # layer event handler 함수.
    #
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


# #endif
