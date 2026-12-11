# -*- coding: utf-8 -*-
"""
DboClient/Tool/SkillCustomizeViewer/SCViewerApplication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/SkillCustomizeViewer/SCViewerApplication.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

CTableContainer = object  # forward declaration (python: "what is a forward declaration")
CSkillCustomizeParser = object  # forward declaration (python: "what is a forward declaration")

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
    self.m_pSkillCustomize: "gui.CDialog" = None
    self.m_pInput: "gui.CInputBox" = None
    self.m_pbtnBuild: "gui.CButton" = None
    self.m_pbtnActive: "gui.CButton" = None
    self.m_pscbScroll: "gui.CScrollBar" = None
    self.m_pstbError: "gui.CStaticBox" = None

    self.m_strSurPage: "str" = None
    self.m_strSkillPage: "str" = None
    self.m_strResPage: "str" = None
    self.m_strSkillResPage: "str" = None
    self.m_strCompPage: "str" = None

    self.m_hCompPage: "COMPPAGE_HANDLE" = None

    self.m_slotReturn: "gui.CSlot" = None
    self.m_slotBtnClick: "gui.CSlot" = None
    self.m_slotActiveBtnClick: "gui.CSlot" = None
    self.m_slotScrollChange: "gui.CSlot" = None
    self.m_slotSliderMove: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None
    self.m_slotResizeCustomize: "gui.CSlot" = None

    self.m_bActiveBtn: "RwBool" = None

    #
    self.m_pTableContainer: "CTableContainer" = None
    self.m_pSkillCustomizeParser: "CSkillCustomizeParser" = None

    # protected:  (we are all consenting adults here)
    def OnBtnClick(self, pComponent) -> "VOID": ...
    def OnActiveBtnClick(self, pComponent) -> "VOID": ...
    def OnInputReturn(self, arg1) -> "VOID": ...
    def OnScrollChanged(self, nNewOffset) -> "VOID": ...
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID": ...
    def OnResizeSkillCustomize(self, nOldWidth, nOldHeight) -> "VOID": ...

    def ParseSkillCustomizeFile(self, szFileName) -> "VOID": ...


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

# #endif
