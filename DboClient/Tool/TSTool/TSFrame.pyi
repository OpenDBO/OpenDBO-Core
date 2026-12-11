# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSFrame.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TSFrame.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from TSProjectMainMenuBar import *  # noqa: F403 (it is fine)
from TSQuestTextBar import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
#	CTSFrame
#
#////////////////////////////////////////////////////////////////////////


class CTSFrame(CFrameWnd):
    # protected:  (we are all consenting adults here)
    def DECLARE_DYNCREATE(self, arg1):
        def DECLARE_MESSAGE_MAP(self):
            pass  # TODO(snake): port the rest of this

            # Declarations
            # public:  (we are all consenting adults here)
    class AnonymousEnum6298(IntEnum):
        ePAN_INFO_TRIGGER_ID_STR = auto()
        ePAN_INFO_TRIGGER_ID = auto()
        ePAN_INFO_TRIGGER_TITLE_STR = auto()
        ePAN_INFO_TRIGGER_TITLE = auto()
        ePAN_INFO_TRIGGER_REPEAT_STR = auto()
        ePAN_INFO_TRIGGER_REPEAT = auto()
        ePAN_INFO_TRIGGER_SHARE_STR = auto()
        ePAN_INFO_TRIGGER_SHARE = auto()

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_wndStatusBar: "CStatusBar" = None
    self.m_wndToolBar: "CToolBar" = None
    self.m_wndContToolBar: "CToolBar" = None
    self.m_wndProjMainMenuBar: "CTSProjectMainMenuBar" = None
    self.m_wndQuestTextBar: "CTSQuestTextBar" = None

    # Constructions and Destructions
    # protected:  (we are all consenting adults here)
    def __init__(self): ...

    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def PreCreateWindow(self, cs) -> "BOOL": ...

    def UpdateStatusBar(self, strTriggerID, strTitle, strRepeat, strShare) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...

    def OnViewProjectMainMenu(self) -> "afx_msg void": ...
    def OnUpdateViewProjectMainMenu(self, pCmdUI) -> "afx_msg void": ...

    def OnViewQuestText(self) -> "afx_msg void": ...
    def OnUpdateViewQuestText(self, pCmdUI) -> "afx_msg void": ...

    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif
