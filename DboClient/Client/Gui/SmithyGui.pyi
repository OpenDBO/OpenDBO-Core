# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SmithyGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SmithyGui.h` (111 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: SmithyGui.h
# Desc: Smithy of the item upgrade npc, port of the TW client CSmithyGui.
#		 TW builds an upgrade tab and a disassemble tab, each turned on by the
#		 server contents flags; retail only had the disassemble tab on, the
#		 upgrade is the separate CItemUpgradeGui.
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __SMITHY_GUI_H__  (preprocessor? i barely know her)
__SMITHY_GUI_H__ = True

from NtlItem import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)

class CItemDisassembleTabGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, pParent) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def Activate(self, bActive) -> "VOID": ...
    def SetResult(self, ahResultItem) -> "VOID": ...
    def RemoveResultItem(self, hItem) -> "VOID": ...
    def OnParentMove(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def Reset(self, arg1) -> "VOID": ...

    def OnClickDisassemble(self, pComponent) -> "VOID": ...
    def OnClickCancel(self, pComponent) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnPaintBack(self, arg1) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnEffectEnd(self, pComponent) -> "VOID": ...

    self.m_slotClickDisassemble: "gui.CSlot" = None
    self.m_slotClickCancel: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaintBack: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotEffectEnd: "gui.CSlot" = None

    self.m_pstbInfo: "gui.CStaticBox" = None
    self.m_pstbName: "gui.CStaticBox" = None
    self.m_pstbResultName: "gui.CStaticBox" = None
    self.m_apstbResultTitle = [None] * ITEM_DISASSEMBLE_MAX_RESULT  # was gui.CStaticBox[ITEM_DISASSEMBLE_MAX_RESULT]
    self.m_apstbResultInfo = [None] * ITEM_DISASSEMBLE_MAX_RESULT  # was gui.CStaticBox[ITEM_DISASSEMBLE_MAX_RESULT]
    self.m_pbtnDisassemble: "gui.CButton" = None
    self.m_pbtnCancel: "gui.CButton" = None
    self.m_pflsDisassemble: "gui.CFlash" = None

    self.m_TopBack: "CWindowby3" = None
    self.m_BottomBack: "CWindowby3" = None

    self.m_ResultSlot = [None] * ITEM_DISASSEMBLE_MAX_RESULT  # was CRegularSlotGui[ITEM_DISASSEMBLE_MAX_RESULT]
    self.m_iFocusSlot: "RwInt32" = None

    self.m_bUpgradePages: "RwBool" = None  #/< holds a ref on the item upgrade surface/resource pages

class CSmithyGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> "VOID": ...

    def PositionAlign(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    def GetNPCSerial(self, arg1) -> "RwUInt32":
        return m_hNPCSerial

    # private:  (we are all consenting adults here)
    def OnClickExit(self, pComponent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...

    self.m_slotClickExit: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_pbtnExit: "gui.CButton" = None
    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_ptabSmithy: "gui.CTabButton" = None

    self.m_BackLine: "CWindowby3" = None

    self.m_DisassembleTab: "CItemDisassembleTabGui" = None

    self.m_hNPCSerial: "RwUInt32" = None

# #endif//__SMITHY_GUI_H__
