# -*- coding: utf-8 -*-
"""
DboClient/Tool/GuiDevTool/GuiDevApplication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GuiDevTool/GuiDevApplication.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUIDEV_APPLICATION__  (preprocessor? i barely know her)
__GUIDEV_APPLICATION__ = True

from NtlApplication import *  # noqa: F403 (it is fine)
from NtlCamera import *  # noqa: F403 (it is fine)

from gui_precomp import *  # noqa: F403 (it is fine)
from guicore_precomp import *  # noqa: F403 (it is fine)

class CGuiDevApplication(CNtlApplication):
    # protected:  (we are all consenting adults here)
    self.m_pCamera: "CNtlCamera" = None
    self.m_pCharset: "RtCharset" = None
    self.m_BackgroundColor: "RwRGBA" = None
    self.m_ForegroundColor: "RwRGBA" = None

    # gui
    self.m_pResMgr: "gui.CResourceManager" = None
    self.m_pSurMgr: "gui.CSurfaceManager" = None
    self.m_pCompMgr: "gui.CComponentManager" = None
    self.m_pGuiMgr: "gui.CGUIManager" = None

    self.m_pThis: "gui.CDialog" = None

    self.m_strSurPage: "str" = None
    self.m_strResPage: "str" = None
    self.m_strCompPage: "str" = None

    self.m_hCompPage: "COMPPAGE_HANDLE" = None

    self.m_slotReturn: "gui.CSlot" = None
    self.m_slotTabChanged: "gui.CSlot" = None

    self.m_slotBtnClick: "gui.CSlot" = None
    self.m_slotBtnPressed: "gui.CSlot" = None
    self.m_slotBtnReleased: "gui.CSlot" = None
    self.m_slotBtnToggled: "gui.CSlot" = None

    self.m_pHtml: "gui.CHtmlBox" = None
    list m_listPoint
    self.m_pMovingText: "gui.CStaticBox" = None
    self.m_pFlash: "gui.CFlash" = None

    # protected:  (we are all consenting adults here)

    def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool": ...
    def PreTranslateMessage(self, window, message, wParam, lParam) -> "LRESULT": ...
    def Update(self, fTime, fElapsedTime) -> "RwBool": ...
    def Resize(self, iWidth, iHeight, zBuffer) -> "RwBool": ...

    def DisplayInfo(self) -> None: ...
    def AttachPlugin(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def WndProc(self, window, message, wParam, lParam) -> "LRESULT": ...

    self.m_pInstance: "CGuiDevApplication" = None

def Logic_CallbackHtmlLinkTag(pComponent, byType, uiIndex, strFilename) -> None: ...

# #endif
