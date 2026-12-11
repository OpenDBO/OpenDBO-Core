# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBGambleResult.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBGambleResult.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: TBGambleResultGui.h
# Author		: Haesung, Cho
# Copyright	: (주)NTL
# Date			: 2008. 8. 20
# Abstract		: Tenkaichi budokai gamble npc result
#
# Desc         :
# 겜블NPC가 뱉어내는 아이템을 띄워서 확인시켜준다.

# #ifndef __TBGAMBLERESULT__H__  (preprocessor? i barely know her)
__TBGAMBLERESULT__H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)


#
# \ingroup client
# \brief 겜블 NPC에게서 겜블을 했을 경우 어떤 아이템이 나왔는지 화면으로 보여준다.
class CTBGambleResultGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    # Create & Destroy
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    # HandleEvents & SwitchDialog
    def HandleEvents(self, msg) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def SetGambleItem(self, hItemHandle) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    def OnClickedBtnClose(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_sgGambleItem: "CRegularSlotGui" = None

    self.m_pBtnClose: "gui.CButton" = None
    self.m_slotClickedBtnClose: "gui.CSlot" = None

    self.m_pPnlSlot: "gui.CPanel" = None
    self.m_pStbMessage: "gui.CStaticBox" = None

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

# #endif//__TBGAMBLERESULT__H__
