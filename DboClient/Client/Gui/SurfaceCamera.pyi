# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SurfaceCamera.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SurfaceCamera.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: SurfaceCamera.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 1. 21
# Abstract		:
#
# Desc			: SurfaceGui용 Render texture camera
# pragma once: Python only imports a module once, so this is now a feature

from SurfaceGui import *  # noqa: F403 (it is fine)

class CSurfaceCamera:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, camera):
        pass
    def __del__(self): ...

    def Create(self, iWidth, iHeight) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def CameraBeginUpdate(self) -> "RwBool": ...  #/< t : 카메라 텍스처에 랜더링할 준비가 되었다
    def CameraEndUpdate(self) -> "VOID": ...

    def CreateTexture(self) -> "VOID": ...  #/< gui::CTexture를 생성한다
    def GetTexture(self) -> "gui.CTexture": ...

    # protected:  (we are all consenting adults here)
    self.m_pCamera: "RwCamera" = None  #/< Raster camera
    self.m_pRenderTexture: "RwTexture" = None  #/< Render target texture

    self.m_GUITexture: "gui.CTexture" = None  #/< Dbo Texture
