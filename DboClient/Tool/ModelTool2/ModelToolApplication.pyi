# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ModelToolApplication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/ModelToolApplication.h` (233 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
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
from MTPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLDecal import *  # noqa: F403 (it is fine)
from NtlDecalManager import *  # noqa: F403 (it is fine)

from NtlPostEffectCamera import *  # noqa: F403 (it is fine)
from ToolCamera import *  # noqa: F403 (it is fine)

from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLCharacterParser import *  # noqa: F403 (it is fine)


from NtlAtomic import *  # noqa: F403 (it is fine)
from ntlworldplugin import *  # noqa: F403 (it is fine)

from MTCharacter import *  # noqa: F403 (it is fine)
from MTObject import *  # noqa: F403 (it is fine)
from MTItem import *  # noqa: F403 (it is fine)
from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)
from NtlPLDummyWorld import *  # noqa: F403 (it is fine)
from NtlPLCameraRenderTexture import *  # noqa: F403 (it is fine)

from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from MTItemPool import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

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
    # public:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...  #/< 생성된 객체들을 파괴한다.
    def Update(self, fTime, fElapsedTime) -> "RwBool": ...  #/< Update Method
    def OnIdle(self) -> "RwBool":  #/< Idle Update
        return CNtlApplication.Update()
    def Resize(self, iWidth, iHeight, zBuffer) -> "RwBool": ...  #/< 화면 크기를 조절할때 호출된다.

    # Path 관련
    def GetWorkDir(self) -> "char":  #/< 현재 파일의 경로를 반환한다.
        return m_chCurrentPath
    def GetTexturePath(self) -> "char": ...  #/< Texture Path를 반환한다.

    #/ 싱글톤 호출 함수
    def GetInstance(self) -> "CModelToolApplication":
        return m_pInstance
    def GetCharcter(self) -> "CMTCharacter":  #/< 캐릭터 객체를 반환한다.
        return m_pCharacter

    # 플래그 관련
    def SetWorldView(self, bView) -> None: ...  #/< 지형 표현 유무를 선택한다.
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

    def SetBBoxView(self, bView) -> None:  #/< 캐릭터의 BBox 표현 유무를 선택한다.
        m_bViewBBox = bView
    def GetBBoxView(self) -> "BOOL":  #/< 캐릭터의 BBox 표현 유무를 반환한다.
        return m_bViewBBox

    def SetToonView(self, bView) -> None: ...  #/< Toon 적용의 유무를 설정한다.
    def GetToonView(self) -> "BOOL":  #/< Toon 적용 유무를 반환한다.
        return m_bViewToon

    def SetHitEffect(self, bView) -> None:  #/< Hit Effect 표시유무를 설정한다.
        m_bHitEffect = bView
    def GetHitEffect(self) -> "BOOL":  #/< Hit Effect 표시유무를 반환한다.
        return m_bHitEffect

    def SetObjectCollisionMesh(self, bView) -> None:  #/< Object의 Collision Mesh의 표시 유무를 설정한다.
        CNtlPLGlobal.m_bCollObjVisible = bView
    def GetObjectCollisionMesh(self) -> "RwBool":  #/< Objcec의 Collision Mesh의 표시 유무를 반환한다.
        return CNtlPLGlobal.m_bCollObjVisible

    def SetEnableGlowFilter(self, bEnable) -> None: ...  #/< Glow Filter 적용유무를 설정한다
    def GetEnableGlowFilter(self) -> "RwBool": ...  #/< Glow Filter 적용유무를 반환한다.

    def SetEnableBlurFilter(self, bEnable) -> None: ...  #/< Blur Filter 적용 유무를 설정한다.
    def GetEnableBlurFilter(self) -> "RwBool": ...  #/< Blur Filter 적용 유무를 반환한다.

    def SetEnableFrameFix(self, bEnable) -> None: ...  #/< Frame을 30프레임으로 고정시킨다.
    def GetEnableFrameFix(self) -> "RwBool": ...  #/< Frame Fix 유무

    def SetEnableCameraDistAlpha(self, bEnable) -> None:
        m_bEnableCameraDistAlpha = bEnable
    def GetEnableCameraDistAlpha(self) -> "RwBool":
        return m_bEnableCameraDistAlpha

    def SetCameraShakeDisable(self, bDisable) -> None:
        m_bCameraShakeDisable = bDisable
    def GetCameraShakeDisable(self) -> "RwBool":
        return m_bCameraShakeDisable

    def SetItemGrade(self, eGrade) -> None: ...  #/< 현재 화면에 나타나거나, 캐릭터에 설정된 Item에 Grade Effect를 부착한다.

    # 데이터 설정 관련
    def SetEditChar(self, pCharacter) -> None: ...  #/< 현재 화면에 보이는 캐릭터를 설정한다.
    def GetEditChar(self) -> "CMTCharacter":  #/< 현재 화면에 보이는 캐릭터를 반환한다.
        return m_pCharacter

    def SetEditObject(self, pObject) -> None: ...  #/< 현재 화면에 나타날 오브젝트를 설정한다.
    def GetEditObject(self) -> "CMTObject":  #/< 현재 화면에 나타나는 오브젝트를 반환한다.
        return m_pObject

    def SetEditItem(self, pItem) -> None: ...  #/< 현재 사용중인 아이템 객체를 설정한다.

    #/ where the models stand: the ground of the world at the origin (52 in the character select world)
    def GetStagePos(self) -> "RwV3d":
        return m_vStagePos
    def ToStage(self, vPos) -> "RwV3d": ...  #/< a position given from the foot of the models
    def GetStageMatrix(self, vOffset) -> "RwMatrix": ...  #/< turned and placed like the models, at that offset from their foot
    def GetStageAngle(self) -> "RwReal":
        return m_fStageAngle

    #/ outline of the shown character from the toolbar, kept for the characters opened after
    def SetToonInk(self, fThickness, color) -> None: ...
    def GetEditItem(self) -> "CMTItem":  #/< 현재 사용중인 아이템 객체를 반환한다.
        return m_pItem

    # 현재 툴의 상태 관련
    def SetAppMode(self, eMode) -> None:
        m_ePrevAppMode = m_eAppMode
        m_eAppMode = eMode
    def GetAppMode(self) -> "EModelToolMode":
        return m_eAppMode
    def GetAppPrevMode(self) -> "EModelToolMode":
        return m_ePrevAppMode
    def IsNotChangeMode(self) -> "RwBool":
        return m_eAppMode == m_ePrevAppMode
    def SetDataChanged(self) -> None: ...  #/< 데이터가 변경되었을때 호출한다.

    # 카메라 View 모드 관련
    def GetCamera(self) -> "CNtlGameCamera":
        return m_pCamera
    def UpdateCameraDistance(self, pMTClump) -> None: ...  #/< Model의 크기에 맞게 Camera 거리를 조절한다.
    def UpdateFaceCamera(self, vPos, vLookAt) -> None: ...  #/< Face 카메라의 위치를 갱신한다.

    # 바이너리 컨버팅 관련
    def GetPropertyContainer(self) -> "CMTPropertyContainer":  #/< 프로퍼티 컨테이너를 반환한다.
        return &m_PropContainer

    def WndProc(self, window, message, wParam, lParam) -> "LRESULT": ...  #/< 윈도우 프로시져 함수

    # protected:  (we are all consenting adults here)
    def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool": ...  #/< 엔진이 시동된후에 SubSystem들을 생성한다.
    def SetTexturePath(self) -> None: ...  #/< TexturePath를 설정한다.
    def AttachPlugin(self) -> "RwBool": ...  #/< 필요한 PlugIn들을 Attach 한다.
    def CreateWorld(self) -> "RwBool": ...  #/< 배경으로 쓰일 지형을 만든다.
    def UpdateStageHeight(self, fHeight) -> None: ...  #/< puts the models and the camera on the ground of the world
    def DisplayInfo(self) -> None: ...  #/< View 정보를 표시한다.

    def MouseDownHandler(self, uiMouseData) -> "int": ...
    def MouseUpHandler(self, uiMouseData) -> "int": ...
    def MouseMoveHandler(self, uiMouseData) -> "int": ...

    def SetErrorReport(self) -> None: ...  #/< Error Report 정보를 설정한다.

    # protected:  (we are all consenting adults here)
    self.m_pCamera: "CNtlGameCamera" = None  #/< Viewer에 사용될 Camera
    self.m_pCharset: "RtCharset" = None

    self.m_BackgroundColor: "RwRGBA" = None  #/< Viewer의 Background Color
    self.m_ForegorundColor: "RwRGBA" = None  #/< Viewer의 Foreground Color

    self.m_pVisualManager: "CNtlPLVisualManager" = None  #/< Visual Manager
    self.m_pPLEventHandler: "CNtlPLEventHandler" = None

    self.m_pLtAmbient: "RpLight" = None  #/< Ambient Light
    self.m_pLtDirectional: "RpLight" = None  #/< Directional Light

    self.m_PropContainer: "CMTPropertyContainer" = None  #/< 프로퍼티 Container 싱글톤 객체
    self.m_ResoureManager: "CNtlPLResourceManager" = None  #/< Resource Manager 싱글톤 객체

    self.m_pCharacter: "CMTCharacter" = None  #/< 캐릭터 객체
    self.m_pObject: "CMTObject" = None  #/< 화면에 나타날 오브젝트 객체
    self.m_pItem: "CMTItem" = None  #/< 현재 사용중인 Item객체

    # ItemPool
    self.m_pItemPool: "CMTItemPool" = None  #/< Item Pool

    self.m_chCurrentPath = [None] * 256  # was char[256]  #/< 현재 디렉토리를 저장할 변수
    self.m_strTexturePath = [None] * 1024  # was RwChar[1024]  #/< Texture Folders Path

    self.m_dwPrevLMouseDownTime: "DWORD" = None
    self.m_dwPrevRMouseDownTime: "DWORD" = None

    self.m_pWorldEntity: "CNtlPLWorldEntity" = None  #/< World Entity 객체
    self.m_vStagePos: "RwV3d" = None  #/< foot of the models, on the ground of the world
    self.m_fStageAngle: "RwReal" = None  #/< the way the models face
    self.m_fInkThickness: "RwReal" = None  #/< toon outline set in the toolbar
    self.m_clrInk: "RwRGBA" = None
    self.m_bInkChanged: "RwBool" = None  #/< the toolbar changed it: the characters opened get it too

    # View 관련 Flag
    self.m_bViewWorld: "RwBool" = None  #/< 지형 렌더링 유무
    self.m_bViewWire: "RwBool" = None  #/< WireFrame 표현 유무
    self.m_bViewHierarchy: "RwBool" = None  #/< Hierarchy 표현 유무
    self.m_bViewBBox: "RwBool" = None  #/< 캐릭터의 BBox의 표현 유무
    self.m_bViewToon: "RwBool" = None  #/< Toon 적용 유무
    self.m_bHitEffect: "RwBool" = None  #/< HitEffect 적용 유무
    self.m_bFrameFix: "RwBool" = None  #/< Frame Fix 유무 (30프레임으로 고정 시킨다.)
    self.m_bEnableCameraDistAlpha: "RwBool" = None  #/< 카메라 거리에 따른 알파 처리 적용 유무 플래그
    self.m_bCameraShakeDisable: "RwBool" = None  #/< 카메라 셰이크때 모델툴 뷰로 Shake 하는지 플래그

    # 메모리 내역 관련
    self.m_lpDD: "LPDIRECTDRAW7" = None  #/< 메모리를 표시하기 위한 DirectX7 객체

    self.m_eAppMode: "EModelToolMode" = None  #/< 현재 모델툴의 상태 플래그
    self.m_ePrevAppMode: "EModelToolMode" = None  #/< 모델툴의 이전 상태 플래그

    # Input 관련
    self.m_handleMouseMove: "INPUT_HANDLE" = None
    self.m_vOldMousePos: "RwV2d" = None

    # Face Camera
    self.m_faceCamera: "CNtlPLCameraRenderTexture" = None  #/< Face Camera 객체
    self.m_v2FaceCameraPos: "RwV2d" = None  #/< Face Camera Pos
    self.m_v2FaceCameraSize: "RwV2d" = None  #/< Face Camera Size


# #endif
