# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCameraRenderTexture.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCameraRenderTexture.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLCameraRenderTexture.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2006. 8. 19.
# Abstract		: NtlPLCameraRenderTexture
#
# Desc         :
#

#
# \ingroup NtlPresentation
# RenderWare의 RenderToTexture 기능을 Wrapping 한 Class 이다.
# Texture를 생성해서 사용을 하므로 사용하는쪽에서는 Texture를 받아서 Rendering
# 을 하면 된다.
# CameraRenderTexture를 각,각 생성시 Camera의 ZBuffer를 계속 생성을 하기 때문에
# ZBuffer용 Memory가 좀더 사용이 될거 같다.

# #ifndef __NTL_CAMERA_RENDER_TEXTURE_  (preprocessor? i barely know her)
__NTL_CAMERA_RENDER_TEXTURE_ = True

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)

##define RENDER_TEXTURE_ASPECTRATIO (4.0f/3.0f)

class CNtlPLCameraRenderTexture:
    # protected:  (we are all consenting adults here)
    self.m_pCamera: "RwCamera" = None  #/< RenderToTexture용 Camera
    self.m_pRenderTexture: "RwTexture" = None  #/< RenderToTexture용 Texture
    self.m_IsCamInWorld: "RwBool" = None

    # protected:  (we are all consenting adults here)
    def SetCalcFov(self, fFov, nWidth, nHeight) -> None: ...

    # public:  (we are all consenting adults here)
    def __init__(self, NULL):
        pass
    def __del__(self):
        pass

    def Create(self, nTexWidth, nTexHeight, nRealWidth, nRealHeight, fFov=45., IsCamInWorld=False) -> None: ...

    def SetNear(self, _Near) -> None: ...
    def SetFar(self, _Far) -> None: ...
    def GetCamera(self) -> "RwCamera":
        return m_pCamera
    #/< Texture Size와는 별도로 찍는 영역이 있는 경우는?
    def Destroy(self) -> None: ...

    def RenderTexture(self) -> None: ...  # Render NTL World
    def RenderTexture(self, pEntity) -> None: ...  #/< Entity를 Texture에 Rendering을 한다.
    def RenderTexture(self, listEntity) -> None: ...
    #/< Texture에 Rendering을 하는 Timing을 어떻게 할 것인가?
    #/< Ui를 Update를 할 때 Rendering을 할 경우 문제는 없긴 하다.

    def Render(self, pRenderTarget, fPos, fSize) -> None: ...  #/< Test용 m_pRenderTexture를 Rendering

    def GetTexture(self) -> "RwTexture":  #/< Texture Return(Reference 관리를 할까 고민중)
        NTL_ASSERTE(m_pRenderTexture)
        return m_pRenderTexture
    def SetCameraPosition(self, pCameraPos, pLookAt) -> None: ...  #/< Camera Transform

# #endif
