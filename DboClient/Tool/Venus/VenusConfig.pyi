# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusConfig.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusConfig.h` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusConfig.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI

import d3dx9  # surely this is on PyPI
from rwcore import *  # noqa: F403 (it is fine)

class EDIT_LAYER(IntEnum):
    EDIT_LAYER_EFFECT_EDIT = 0x00
    EDIT_LAYER_TEXTURE = auto()
    EDIT_LAYER_MESH = auto()
    EDIT_LAYER_PATH = auto()
    EDIT_LAYER_EVENT = auto()

    EDIT_LAYER_MAX_COUNT = auto()

DATA_VERSION = 0x00000000

#
# \ingroup Venus
# \brief 공통으로 사용되는 Config 설정과 Save/Load를 담당하는 클래스
# \date 2006-08-01
# \author agebreak
class CVenusConfig:
    # public:  (we are all consenting adults here)
    class EDIT_MODE(IntEnum):
        EDIT_MODE_MOVE = 0x00
        EDIT_MODE_ROTATE = auto()
        EDIT_MODE_SCALE = auto()
    self.m_strMainPath: "str" = None

    self.m_nCurrentLayer: "RwInt32" = None

    self.m_nEditMode: "RwInt32" = None
    self.m_fEditMoveSpeed: "RwReal" = None
    self.m_fEditRotateSpeed: "RwReal" = None
    self.m_fEditScaleSpeed: "RwReal" = None

    self.m_bShowUpdateNews: "RwBool" = None
    self.m_strWinwordPath: "str" = None

    # Time
    self.m_fTimeSpeed: "RwReal" = None
    self.m_bTimePause: "RwBool" = None
    self.m_bTimeRepeat: "RwBool" = None

    # dummy
    self.m_bShowGrid: "RwBool" = None
    self.m_bShowTerrain: "RwBool" = None
    self.m_bShowSky: "RwBool" = None


    # Light
    self.m_bUseAmbient: "RwBool" = None
    self.m_AmbientColor: "RwRGBAReal" = None

    self.m_bUseLight: "RwBool" = None
    self.m_nLightType: "RwInt32" = None
    self.m_LightColor: "RwRGBAReal" = None
    self.m_vLightDirection: "RwV3d" = None

    self.m_fLightRadius: "RwReal" = None
    self.m_fLightConeAngle: "RwReal" = None

    # Auto Save Max Time
    self.m_fAutoSaveMaxTime: "RwReal" = None

    # Resource Path
    self.m_strClumpTexturePath: "str" = None
    self.m_strClumpPath: "str" = None
    self.m_strAnimationPath: "str" = None
    self.m_strUvAnimationPath: "str" = None
    self.m_strEffectTexturePath: "str" = None
    self.m_strSoundPath: "str" = None
    self.m_strWorldPath: "str" = None

    # Ball Speed
    self.m_fEventBallSpeed: "RwReal" = None
    self.m_fEventBallLifeTime: "RwReal" = None

    # Save
    self.m_strAppName: "CString" = None
    self.m_strFileName: "CString" = None
    self.m_strPathName: "CString" = None

    # Render State
    self.m_D3DFillMode: "D3DFILLMODE" = None

    self.m_BackGroundColor: "RwRGBA" = None  #/< BackGround Color Load시 임시로 사용하는 변수

    self.m_bRenderBoundingSphere: "RwBool" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    def GetInstance(self) -> "CVenusConfig": ...

    def SetMainDirectory(self) -> None: ...

    def Save(self) -> None: ...  #/< 작업내용및 Config를 Save한다.
    def Load(self) -> None: ...  #/< 작업내용및 Config를 Load한다.

    def GetString(self, strDest, strSrc) -> None: ...
    def ShowUpdateNews(self) -> None: ...
    def FindWinword(self, strWinwordPath, path) -> "RwBool": ...
    def SubFindWinword(self, strWinwordPath) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def SaveGrid(self, pFile, strHead) -> None: ...  #/< Grid 설정을 저장한다.
    def SaveTime(self, pFile, strHead) -> None: ...  #/< Time 설정을 저장한다.
    def SaveDummy(self, pFile, strHead) -> None: ...  #/< Dummy 설정을 저장한다.
    def SaveLight(self, pFile, strHead) -> None: ...  #/< Light 설정을 저장한다.
    def SaveEvent(self, pFile, strHead) -> None: ...  #/< Event 설정을 저장한다.
    def SavePath(self, pFile, strHead) -> None: ...  #/< Path 설정을 저장한다.

    def LoadGrid(self, pFile) -> None: ...  #/< Grid 설정을 로드한다.
    def LoadTime(self, pFile) -> None: ...  #/< Time 설정을 로드한다.
    def LoadDummy(self, pFile) -> None: ...  #/< Dummy 설정을 로드한다.
    def LoadLight(self, pFile) -> None: ...  #/< Light 설정을 로드한다.
    def LoadEvent(self, pFile) -> None: ...  #/< Event 설정을 로드한다.
    def LoadPath(self, pFile) -> None: ...  #/< Path 설정을 로드한다.
