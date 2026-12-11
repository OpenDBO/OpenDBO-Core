# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlCoreLogic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlCoreLogic.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlCoreLogic.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 7. 14
# Abstract		: Main Logic.
#
# Desc         :
#


# #ifndef __NTL_CORELOGIC__  (preprocessor? i barely know her)
__NTL_CORELOGIC__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)


#RWS_DEFINE_EVENT(iMsgUpdateTick, 0, "Sent just before each MsgUpateTick.");

#
# \ingroup Client
# client의 모든 simulation object에 system event를 보내는 객체이다.
# 여기에는 free tick, 10 frame sync tick, 20 frame sync tick, 10 frame sync tick이 존재한다.
#

class CNtlCoreLogic:
    # private:  (we are all consenting adults here)

    self.m_bEnabled: "bool" = None
    /**< tick의 enable 및 disable flag*/

    self.m_fFreeElapsed: "float" = None
    /**< free sync tick*/
    self.m_fSync30Elapsed: "float" = None
    /**< 30 frame sync tick에 사용되는 delta time 변수*/
    self.m_fSync20Elapsed: "float" = None
    /**< 20 frame sync tick에 사용되는 delta time 변수*/
    self.m_fSync10Elapsed: "float" = None
    /**< 10 frame sync tick에 사용되는 delta time 변수*/

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

    #
    # \ingroup Client
    # client의 rendering 객체에 여러가지 sync의 tick event를 보낸다.
    # 모든 simulation object는 tick event를 받아서 update를 한다.
    #
    def Update(self, fElapsed) -> None: ...

    # simulation object tick의 enable 및 disable
    def SetEnabled(self, bEnabled) -> None: ...

def SetEnabled(self, bEnabled) -> None:
    m_bEnabled = bEnabled

# #endif
