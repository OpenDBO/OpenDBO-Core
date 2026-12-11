# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlStageManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlStageManager.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlStageManager.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 7. 14
# Abstract		: Stage Manager.
#
# Desc         :
#


# #ifndef __NTL_STAGE_MANAGER__  (preprocessor? i barely know her)
__NTL_STAGE_MANAGER__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)

CNtlStage = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup Client
# active된 stage를 관리하는 class이다.
# stage manager class는 event를 받아서 처리하는데,
# event에는 stage 생성/삭제가 존재한다.
# event id에는 g_EventCreateStage, g_EventDeleteStage가 쓰이며,
# NtlGlobalEvent.h에 선언되어 있다.

class CNtlStageManager(RWS.CEventHandler):
    # private:  (we are all consenting adults here)

    list m_listStage
    /**< active stage objectlist*/

    # protected:  (we are all consenting adults here)

    #
    #
    # \return CNtlStageManager class를 상속받는 class에서 함수를 재정의 하여 stage name에 해당하는 stage를 생성하여
    # 리턴한다.
    # 생성된 stage는 active stage list에 등록된다.
    @abstractmethod
    def CreateStage(self, pStageName) -> "CNtlStage": ...

    #
    #
    # stage를 삭제하고, active stage list에서 제거한다.
    def DeleteStage(self, pStage) -> None: ...

    #
    #
    # \return 현재 active된 stage중에서 stage name과 CNtlStage를 찾아서 리턴한다.
    def FindActiveStage(self, pStageName) -> "CNtlStage": ...


    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

    def PostRender(self) -> None: ...

    def ExistStage(self, pStageName) -> "RwBool": ...

    def GetActiveStage(self) -> "CNtlStage": ...

    #
    #
    # event handler
    def HandleEvents(self, pMsg) -> None: ...

# #endif
