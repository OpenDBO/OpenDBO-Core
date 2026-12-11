# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/TreeVehiclePane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/TreeVehiclePane.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from TreePCPane import *  # noqa: F403 (it is fine)

#
# \ingroup ModelTool2
# \brief 탈것 관련 Pane
#
# \date 2008-11-04
# \author agebreak
class CTreeVehiclePane(CTreePCPane):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CTreeVehiclePane":
        return m_pInstance
    def OnSetFocus(self, pOldWnd) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    def InitClass(self) -> None: ...
    def GetCharacterKind(self) -> "ModelDataList.ECharacterKind":
        return ModelDataList.CHARACTER_VEHICLE

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CTreeVehiclePane" = None
