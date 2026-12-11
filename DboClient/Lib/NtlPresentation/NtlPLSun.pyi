# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSun.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSun.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

#
#
# File			: NtlPLSun
# Author		: Agebreak
# Copyright	: (주)NTL
# Date			: 2007. 4. 12
# Abstract		: Presentation layer Sun & Moon entity class
#
# Desc         : 태양과 달을 표현하기 위한 Entity. 빌보드 평면이며, 카메라의 거리를 계속 유지하며 움직인다.
#

from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLLensFlare import *  # noqa: F403 (it is fine)


class eSKY_FLOATING_BILLBOARD_TYPE(IntEnum):
    eSFBT_SUN = 1
    eSFBT_PLANET = auto()


@dataclass  # was a struct
class SPLSunCreateParam(SPLEntityCreateParam):
    self.strTexture: "str" = None  #/< 적용할 Texture 이름
    self.bAttachLensFlare: "RwBool" = None  #/< LensFlare 적용 유무
    self.Scale: "RwReal" = None


class CNtlPLSun(CNtlPLAttach):
    # public:  (we are all consenting adults here)
    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParam=None) -> "RwBool": ...
    def SetProperty(self, pData) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...


    def SetPosition(self, pPos) -> None: ...
    def SetColor(self, color) -> None: ...
    def SetScale(self, fScale) -> None: ...
    def SetMatrix(self, matWorld) -> None: ...
    def SetTexture(self, pTexture) -> None: ...
    def GetVisibility(self) -> "RwBool": ...
    def SetVisibility(self, bVisible) -> None: ...

    def SetFadeEffect(self, bFadeIn, fTime=1.0) -> None: ...  #/< Fade 효과를 적용한다. True면 나타나고, False면 사라진다. time은 걸리는 시간
    def SetFadeEffect(self, colorFade, fTime=1.0) -> None: ...  #/< Fade 효과를 적용한다. time에 걸쳐 fadeColor로 변환된다.

    def ReFreshLensFlareData(self) -> None: ...  #/< LensFlare Test를 위한 Refresh 함수

    # protected:  (we are all consenting adults here)
    def CreateVertexBuffer(self) -> None: ...
    def UpdateFadeColor(self, fElapsedTime) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pIm3dBuffer: "RwIm3DVertex" = None
    self.m_vPos: "RwV3d" = None
    self.m_fScale: "RwReal" = None
    self.m_pTexture: "RwTexture" = None
    self.m_matWorld: "RwMatrix" = None
    self.m_color: "RwRGBA" = None

    self.m_bVisible: "RwBool" = None  #/< Sun은 구름과 SkyBox 사이에 Render 되므로 Entity Visible을 사용하면 안된다.

    # Fade용
    self.m_bFading: "RwBool" = None  #/< Fade 중인지 유무 플래그
    self.m_FadeColor: "RwRGBA" = None
    self.m_OriginColor: "RwRGBA" = None
    self.m_fFadeTime: "RwReal" = None
    self.m_fFadingTime: "RwReal" = None

    # LensFlare 객체
    self.m_pLensFlare: "CNtlPLLensFlare" = None
