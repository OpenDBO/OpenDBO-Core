# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusFramework.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusFramework.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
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

from d3d9types import *  # noqa: F403 (it is fine)
from NtlApplication import *  # noqa: F403 (it is fine)

from rpworld import *  # noqa: F403 (it is fine)
from rtcharse import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLEventHandler import *  # noqa: F403 (it is fine)
from NtlPlSun import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)

from ..ntllightingcontroller import *  # noqa: F403 (it is fine)

#
# \ingroup Venus
# \brief Venus의 Main FrameWork
# \date 2006-07-31
# \author agebreak
class CVenusFramework(CNtlApplication):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...
    def Update(self, fTime, fElapsedTime) -> "RwBool": ...
    def OnIdle(self) -> None:
        CNtlApplication.Update()

    def SetSelectRectangle(self, OldPoint, CurPoint) -> None: ...  #/< 선택영역 사각형을 설정한다.
    def CreateEffectClump(self, strPathName) -> None: ...  #/< Effect Clump를 생성한다.

    def UpdateAmbient(self) -> None: ...  #/< Ambient Light를 업데이트한다.
    def UpdateMainLight(self) -> None: ...  #/< Main Light를 업데이트한다.
    def CreateMainLight(self) -> "RpLight": ...  #/< Main Light를 생성한다.

    def ShowTerrain(self, bShow) -> None: ...  #/< 지형 표시 유무를 설정한다.
    def ShowObject(self, bShow) -> None: ...  #/< Decal Test를 위한 Object 표시 유무를 설정한다.

    #/ Get/Set Method
    def GetSelectMode(self) -> "RwBool":  #/< Select Mode를 설정한다,.
        return m_bSelectMode
    def SetSelectMode(self, bSelectMode) -> None:  #/< Select Mode를 반환한다.
        m_bSelectMode = bSelectMode

    def GetBackGroundColor(self) -> "RwRGBA":  #/< Background Color를 반환한다.
        return m_BackgroundColor
    def SetBackGroundColor(self, color) -> None:  #/< BackGround Color를 설정한다.
        m_BackgroundColor = color

    def SetFrameFix(self, bEnable) -> None:  #/< Frame Fix 유무를 선택한다. (현재는 30 fps로 고정한다.)
        m_bFrameFix = bEnable
    def GetFrameFix(self) -> "RwBool":  #/< Frame Fix 유무를 반환한다.
        return m_bFrameFix

    def CreateWorld(self) -> "RwBool": ...  #/< VENUS에서 사용할 World를 생성한다.

    def GetInstance(self) -> "CVenusFramework": ...

    def GetWorldEntity(self) -> "CNtlPLWorldEntity":
        return m_pWorldEntity

    # protected:  (we are all consenting adults here)
    def AttachPlugin(self) -> "RwBool": ...  #/< Plugin들을 Attach 한다.
    def CreateSubSystem(self, iWidth, iHeight, bZBuffer) -> "RwBool": ...  #/< SubSystem을 생성한다.

    def LoadDummyClump(self, strFileName, v, s) -> "RpClump": ...  #/< Dummy Clump를 생성한다.

    def SetPauseVertex(self) -> None: ...  #/< Pause시 나타나는 화면 테두리 버텍스를 설정한다.
    def DisplayInfo(self) -> None: ...

    def RenderSelectRectangle(self) -> None: ...  #/< 선택 영역을 화면에 렌더링 한다.
    def AutoTempFileSave(self) -> None: ...  #/< 임시 파일을 자동으로 저장한다.
    def SetErrorReport(self) -> None: ...  #/< BugTrap을 이용한 에러 리포트 설정을 한다.
    def VENUS_PLInit(self) -> "RwBool": ...  #/< API_PLInit의 내용을 Venus에 맞게 수정했다.
    def VENUS_PLTerminate(self) -> None: ...  #/< API_PLTerminate의 내용을 Venus에 맞게 수정했다.

    # protected:  (we are all consenting adults here)
    self.m_pCharset: "RtCharset" = None  #/< Display 정보를 표시하기 위한 객체
    self.m_pWorld: "RpWorld" = None  #/< World 객체
    self.m_pWorldEntity: "CNtlPLWorldEntity" = None  #/< World Entity 객체
    self.m_pAmbientLight: "RpLight" = None  #/< Ambient Light 객체
    self.m_pMainLight: "RpLight" = None  #/< Main Light 객체

    self.m_pEffectClump: "RpClump" = None  #/< Effect Clump
    self.m_pDecalTestObject: "CNtlPLEntity" = None  #/< Decal Test용 Object 객체

    self.m_BackgroundColor: "RwRGBA" = None  #/< BackGround Color
    self.m_ForegroundColor: "RwRGBA" = None  #/< ForeGround Color

    self.m_bSelectMode: "RwBool" = None  #/< 선택 Mode Flag
    self.m_pPLEventHandler: "CNtlPLEventHandler" = None

    # 선택 사각형 버텍스
    class RECTANGLE_VERTEX(IntEnum):
        RECTANGLE_VERTEX_COUNT = 5
    self.m_RectangleVertex = [None] * RECTANGLE_VERTEX_COUNT  # was RwIm2DVertex[RECTANGLE_VERTEX_COUNT]  #/< Select 사각형 버텍스

    self.m_LightningController: "CNtlLightingController" = None  #/< 번개 관리자.

    self.m_PauseVertex = [None] * 16  # was RwIm2DVertex[16]  #/< Pause 버텍스

    self.m_fAutoSaveTime: "RwReal" = None  #/< Auto Save될 Time 값

    self.m_bFrameFix: "RwBool" = None  #/< FrameFix 유무를 선택한다.
    self.m_fTimeFrameFix: "RwReal" = None  #/< FrameFix시 사용할 Time값을 저장하고 있는 변수
    self.m_pToonData: "SToonData" = None  #/< 툰이 적용된 메시를 위한 툰 정보

    # public:  (we are all consenting adults here)
    self.m_pSun: "CNtlPLSun" = None  #/< LensFlare Test를 위한 객체
