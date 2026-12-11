# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBCNarrationGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DBCNarrationGui.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: DBCNarrationGui.h
# Desc: DBCNarrationGui
#		 Narration 占쏙옙占쏙옙
#
# 2006.12.5 Peessi@hitel.net
#
# To Be Desired:
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __DBC_NARRATION_GUI_H__  (preprocessor? i barely know her)
__DBC_NARRATION_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

CNtlPLCinematicObject = object  # forward declaration (python: "what is a forward declaration")

class CDBCNarrationGui(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class STATE(IntEnum):
        STATE_NONE = auto()
        STATE_BEGIN = auto()
        STATE_ING = auto()
        STATE_IDLE = auto()
        STATE_END = auto()

    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def StateUpdate(self, uiElapsedTime) -> "INT": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    #! Singleton
    def CreateInstance(self, arg1) -> "VOID": ...
    def DeleteInstance(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implement
    def SetUIData(self, szTextureName, wszText, eNarrationState) -> "VOID": ...

    def SetState(self, eState) -> "VOID": ...

    def BeginStateDirection(self, arg1) -> "VOID": ...
    def IngStateDirection(self, arg1) -> "VOID": ...
    def EndStateDirection(self, arg1) -> "VOID": ...

    #! CallBack
    def OnMouseDown(self, key) -> "VOID": ...

    self.m_slotOnMouseDown: "gui.CSlot" = None

    #! Variable
    self.m_eUIState: "STATE" = None  # UI占쏙옙체占쏙옙 State
    self.m_eNarrationState: "RwInt32" = None  # Narration占쏙옙 State

    self.m_pCinematicObject: "CNtlPLCinematicObject" = None

    # public:  (we are all consenting adults here)
    self.m_pInstance: "CDBCNarrationGui" = None  # Singleton Instance

# #endif//__DBC_NARRATION_GUI_H__
