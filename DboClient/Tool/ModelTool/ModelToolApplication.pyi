# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/ModelToolApplication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/ModelToolApplication.h` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _MODEL_TOOL_APPLICATION_  (preprocessor? i barely know her)
_MODEL_TOOL_APPLICATION_ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rphanim  # surely this is on PyPI
import rptoon  # surely this is on PyPI
import rpskin  # surely this is on PyPI
import rpusrdat  # surely this is on PyPI
import rpid  # surely this is on PyPI
import ddraw  # surely this is on PyPI

from Resource import *  # noqa: F403 (it is fine)
from MiniDump import *  # noqa: F403 (it is fine)
from NtlApplication import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)

from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)

from NtlPostEffectCamera import *  # noqa: F403 (it is fine)
from ToolCamera import *  # noqa: F403 (it is fine)

from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLCharacterParser import *  # noqa: F403 (it is fine)


from NtlAtomic import *  # noqa: F403 (it is fine)
from ntlworldplugin import *  # noqa: F403 (it is fine)

from RpClump import *  # noqa: F403 (it is fine)
from MTCharacter import *  # noqa: F403 (it is fine)
from NtlToonMaterial import *  # noqa: F403 (it is fine)

from NtlPLResourceManager import *  # noqa: F403 (it is fine)


GET_KEY_REPEAT = lambda lParam: (lParam & 0x0000ffff)

# !
# \brief
# Model Tool의 App 클래스
#
# NtlApplication 클래스에서 상속받아서 Render Ware의 Application Class가 된다.
#
# \remarks
# Write remarks for CModelToolApplication here.
#
# \see
# CNtlApplication
class CModelToolApplication(CNtlApplication):
    class EModelToolMode(IntEnum):
        MODE_CLUMP = auto()
        MODE_PC = auto()
        MODE_MOB = auto()
        MODE_ITEM = auto()
        MODE_OBJECT = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...  #/< 생성된 객체들을 파괴한다.
    def Update(self, fTime, fElapsedTime) -> "RwBool": ...  #/< Update Method
    def OnIdle(self) -> "RwBool":  #/< Idle Update
        return CNtlApplication.Update()
    def Resize(self, iWidth, iHeight, zBuffer) -> "RwBool": ...  #/< 화면 크기를 조절할때 호출된다.

    def LoadClump(self, filename) -> "RwBool": ...  #/< Clump 파일을 Loading한다.
    def GetWorkDir(self) -> "char":  #/< 현재 파일의 경로를 반환한다.
        return m_chCurrentPath

    #/ 싱글톤 호출 함수
    def GetInstance(self) -> "CModelToolApplication":
        return m_pInstance
    def GetCharcter(self) -> "CMTCharacter":  #/< 캐릭터 객체를 반환한다.
        return m_pCharacter

    # 플래그 관련
    def SetWorldView(self, bView) -> None:  #/< 지형 표현 유무를 선택한다.
        m_bViewWorld = bView
    def GetWorldView(self) -> "BOOL":  #/< 지형 표현 유무를 반환한다.
        return m_bViewWorld

    def SetWireView(self, bView) -> None:  #/< Wireframe 표현 유무를 선택한다.
        m_bViewWire = bView
    def GetWireView(self) -> "BOOL":  #/< Wireframe 표현 유무를 반환한다.
        return m_bViewWire

    def SetHierarchyView(self, bView) -> None:  #/< Hierarchy 표현 유무를 선택한다.
        m_bViewHierarchy = bView
    def GetHierarchyView(self) -> "BOOL":  #/< Hierarchy 표현 유무를 반환한다.
        return m_bViewHierarchy

    def SetEditChar(self, pCharacter) -> None:
        m_pAnimEditChar = pCharacter

    # 현재 툴의 상태 관련
    def SetAppMode(self, eMode) -> None:
        m_eAppMode = eMode
    def GetAppMode(self) -> "EModelToolMode":
        return m_eAppMode

    def WndProc(self, window, message, wParam, lParam) -> "LRESULT": ...  #/< 윈도우 프로시져 함수

    # protected:  (we are all consenting adults here)
    def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool": ...  #/< 엔진이 시동된후에 SubSystem들을 생성한다.
    def AttachPlugin(self) -> "RwBool": ...  #/< 필요한 PlugIn들을 Attach 한다.
    def CreateWorld(self) -> "RwBool": ...  #/< 배경으로 쓰일 지형을 만든다.
    def DisplayInfo(self) -> None: ...  #/< View 정보를 표시한다.
    def DisplayHitTime(self) -> None: ...  #/< Hit Time을 화면에 표시한다

    # protected:  (we are all consenting adults here)
    self.m_pCamera: "CNtlGameCamera" = None  #/< Viewer에 사용될 Camera
    self.m_pCharset: "RtCharset" = None
    self.m_pCharsetHitTime: "RtCharset" = None  #/< HitTime 표시용 CharSet
    self.m_BackgroundColor: "RwRGBA" = None  #/< Viewer의 Background Color
    self.m_ForegorundColor: "RwRGBA" = None  #/< Viewer의 Foreground Color

    self.m_pVisualManager: "CNtlPLVisualManager" = None  #/< Visual Manager (?)

    self.m_pWorld: "RpWorld" = None  #/< World 객체
    self.m_pLtAmbient: "RpLight" = None  #/< Ambient Light
    self.m_pLtDirectional: "RpLight" = None  #/< Directional Light

    self.m_PropContainer: "CNtlPLPropertyContainer" = None  #/< 프로퍼티 Container 싱글톤 객체
    self.m_ResoureManager: "CNtlPLResourceManager" = None  #/< Resource Manager 싱글톤 객체


    self.m_pCharacter: "CMTCharacter" = None  #/< 캐릭터 객체
    self.m_pAnimEditChar: "CMTCharacter" = None  #/< Anim Edit를 위한 Char 인스턴스

    self.m_chCurrentPath = [None] * 256  # was char[256]  #/< 현재 디렉토리를 저장할 변수

    self.m_dwPrevLMouseDownTime: "DWORD" = None
    self.m_dwPrevRMouseDownTime: "DWORD" = None

    self.m_pResWorld: "CNtlPLResource" = None  #/< 지형 리소스
    self.m_pResSky: "CNtlPLResource" = None  #/< 하늘 리소스

    # View 관련 Flag
    self.m_bViewWorld: "RwBool" = None  #/< 지형 렌더링 유무
    self.m_bViewWire: "RwBool" = None  #/< WireFrame 표현 유무
    self.m_bViewHierarchy: "RwBool" = None  #/< Hierarchy 표현 유무

    # 메모리 내역 관련
    self.m_lpDD: "LPDIRECTDRAW7" = None  #/< 메모리를 표시하기 위한 DirectX7 객체

    self.m_eAppMode: "EModelToolMode" = None  #/< 현재 모델툴의 상태 플래그



# #endif
