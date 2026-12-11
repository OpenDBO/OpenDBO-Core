# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RBSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/RBSideIconGui.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: RBSideIconGui.h
# Desc: Rank Battle Side Icon
#
# 2007.8.14 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __RB_SIDE_ICON_GUI_H__  (preprocessor? i barely know her)
__RB_SIDE_ICON_GUI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from SideIconGui import *  # noqa: F403 (it is fine)

class CRBSideIconGui(CSideIconBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def OnSideViewClosed(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    def OnIconButtonClicked(self, pComponent) -> "VOID": ...

    self.m_slotIconButtonClicked: "gui.CSlot" = None

    self.m_pbtnIcon: "gui.CButton" = None

class CRBSideViewGui(CSideViewBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class TYPE(IntEnum):
        STATE_WAIT = auto()
        STATE_READY = auto()
        STATE_CANCEL = auto()

    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    def OnPressESC(self, arg1) -> "VOID": ...
    def OnSideViewOpen(self, pData) -> "VOID": ...
    def OnSideViewClose(self, arg1) -> "VOID": ...
    def OnSideViewLocate(self, rtSideIcon) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    #VOID	SetWaitData(VOID);								// 입장대기
    #VOID	SetReadyData( VOID* pData, RwInt32 nCount );	// 입장준비
    #VOID	SetCancelData( RwUInt32 uiString, RwUInt32 eType );	// 랭크배틀취소

    #VOID	SetState( RwInt32 eState );
    def SetCurrentTimeInfo(self, fElapsedTIme) -> "VOID": ...
    def SetLifeTimeInfo(self, fLifeTime) -> "VOID": ...

    #VOID	OnClickCancelRankBattle( gui::CComponent* pComponent );
    def OnClickClose(self, pComponent) -> "VOID": ...

    #gui::CSlot	m_slotCancelRankBattle;
    self.m_slotClose: "gui.CSlot" = None

    #gui::CButton*		m_pbtnCancelRB;
    self.m_pbtnClose: "gui.CButton" = None
    #gui::CStaticBox*	m_pstbRemainTime;
    #gui::CMDStaticBox*	m_pmdbInfo;
    self.m_pstbInfo: "gui.CStaticBox" = None

    #RwInt32			m_eState;
    self.m_fCurrentTime: "RwReal" = None
    self.m_nCurrentTime: "RwInt32" = None

# #endif//__RB_SIDE_ICON_GUI_H__
