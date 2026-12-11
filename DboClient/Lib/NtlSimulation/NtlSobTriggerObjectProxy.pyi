# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobTriggerObjectProxy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobTriggerObjectProxy.h` (198 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: CNtlSobTriggerObjectProxy
# Author		: Peessi
# Copyright		: (주)NTL
# Date			: 2006. 10. 23
# Abstract		: Simulation trigger object Proxy
#
# Desc         :
#

# #ifndef __NTL_SOB_TRIGGEROBJECT_PROXY_H__  (preprocessor? i barely know her)
__NTL_SOB_TRIGGEROBJECT_PROXY_H__ = True

from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)

CNtlPLPlayerName = object  # forward declaration (python: "what is a forward declaration")
CNtlPLDecal = object  # forward declaration (python: "what is a forward declaration")
CNtlPLObject = object  # forward declaration (python: "what is a forward declaration")
CNtlShareTargetMark = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobTriggerObjectProxy(CNtlSobProxy):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    ANIMATION_CHAIN = list

    @dataclass  # was a struct
    class SFADE_IN_OUT_INFO:
        self.fCurAlpha: "RwReal" = None
        self.fDestAlpha: "RwReal" = None
        self.bShow: "RwBool" = None

    TLQ_STAND_TIME = (2.)
    PID_STAND_TIME = (2.)

    # private:  (we are all consenting adults here)

    self.m_pPLObject: "CNtlPLObject" = None
    /** trigger object */
    self.m_pObjName: "CNtlPLPlayerName" = None
    /** presentation trigger object name entity */
    self.m_pTargetMark: "CNtlPLEntity" = None
    /** trigger object target mark */
    self.m_pQuestMark: "CNtlPLEntity" = None
    /** trigger object quest mark */
    self.m_pDojoSealEff: "CNtlPLEntity" = None
    /** Dojo seal effect */
    self.m_pShareTargetMark: "CNtlShareTargetMark" = None  #/< 공유 타겟 마크

    self.m_fObjectWidth: "RwReal" = None
    /** trigger object width */
    self.m_fObjectHeight: "RwReal" = None
    /** trigger object height */
    self.m_fObjectDepth: "RwReal" = None
    /** trigger object depth */

    self.m_byMainState: "RwUInt8" = None
    self.m_bySubState: "RwUInt8" = None
    self.m_AnimChain: "ANIMATION_CHAIN" = None
    self.m_bPlay: "RwBool" = None
    self.m_fPlayTime: "RwReal" = None

    self.FADE_RATIO: "RwReal" = None
    self.m_sFadeInOutInfo: "SFADE_IN_OUT_INFO" = None

    self.m_fTLQTime: "RwReal" = None
    self.m_fPIDTime: "RwReal" = None

    # protected:  (we are all consenting adults here)

    #
    # trigger object 이름 생성.
    def CreatePLObjectName(self) -> None: ...
    def DeletePLObjectName(self) -> None: ...

    #
    # trigger object target mark
    def CreatePLTargetMark(self) -> None: ...
    def DeletePLTargetMark(self) -> None: ...

    #
    # trigger object quest mark
    def CreatePLQuestMark(self, pKey) -> None: ...
    def DeletePLQuestMark(self) -> None: ...

    #
    # Dojo seal effect
    def CreateDojoSealEffect(self, uiMainState) -> None: ...
    def DeleteDojoSealEffect(self) -> None: ...

    #/ 공유 타겟 마크
    def CreateShareTargetMark(self, bySlot, type) -> None: ...
    def DeleteShareTargetMark(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Create(self, uiCompType) -> "RwBool": ...
    def Destroy(self, arg1) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, msg) -> None: ...

    #-------------------------------------------------------------------------------
    # event handler
    #-------------------------------------------------------------------------------

    # public:  (we are all consenting adults here)

    def SobCreateEventHandler(self, pMsg) -> None: ...
    def SobTargetSelectEventHandler(self, pMsg) -> None: ...
    def SobAttackSelectEventHandler(self, pMsg) -> None: ...
    def SobTargetSelectReleaseEventHandler(self, pMsg) -> None: ...
    def SobShareTargetSelectHandler(self, msg) -> None: ...
    def SobShareTargetReleaseHandler(self, msg) -> None: ...
    def SobQuestMark(self, pMsg) -> None: ...
    def SobUpdateState(self, pMsg) -> None: ...
    def SobAnimEnd(self, pMsg) -> None: ...

    # plays a chain the object table does not hold, the last animation loops (tw: the dwc statue when a party goes in)
    def PlayAnimChain(self, byMainState, listAnim) -> None: ...

    # public:  (we are all consenting adults here)

    #---------------------------------------------------
    # main presentation entity에 관련된 함수
    #---------------------------------------------------

    #
    # transform에 관현된 함수.

    def SetPosition(self, pPos) -> None: ...
    def SetDirection(self, pDir) -> None: ...
    def GetDirection(self) -> "RwV3d": ...
    def SetAngleY(self, fAngle) -> None: ...

    #
    def EnableVisible(self, bEnable) -> None: ...

    #
    # entity 정보에 관한 함수.

    # presentation main entity
    def GetPLMainEntity(self) -> "CNtlPLEntity": ...

    # pl entity의 폭을 얻어온다.
    def GetPLEntityWidth(self) -> "RwReal": ...

    # pl entity의 높이를 얻어온다.
    def GetPLEntityHeight(self) -> "RwReal": ...

    # pl entity의 depth을 얻어온다.
    def GetPLEntityDepth(self) -> "RwReal": ...

    # material에 관현된 함수.
    def SetAlpha(self, byAlpha) -> None: ...

    #
    # Decoration에 관련된 함수

    # Entity 상단의 이름을 보여줄지 여부
    def EnableNameVisible(self, bVisible) -> None: ...

    # Entity 상단의 이름 색상을 변경한다
    def SetNameColor(self, pwcName, color) -> None: ...

    # protected:  (we are all consenting adults here)
    def IsScouterObject(self) -> "RwBool": ...
    def IsTLQObject(self) -> "RwBool": ...
    def IsPIDObject(self) -> "RwBool": ...
    def IsDojoSealObject(self) -> "RwBool": ...

    def InitState(self, byMainState, bySubState) -> None: ...
    def UpdateState(self, byMainState, bySubState, uiStateTime) -> None: ...

    def UpdateTLQObject(self, fElapsed) -> None: ...

    def UpdatePIDObject(self, fElapsed) -> None: ...

    def PlayAnimation(self, fPlayTime) -> None: ...

    def Fade(self, bFadeIn) -> None: ...
    def UpdateFadeInOut(self, fElapsed) -> None: ...

def GetPLMainEntity(self, arg1) -> "CNtlPLEntity":
    return CNtlPLEntity( m_pPLObject )


# #endif
