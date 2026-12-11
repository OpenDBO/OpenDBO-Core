# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TMQRewardGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TMQRewardGui.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TMQRewardGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 7. 30
# Last update	: 2008. 11. 24 by hong sungbock
# Abstract		:
#
# Desc			: TMQ 보상창

# pragma once: Python only imports a module once, so this is now a feature

import list  # surely this is on PyPI

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# share
from NtlTimeQuest import *  # noqa: F403 (it is fine)

# ts
from DboTSCoreDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

# dbo
from SurfaceGui import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)
from NumberGui_Helper import *  # noqa: F403 (it is fine)


CResultNarrationGui = object  # forward declaration (python: "what is a forward declaration")
CCounterGui = object  # forward declaration (python: "what is a forward declaration")

class CTMQRewardGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def CreateInstance(self) -> "VOID": ...
    def DestroyInstance(self) -> "VOID": ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)

    def HandleEvents(self, msg) -> "VOID": ...


    def Init(self) -> "VOID": ...

    def LoadFlash(self, pcFileName, pFlash) -> "VOID": ...

    def OnConfirmButton(self, pComponent) -> "VOID": ...
    def OnFrameCallback_Result(self, pcParam, pcParam2) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CTMQRewardGui" = None

    self.m_slotConfirmButton: "gui.CSlot" = None
    self.m_slotFrameCallbackResult: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_pConfirmButton: "gui.CButton" = None

    self.m_pFlashBackground: "gui.CFlash" = None  #/< Background Flash
    self.m_pFlashResult: "gui.CFlash" = None  #/< Flashing TMQ Results

    self.m_srfEXPText: "CSurfaceGui" = None
    self.m_ExpNumberGui: "CNumberGui" = None

    self.m_NumberZoomHelper: "CNumberGui_ZoomHelper" = None

    self.m_pNarrationGui: "CResultNarrationGui" = None  #/< NPC narration
    self.m_pCounterGui: "CCounterGui" = None  #/<Time remaining until returning to main world
