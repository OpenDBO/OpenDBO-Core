# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/VehicleViewPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/VehicleViewPane.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)
from ExTreeCtrl import *  # noqa: F403 (it is fine)


# CVehicleViewPane 폼 뷰입니다.

class CVehicleViewPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum6411(IntEnum):
        IDD = IDD_VEHICLEVIEWPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CVehicleViewPane":
        return m_pInstance

    def OnInitialUpdate(self) -> None: ...
    def OnShowWindow(self, bShow, nStatus) -> "afx_msg void": ...
    def OnTvnSelchangedTreeVehicle(self, pNMHDR, pResult) -> "afx_msg void": ...

    def SetVehicle(self, pVehicle) -> None: ...
    def SetVehicleAnimation(self, uiAnimID) -> None: ...

    # protected:  (we are all consenting adults here)
    def UpdateTree(self) -> None: ...  #/< 트리의 내용을 업데이트한다.
    def AttachVehicle(self, hItem) -> None: ...  #/< 비클에 캐릭터를 탑승시킨다.

    # public:  (we are all consenting adults here)
    self.m_pImageList: "CImageList" = None  #/< 트리에 사용할 이미지 리스트
    self.m_treeVehicle: "CExTreeCtrl" = None

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CVehicleViewPane" = None

    self.m_pCharacter: "CMTCharacter" = None  #/< 현재 Attach되어 있는 캐릭터
    self.m_pVehicle: "CMTCharacter" = None  #/< 현재 Attach하는 Vehicle
