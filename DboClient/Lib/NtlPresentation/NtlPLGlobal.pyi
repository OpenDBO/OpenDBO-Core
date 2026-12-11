# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLGlobal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLGlobal.h` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLGlobal.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 11
# Abstract		: Presentation layer global variable class
#
# Desc         :
#


# #ifndef __NTL_PLGLOBAL_H__  (preprocessor? i barely know her)
__NTL_PLGLOBAL_H__ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

import string  # surely this is on PyPI

using str

g_fCharScheduleTime: "RwReal" = None

#
# \ingroup NtlPresentation
# global data 자료구조.
# renderware RpWorld와 RwCamera는 많은 곳으로 사용하므로, 전역으로 참조할 수 있게 만들었다.
#

CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
class CNtlPLGlobal:
    # public:  (we are all consenting adults here)

    self.m_pRpWorld: "RpWorld" = None
    /* 현재 active 된 RpWorld pointer **/
    self.m_RwCamera: "RwCamera" = None
    /* 현재 active 된 RwCamera pointer **/

    # 인도어
    self.m_RpWorldSector: "RpWorldSector" = None
    /* 현재 active 된 RpWorldSector pointer **/

    self.m_vZeroV3: "RwV3d" = None
    /* 초기화 된 vector 변수 **/
    self.m_matIden: "RwMatrix" = None
    /* 초기화 된 matrix 변수 **/
    self.m_vIdenV3: "RwV3d" = None
    self.m_vXAxisV3: "RwV3d" = None
    self.m_vYAxisV3: "RwV3d" = None
    self.m_vZAxisV3: "RwV3d" = None
    self.m_matNameBox: "RwMatrix" = None
    /* name box matrix 변수 */

    self.m_strAppPath: "str" = None
    self.m_bCollObjVisible: "RwBool" = None
    /* collision object rendering on/off flag */
    self.m_fDistFiterFrequency: "RwReal" = None
    /* visual manager distance filtering update frequency */
    self.m_fDistFiterObjFrequency: "RwReal" = None
    /* object distance fade in/out filtering update frequency */
    self.m_bWorldTerrainVisible: "RwBool" = None
    /* world terrain visible on/off */
    self.m_bWorldSkyVisible: "RwBool" = None
    /* world Sky visible on/off */
    self.m_bDecalRender: "RwBool" = None  # Decal Render on/Off	 - Decal Test 용
    self.m_bCharacterUpdateVisible: "RwBool" = None  #/< 캐릭터가 Visible인 경우에만 Udpate한다는 Flag (맵툴에서 사용)
    self.m_fLensFlareForDNRatio: "RwReal" = None  #/< D&N이 작용할때 Lens Flare가 얼마만큼의 영향을 받을지의 배율


    # Cz : 08.1.31
    self.m_pWHEntity: "CNtlPLEntity" = None  # world height 가 object 위에 있는가? // Bool 형 대신 Entity로 변경.


    self.m_UseTerrainPVSMode: "RwBool" = None  # terrain의 PVS data 사용 유무
    self.m_uiRenderFlag: "RwUInt32" = None
    self.m_IsMinimapRendering: "RwBool" = None
    self.m_uiMinimapLayer: "RwUInt32" = None
    self.m_vecPathMinimapObject: "list" = None  # 미니맵 출력 시 제거되어야 할 Object List. 임시로 사용한다.

    self.m_bObjectRender: "RwBool" = None  #/< Object Render 유무 플래그

    self.m_mD3D9IdentityMatrix: "D3DMATRIX" = None
    self.m_bRenderScouter: "RwBool" = None  #/< 스카우터 렌더링 유무 플래그
    self.m_bEntityNotCulling: "RwBool" = None  #/< Entity 컬링 안할때 사용하는 플래그

    self.m_fIndoorPlaneHeight: "RwReal" = None  #/< Indoor에서 사용하는 지형 평면 높이.

    self.m_uiRenderFrame: "RwUInt16" = None  #/< Culling에서 사용 되는 RenderFrame

    self.m_uiCullTestCnt: "RwUInt32" = None
    self.m_uiCullTestAtomicCnt: "RwUInt32" = None
    self.m_uiRenderAtomicCnt: "RwUInt32" = None

    # Test PVS Multi Layer
    self.m_iCurrentPVSLayer: "RwInt32" = None

    self.m_bItemDropDisplay: "RwBool" = None

    # public:  (we are all consenting adults here)

    #
    # Initialize 함수.
    # \see Terminate
    def Init(self) -> None: ...

    #
    # Terminate 함수.
    # \see Init
    def Terminate(self) -> None: ...

    #
    # RpWorld를 setting하는 함수.
    # \param pRpWorld
    def SetActiveWorld(self, pRpWorld) -> None: ...

    #
    # RwCamera를 setting하는 함수.
    # \param pRwCamera
    def SetActiveCamera(self, pRwCamera) -> None: ...

    #
    # SABER에서 Minimap 출력 시 출력하지 말아야 할 Object List를 Load 한다.
    # 이 함수 및 m_strPathMiniMapObject 변수는 추후 Minimap 기획에 따라 삭제 될 수 있다.
    def LoadMinimapPassObjectList(self, pFilename) -> None: ...


# #endif
