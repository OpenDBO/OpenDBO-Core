# -*- coding: utf-8 -*-
"""
DboClient/Client/CCBDStatusGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/CCBDStatusGui.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)

class CCCBDStatusGui(CNtlPLGui, RWS.CEventHandler):

    # protected:  (we are all consenting adults here)

    self.m_pInstance: "CCCBDStatusGui" = None

    # protected:  (we are all consenting adults here)

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_pstbDialogName: "gui.CStaticBox" = None

    self.m_pbtnMinimize: "gui.CButton" = None
    self.m_slotClickedBtnMinimize: "gui.CSlot" = None

    self.m_pstbFloor: "gui.CStaticBox" = None

    self.m_pstbAimStatic: "gui.CStaticBox" = None

    self.m_pstbAim: "gui.CStaticBox" = None

    self.m_pstbLeftTimeStatic: "gui.CStaticBox" = None

    self.m_LeftTimeMinuteNumber: "CNumberGui" = None
    self.m_LeftTimeSecondNumber: "CNumberGui" = None
    self.m_srfRemainSemiColon: "CSurfaceGui" = None

    self.m_ppnlDisableItem: "gui.CPanel" = None
    self.m_ppnlDisableChargeLPEP: "gui.CPanel" = None
    self.m_ppnlDisableGetEXP: "gui.CPanel" = None

    # private:  (we are all consenting adults here)

    self.m_bCountDown: "bool" = None
    self.m_bHasCountDown: "bool" = None
    self.m_fRemainTime: "float" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def CreateInstance(self) -> "VOID": ...
    def DestroyInstance(self) -> "VOID": ...

    #! Operation
    def Init(self) -> None: ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def HandleEvents(self, msg) -> None: ...

    def Update(self, fElapsed) -> None: ...

    # protected:  (we are all consenting adults here)

    def OnPaint(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> None: ...

    def OnClickedBtnMinimize(self, pComponent) -> None: ...
