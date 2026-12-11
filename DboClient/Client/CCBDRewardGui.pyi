# -*- coding: utf-8 -*-
"""
DboClient/Client/CCBDRewardGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/CCBDRewardGui.h` (108 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)

from NtlParty import *  # noqa: F403 (it is fine)


class CCCBDRewardGui(CNtlPLGui, RWS.CEventHandler):

    @dataclass  # was a struct
    class sPARTY_MEMBER:
        self.bySelectState: "BYTE" = None
        self.hHandle: "HOBJECT" = None  # party member handle

        self.pstbMemberName: "gui.CStaticBox" = None
        self.pstbMemberState: "gui.CStaticBox" = None

        self.srfSelectState = [None] * NTL_PARTY_SELECT_TYPE_COUNT  # was CSurfaceGui[NTL_PARTY_SELECT_TYPE_COUNT]

    # protected:  (we are all consenting adults here)

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None

    self.m_psttTitle: "gui.CStaticBox" = None
    self.m_pstbRewardName: "gui.CStaticBox" = None
    self.m_pstbLeftTimeStatic: "gui.CStaticBox" = None
    self.m_pstbLeftTime: "gui.CStaticBox" = None

    self.m_phbxExplain: "gui.CHtmlBox" = None

    self.m_pstbCharName: "gui.CStaticBox" = None
    self.m_pstbState: "gui.CStaticBox" = None
    self.m_pstbRewardItem: "gui.CStaticBox" = None

    self.m_srfNameBar: "CSurfaceGui" = None

    self.m_srfHideSelectButtons: "CSurfaceGui" = None

    self.m_pstbChoiceReward: "gui.CStaticBox" = None

    self.m_srfChoiceRewardBar: "CSurfaceGui" = None

    self.m_pbtnChoiceReward: "gui.CButton" = None
    self.m_slotClickedBtnChoiceReward: "gui.CSlot" = None

    self.m_pbtnChallengeNext: "gui.CButton" = None
    self.m_slotClickedBtnChallengeNext: "gui.CSlot" = None

    self.m_pbtnExit: "gui.CButton" = None  # only visible in last stage
    self.m_slotClickedBtnExit: "gui.CSlot" = None


    self.m_ItemSlot: "CRegularSlotGui" = None

    # private:  (we are all consenting adults here)

    self.m_bLastStage: "bool" = None
    self.m_fRewardCountdown: "float" = None
    self.m_bySelection: "BYTE" = None
    list m_members
    dict m_selectState

    self.m_bShowItemInfo: "bool" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    #! Operation
    def Init(self) -> None: ...
    def Create(self) -> "int": ...
    def Destroy(self) -> None: ...

    def SwitchDialog(self, bOpen) -> "int": ...

    def HandleEvents(self, msg) -> None: ...

    def Update(self, fElapsed) -> None: ...

    # private:  (we are all consenting adults here)

    def LoadPartyMembers(self) -> None: ...
    def ReloadPartyMember(self) -> None: ...

    def SelectState(self, hHandle, byState) -> None: ...
    def GetSelectState(self, hHandle) -> "BYTE": ...

    def SetStateText(self, pStateBox, byState) -> None: ...

    def ShowItemInfoWindow(self, bIsShow) -> None: ...

    # protected:  (we are all consenting adults here)

    def OnPaint(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> None: ...
    def OnMouseMove(self, nFlags, nX, nY) -> None: ...

    def OnClickedBtnChoiceReward(self, pComponent) -> None: ...
    def OnClickedBtnChallengeNext(self, pComponent) -> None: ...
    def OnClickedBtnExit(self, pComponent) -> None: ...
