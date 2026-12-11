# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RBResultGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/RBResultGui.h` (133 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: RBResultGui.h
# Desc: Rank Battle 결과 Gui
#
# 2007.08.23 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __RB_RESULT_GUI_H__  (preprocessor? i barely know her)
__RB_RESULT_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)

class CRBResultGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! enum
    class FLASHRESULT(IntEnum):
        LOSE = auto()
        WIN = auto()
        DRAW = auto()
        NONE = auto()
    class TEAM(IntEnum):
        BLUE = auto()
        RED = auto()
        TEAM_COUNT = auto()
    #! Constructor and Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self, arg1) -> "VOID": ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    def Show(self, bOpen) -> "VOID": ...

    #! Attibutes

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def SetResultData(self, pData) -> "RwBool": ...
    def CalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...
    def SetFlashResult(self, eResult) -> "VOID": ...

    def OnFSCallBack(self, szCommand, szArgs) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...

    self.m_slotFSCallBack: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    #! Variable
    self.m_numResult = [None] * TEAM_COUNT  # was CNumberGui[TEAM_COUNT]
    self.m_numBonus = [None] * TEAM_COUNT  # was CNumberGui[TEAM_COUNT]
    self.m_numScore = [None] * TEAM_COUNT  # was CNumberGui[TEAM_COUNT]
    self.m_pstbName = [None] * TEAM_COUNT  # was gui.CStaticBox[TEAM_COUNT]
    self.m_pstbInfo1 = [None] * TEAM_COUNT  # was gui.CStaticBox[TEAM_COUNT]
    self.m_pstbInfo2 = [None] * TEAM_COUNT  # was gui.CStaticBox[TEAM_COUNT]
    self.m_pflaResult: "gui.CFlash" = None
    self.m_pflaBar: "gui.CFlash" = None

    self.m_fWaitTime: "RwReal" = None
    self.m_eResult: "FLASHRESULT" = None

#class CRBResultGui : public CNtlPLGui, public RWS::CEventHandler
#{
#public:
#	//! Constructor and Destructor
#	CRBResultGui(VOID);
#	CRBResultGui( const RwChar* pName );
#	~CRBResultGui(VOID);
#
#	//! Operation
#	VOID	Init(VOID);
#
#	RwBool	Create(VOID);
#	VOID	Destroy(VOID);
#	VOID	Update( RwReal fElapsed );
#
#	VOID	Show( bool bOpen );
#
#	//! Attibutes
#
#	//! Event
#	VOID	HandleEvents( RWS::CMsg& msg );
#
#private:
#	VOID	SetResultData( VOID* pData );
#
#	VOID	OnFlashMovieEnd( gui::CComponent* pComponent );
#	VOID	OnPaint(VOID);
#	VOID	OnMove( RwInt32 nOldX, RwInt32 nOldY );
#	VOID	OnClickOK( gui::CComponent* pComponent );
#	RwInt32	OnKameScoreEffectEnd(VOID);
#	RwInt32	OnColonEffectEnd(VOID);
#	RwInt32	OnTsuruScoreEffectEnd(VOID);
#	RwInt32	OnKamePointEffectEnd(VOID);
#	RwInt32	OnKameBonusPointEffectEnd(VOID);
#	RwInt32	OnTsuruPointEffectEnd(VOID);
#	RwInt32	OnTsuruBonusPointEffectEnd(VOID);
#
#	gui::CSlot			m_slotFlashMovieEnd;
#	gui::CSlot			m_slotPaint;
#	gui::CSlot			m_slotMove;
#	gui::CSlot			m_slotClickOK;
#
#	//! Variable
#	gui::CStaticBox*	m_pstbKameName;
#	gui::CStaticBox*	m_pstbTsuruName;
#	CNumberGui			m_numKameStageScore;
#	CNumberGui			m_numTsuruStageScore;
#	CNumberGui			m_numKameScore;
#	CNumberGui			m_numKameBonusScore;
#	CNumberGui			m_numTsuruScore;
#	CNumberGui			m_numTsuruBonusScore;
#	CNumberGui			m_numColon;
#	gui::CStaticBox*	m_pstbKameRecord;
#	gui::CStaticBox*	m_pstbTsuruRecord;
#	gui::CFlash*		m_pflaGrade;
#	gui::CStaticBox*	m_pstbWaitTime;
#
#	gui::CStaticBox*	m_pstbResultText;
#	gui::CStaticBox*	m_pstbWaitText;
#
#	gui::CButton*		m_pbtnOK;
#
#	RwReal				m_fWaitTime;
#};


# #endif//__RB_RESULT_GUI_H__
