# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusCamera.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusCamera.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusFramework.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlPostEffectCamera import *  # noqa: F403 (it is fine)

# 카메라 View
class EVenusCameraStaticView(IntEnum):
    E_STATIC_VIEW_FRONT = auto()
    E_STATIC_VIEW_BACK = auto()
    E_STATIC_VIEW_UP = auto()
    E_STATIC_VIEW_DOWN = auto()
    E_STATIC_VIEW_LEFT = auto()
    E_STATIC_VIEW_RIGHT = auto()

#
# \ingroup Venus
# \brief Venus의 카메라 클래스. PostEffectCamera로부터 상속받아서 뽀샤시 기능이 된다.
# \date 2006-08-01
# \author agebreak
class CVenusCamera(CNtlPostEffectCamera):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...
    def Create(self, width, height, zBuffer, fNearClipPlane=1., fFarClipPlane=1000.) -> "RwCamera": ...

    def MouseMessages(self, uMsg, point, zDelta=0, nFlags=0) -> None: ...  #/< 마우스 메시지를 전달한다.

    #/ View Matrix를 초기화 한다.
    def InitViewMatrix(self) -> None: ...
    def InitViewMatrix(self, pCamera) -> None: ...

    #/ View Matrix를 업데이트 한다.
    def UpdateViewMatrix(self, pMove) -> None: ...
    def UpdateViewMatrix(self) -> None: ...
    def UpdateViewMatrix(self, pCamera) -> None: ...

    def GetViewMatrix(self) -> "RwMatrix": ...  #/< 현재 카메라 Matrix를 반환한다.
    def GetViewPosition(self) -> "RwV3d": ...  #/< 현재 카메라 위치를 반환한다.

    def GetArrowMatrix(self, matArrow) -> "RwBool": ...
    def GetClumpMatrix(self, matClump) -> "RwBool": ...

    # Get/Set 메소드
    def SetTargetPosition(self, vTargetPosition) -> None:  #/< 타겟 위치를 설정한다.
        m_vTargetPosition = vTargetPosition
    def GetTargetPosition(self) -> "RwV3d":  #/< LootAt 타겟 위치를 반환한다.
        return m_vTargetPosition

    def SetViewDistance(self, fViewDistance) -> None:  #/< 시야거리를 설정한다.
        m_fViewDistance = fViewDistance

    def GetMoveSpeed(self) -> "RwReal":  #/< Move Speed를 반환한다.
        return m_fMoveSpeed
    def SetMoveSpeed(self, fMoveSpeed) -> None:  #/< Move Speed를 반환한다.
        m_fMoveSpeed = fMoveSpeed

    def GetRotationSpeed(self) -> "RwReal":  #/< Rotation Speed를 반환한다.
        return m_fRotateSpeed
    def SetRotationSpeed(self, fRotationSpeed) -> None:  #/< 현재 회전 속도를 반환한다.
        m_fRotateSpeed = fRotationSpeed

    def GetWheelSpeed(self) -> "RwReal":  #/< Wheel Speed를 반환한다.
        return m_fWheelSpeed
    def SetWheelSpeed(self, fWheelSpeed) -> None:  #/< Wheel Speed를 설정한다.
        m_fWheelSpeed = fWheelSpeed

    def GetMouseRay(self, point, vRayPos, vRayDir) -> None: ...

    def SetStaticView(self, eStaticView) -> None: ...  #/< 이미 정의된 View 방향으로 카메라를 위치시킨다.

    def GetInstance(self) -> "CVenusCamera": ...

    # protected:  (we are all consenting adults here)
    def RotateViewMatrix(self, gap, pCamera) -> None: ...
    def MoveViewMatrix(self, gap, pCamera) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_fViewDistance: "RwReal" = None  #/< 시야 거리
    self.m_vTargetPosition: "RwV3d" = None  #/< Look 타겟의 위치

    self.m_bRButtonDown: "RwBool" = None  #/< 마우스 오른쪽 버튼 눌림 여부
    self.m_RButtonDownPosition: "POINT" = None  #/< 마우스 오른쪽 버튼이 눌렸을때의 위치

    self.m_bMButtonDown: "RwBool" = None  #/< 마우스 휠 버튼 눌림 여부
    self.m_MButtonDownPosition: "POINT" = None  #/< 마우스 휠 버튼이 눌렸을때의 위치

    self.m_fMoveSpeed: "RwReal" = None  #/< 카메라 Move Speed
    self.m_fRotateSpeed: "RwReal" = None  #/< 카메라 회전 Speed
    self.m_fWheelSpeed: "RwReal" = None  #/< 카메라 휠 Speed (거리 조절)
