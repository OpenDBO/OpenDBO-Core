# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConcept.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConcept.h` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlWorldConcept.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 12. 04
# Abstract		: Simulation world concept class
#
# Desc         :
#


# #ifndef __NTL_WORLDCONCEPT_H__  (preprocessor? i barely know her)
__NTL_WORLDCONCEPT_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlWorldConceptDefine import *  # noqa: F403 (it is fine)
from NtlWorldConceptController import *  # noqa: F403 (it is fine)

CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup NtlSimulation
# \brief 게임내의 여러 시스템에 관련된 World Concept를 정의하는 클래스
# (한번에 활성화되는 World Concept은 2개이상이 될 수도 있다)
# \date 2007-06-14
# \author agebreak
class CNtlWorldConcept(RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlWorldConcept": ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Reset(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def AddWorldPlayConcept(self, ePlayConcept) -> None: ...  #/< 활성화된 WorldConcept 리스트에 새로운 World Concept를 추가한다.
    def RemoveWorldPlayConcept(self, ePlayConcept) -> None: ...  #/< 활성화된 WorldConcept 리스트에서 World Concept을 제거한다.

    def DeleteGradeWorldPlayConcept(self, uiGrade) -> None: ...

    def IsActivePlayConcept(self, ePlayConcept) -> "RwBool": ...  #/< 현재 WorldConcept이 활성화 되어 있는지를 반환한다.
    def IsActivePlayGrade(self, uiGrade) -> "RwBool": ...  #/< 현재 Grade가 활성화 되어있는가.
    def GetWorldConceptController(self, eWorldConcept) -> "CNtlWorldConceptController": ...  #/< World Concept에 해당하는 컨트롤러 객체를 반환한다.
    def FindGradeExtController(self, uiGrade) -> "CNtlWorldConceptController": ...

    def BeforeLoadingDirect(self) -> None: ...
    def AfterLoadingDirect(self) -> None: ...

    def IsBeforeLoadingDirect(self) -> "RwBool": ...
    def IsAfterLoadingDirect(self) -> "RwBool": ...
    def IsGrade(self, uiGrade, ePlayType) -> "RwBool": ...

    def HasTutorialWorldConcept(self) -> "RwBool": ...
    def SetHaveTutorialWorldConcept(self, bHave) -> None: ...

    #---------------- Methods for status checking ---------------//
    def EnableAction(self, bEnable) -> None: ...
    def IsEnableAction(self, eAction, bUnknown=False) -> "RwBool": ...  #/< Check whether the current action can be performed.

    #----------------- event handler ------------------------//
    def HandleEvents(self, pMsg) -> None: ...


    #----------------- world conpect rule ------------------------//

    def IsMoveableArea(self, pActor, pPos, pDestPos) -> "RwBool": ...
    def IsVisiblePCInCinematic(self, arg1) -> "RwBool": ...

    def CanUseSkill(self, hSerialID, uiResultCode) -> "RwBool": ...

    def IsEnemyTargetFromAvatarActor(self, pActor, hTargetSerial) -> "RwBool": ...  #/<
    def IsEnemyTargetFromAvatarActor(self, pActor, pSobObj) -> "RwBool": ...
    def FindNearEnemyFromAvatarActor(self, pActor) -> "CNtlSobActor": ...  #/<

    # protected:  (we are all consenting adults here)

    ListController = list

    self.m_pInstance: "CNtlWorldConcept" = None
    self.m_listController: "ListController" = None

    self.m_bActionEnable: "RwBool" = None
    self.m_bIsNightOn: "RwBool" = None  #/< 현재 Night가 On인지 Off인지 판별하는 플래그

    self.m_bHasTutorialWorldConcept: "RwBool" = None


#/ World Concept 클래스의 싱글톤 객체를 반환한다.
def GetNtlWorldConcept() -> "CNtlWorldConcept":
    return CNtlWorldConcept.GetInstance()

# #endif
