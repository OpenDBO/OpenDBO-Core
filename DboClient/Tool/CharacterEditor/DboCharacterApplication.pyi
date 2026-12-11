# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/DboCharacterApplication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/DboCharacterApplication.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_CHARACTER_APPLICATION_  (preprocessor? i barely know her)
_DBO_CHARACTER_APPLICATION_ = True

from NtlApplication import *  # noqa: F403 (it is fine)

from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)

from ToolCamera import *  # noqa: F403 (it is fine)

from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLCharacterParser import *  # noqa: F403 (it is fine)

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from NtlPLAnimSet import *  # noqa: F403 (it is fine)

from NtlAtomic import *  # noqa: F403 (it is fine)
from ntlworldplugin import *  # noqa: F403 (it is fine)
class CDboCharacterApplication(CNtlApplication):
    # protected:  (we are all consenting adults here)
    self.m_pCamera: "CNtlGameCamera" = None
    self.m_pCharset: "RtCharset" = None
    self.m_BackgroundColor: "RwRGBA" = None
    self.m_ForegroundColor: "RwRGBA" = None


    self.m_pVisualManager: "CNtlPLVisualManager" = None
    self.m_PropContainter: "CNtlPLPropertyContainer" = None


    self.m_pPLCharacter: "CNtlPLCharacter" = None
    self.m_pWorld: "RpWorld" = None
    self.m_pLtAmbient: "RpLight" = None
    self.m_pLtDirectional: "RpLight" = None

    self.m_dwPrevLMouseDownTime: "DWORD" = None
    self.m_dwPrevRMouseDownTime: "DWORD" = None

    # protected:  (we are all consenting adults here)
    def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool": ...
    def DisplayInfo(self) -> None: ...
    def AttachPlugin(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...
    def Update(self, fTime, fElapsedTime) -> "RwBool": ...
    def OnIdle(self) -> "RwBool":
        return CNtlApplication.Update()
    def Resize(self, iWidth, iHeight, zBuffer) -> "RwBool": ...

    def GetInstance(self) -> "CDboCharacterApplication":
        return m_pInstance
    def WndProc(self, window, message, wParam, lParam) -> "LRESULT": ...

    # public:  (we are all consenting adults here)
    def CreatePLCharacter(self, chScriptFileName) -> "RwBool": ...

    def GetConditionName(self) -> "CNtlPLActionName":
        return CNtlPLCharacterParser.GetInstance().GetConditionName()
    def GetActionName(self) -> "CNtlPLActionName":
        return CNtlPLCharacterParser.GetInstance().GetActionName()
    def GetAnimaitonTable(self) -> "CNtlPLAnimationTable":
        return m_pPLCharacter.GetAnimationTable()

    def SavePLCharacter(self, szSaveFileName) -> "RwBool": ...
    def LoadPLCharacter(self, szLoadFileName) -> "RwBool": ...
    def SetAllChannelChangeAnimation(self, uiAnimKey) -> "RwBool": ...

# #endif
