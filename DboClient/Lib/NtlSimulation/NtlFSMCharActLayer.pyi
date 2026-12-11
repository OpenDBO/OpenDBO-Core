# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMCharActLayer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMCharActLayer.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMCharActLayer.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 9
# Abstract		: fsm character act layer
#
# Desc         :
#

# #ifndef __NTL_FSM_CAHRACT_LAYER_H__  (preprocessor? i barely know her)
__NTL_FSM_CAHRACT_LAYER_H__ = True

from NtlFSMLayer import *  # noqa: F403 (it is fine)

CNtlBehaviorCharPush = object  # forward declaration (python: "what is a forward declaration")
CNtlBehaviorCharShock = object  # forward declaration (python: "what is a forward declaration")
CNtlBehaviorCharKnockDown = object  # forward declaration (python: "what is a forward declaration")
CNtlBehaviorCharBattleAdjustMove = object  # forward declaration (python: "what is a forward declaration")

class CNtlFSMCharActLayer(CNtlFSMLayer):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_pBePush: "CNtlBehaviorCharPush" = None
    self.m_pBeShock: "CNtlBehaviorCharShock" = None
    self.m_pKnownDown: "CNtlBehaviorCharKnockDown" = None
    self.m_pBeBattleAdjustMove: "CNtlBehaviorCharBattleAdjustMove" = None  # tw: slides to the server position when a standing state starts

    # private:  (we are all consenting adults here)

    def CreateController(self, uiController) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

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

    def GetBattleAdjustMove(self) -> "CNtlBehaviorBase": ...

# #endif
