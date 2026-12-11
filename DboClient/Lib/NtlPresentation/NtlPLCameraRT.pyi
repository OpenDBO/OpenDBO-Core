# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCameraRT.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCameraRT.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlPLCameraRT.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 3. 7
# Abstract		:
#
# Desc			: Camera render texture 생성 순서
# 1. CameraBeginUpdate()의 true 면 Rendering
# 2. CameraEndUpdate() 호출
# 3. GetTexture() 로 텍스처 반환
# 주의 ) CameraBeginUpdate()에 매번 새로운 Framde buffer를 할당한다. 따라서
# CameraBeginUpdate()로 텍스처를 생성하고 반드시 GetTexture()로 텍스처를
# 얻어와서 텍스처를 해주어야 한다.
# pragma once: Python only imports a module once, so this is now a feature

class CNtlPLCameraRT:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, camera):
        pass
    def __del__(self): ...

    def Create(self, iWidth, iHeigth) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def CameraBeginUpdate(self) -> "RwBool": ...  #/< t : 카메라 텍스처에 랜더링할 준비가 되었다
    def CameraEndUpdate(self) -> "VOID": ...

    def GetTexture(self) -> "RwTexture": ...

    # protected:  (we are all consenting adults here)
    self.m_pCamera: "RwCamera" = None  #/< Raster camera
    self.m_pRenderTexture: "RwTexture" = None  #/< Render target texture

    RwInt32 m_iWidth, m_iHeigth
