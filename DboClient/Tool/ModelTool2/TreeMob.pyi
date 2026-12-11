# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/TreeMob.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/TreeMob.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from TreePCPane import *  # noqa: F403 (it is fine)
# CTreeMobPane view

class CTreeMobPane(CTreePCPane):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CTreeMobPane":
        return m_pInstance

    # protected:  (we are all consenting adults here)
    def InitClass(self) -> None: ...  #/< 각 클래스에 맞는 초기화
    def GetCharacterKind(self) -> "ModelDataList.ECharacterKind":
        return ModelDataList.CHARACTER_MOB


    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CTreeMobPane" = None


    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnSetFocus(self, pOldWnd) -> "afx_msg void": ...
