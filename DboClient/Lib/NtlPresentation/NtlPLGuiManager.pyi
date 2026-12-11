# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLGuiManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLGuiManager.h` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLGuiManager.h
# Author		: HyungSuk Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 11
# Abstract		: Presentation layer gui manager class
#
# Desc         :
#

# #ifndef __NTL_PL_GUIMANAGER_H__  (preprocessor? i barely know her)
__NTL_PL_GUIMANAGER_H__ = True

import map  # surely this is on PyPI
import rwcore  # surely this is on PyPI
from NtlSerializer import *  # noqa: F403 (it is fine)
from gui_precomp import *  # noqa: F403 (it is fine)
from guicore_precomp import *  # noqa: F403 (it is fine)

CNtlPLGui = object  # forward declaration (python: "what is a forward declaration")
CNtlPLGuiGroup = object  # forward declaration (python: "what is a forward declaration")

class CNtlPLGuiManager:
    # private:  (we are all consenting adults here)

    MapUpdateGui = dict
    MapGui = dict

    self.m_mapGui: "MapGui" = None
    self.m_mapUpdateGui: "MapUpdateGui" = None
    self.m_mapRemoveUpdateGui: "MapUpdateGui" = None
    self.m_mapUpdateBeforeGui: "MapUpdateGui" = None
    self.m_mapRemoveUpdateBeforeGui: "MapUpdateGui" = None

    # manager
    self.m_pResMgr: "gui.CResourceManager" = None
    self.m_pSurMgr: "gui.CSurfaceManager" = None
    self.m_pCompMgr: "gui.CComponentManager" = None
    self.m_pGuiMgr: "gui.CGUIManager" = None
    self.m_hListener: "CListenerHandle" = None

    self.m_pGuiGroup: "CNtlPLGuiGroup" = None

    #
    self.m_bRender: "RwBool" = None

    # private:  (we are all consenting adults here)

    def FindPLGui(self, pName) -> "CNtlPLGui": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    #! operation

    def GetInstance(self) -> "CNtlPLGuiManager": ...

    def Create(self, iWidth, iHeight) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def UpdateBeforeCamera(self, fElapsed) -> None: ...

    def Render(self) -> None: ...

    def PostRender(self) -> None: ...

    def LoadUserOption(self, s) -> "RwBool": ...

    def SaveUserOption(self, s) -> "RwBool": ...

    def AddGui(self, pGui) -> None: ...

    def RemoveGui(self, pGui) -> None: ...
    # drops every entry that points to pGui, whatever name it is registered under
    def RemoveGuiByPointer(self, pGui) -> None: ...

    def AddUpdateFunc(self, pUpdateGui) -> None: ...
    def RemoveUpdateFunc(self, pUpdateGui) -> None: ...
    def RemoveUpdateFuncWithoutRefCheck(self, pUpdateGui) -> None: ...
    def RemoveAllUpdateFunc(self, arg1) -> None: ...

    def AddUpdateBeforeFunc(self, pUpdateGui) -> None: ...
    def RemoveUpdateBeforeFunc(self, pUpdateGui) -> None: ...
    def RemoveUpdateBeforeFuncWithoutRefCheck(self, pUpdateGui) -> None: ...
    def RemoveAllUpdateBeforeFunc(self, arg1) -> None: ...

    def CreatePLGuiGroup(self) -> None: ...
    def DestroyPLGuiGroup(self) -> None: ...

    #! attaribute

    def RenderEnable(self, bRender=True) -> None: ...

    def IsGuiFocus(self) -> "RwBool": ...

    def GetReourceManager(self) -> "gui.CResourceManager":
        return m_pResMgr

    def GetSurfaceManager(self) -> "gui.CSurfaceManager":
        return m_pSurMgr

    def GetComponentManager(self) -> "gui.CComponentManager":
        return m_pCompMgr

    def GetGuiManager(self) -> "gui.CGUIManager":
        return m_pGuiMgr


def GetNtlGuiManager() -> "CNtlPLGuiManager":
    return CNtlPLGuiManager.GetInstance()

# #endif
