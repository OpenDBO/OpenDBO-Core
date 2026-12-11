# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/NpcNotifyGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/NpcNotifyGui.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NpcNotifyGui.h
# Author		: Cho HaeSung
# Copyright		: (주)NTL
# Date			: 2008. 2. 11
# Abstract		:
#
# Desc			: NPC가 나와서 서버의 공지를 출력한다.

# #ifndef __NPC_NOTIFY_GUI_H__  (preprocessor? i barely know her)
__NPC_NOTIFY_GUI_H__ = True

##include "ceventhandler.h"
##include "NtlPLGui.h"
#
##define dNPCNOTIFY_SLIDING_IN_TIME		0.1f			// 슬라이딩 인 되는 시간
##define dNPCNOTIFY_SLIDING_OUT_TIME		0.1f			// 슬라이딩 아웃 되는 시간
##define dNPCNOTIFY_SHOW_TIME			3.0f			// NPC Notify가 텍스트를 보여주는 시간
#
#class CNpcNotifyGui : public CNtlPLGui, public RWS::CEventHandler
#{
#public:
#	//! Enum
#	enum eSTATE { NPC_NONE, NPC_SLIDING_IN, NPC_SHOW, NPC_SLIDING_OUT };	// State
#	enum eTYPE { NPC_LEFT, NPC_CENTER, NPC_RIGHT };
#
#	//! Constructor & Destructor
#	CNpcNotifyGui(VOID);
#	CNpcNotifyGui(const RwChar* pName);
#	virtual ~CNpcNotifyGui(VOID);
#
#	RwBool	Create(VOID);
#	VOID	Destroy(VOID);
#
#	VOID	Init(VOID);
#
#	RwBool	SetNpcNotifyReady(eTYPE eType, eSTATE eState);
#	VOID	SetSlidingPosition(RwInt32 nStartX, RwInt32 nStartY, RwInt32 nEndX, RwInt32 nEndY );
#	VOID	SetCurrentPosition(RwInt32 nCurrentX, RwInt32 nCurrentY);
#
#	VOID	HandleEvents( RWS::CMsg& msg );
#	VOID	Update( RwReal fElapsed );
#
#	//! Operation
#	VOID	SetState(eSTATE eState);
#
#	VOID	OnMove(RwInt32 nOldX, RwInt32 nOldY);
#
#protected:
#	VOID	NpcUpdateProc( RwReal fElapsed );
#
#	// Updates
#	VOID	NpcUpdate_None(RwReal fElapsed);
#	VOID	NpcUpdate_SlidingIn(RwReal fElapsed);
#	VOID	NpcUpdate_Show(RwReal fElapsed);
#	VOID	NpcUpdate_SlidingOut(RwReal fElapsed);
#
#	VOID	ApplyCurrentPosition(RwReal fTotalTime);
#
#	//! Variables
#	gui::CStaticBox*	m_pStbText;			///< Text
#	gui::CFlash*		m_pFlaBalloon;		///< 말풍선
#	gui::CPanel*		m_pPanNpc;			///< NPC
#
#	RwReal		m_fCurrentTime;
#
#	CPos		m_posStart;
#	CPos		m_posCurrent;
#	CPos		m_posEnd;
#
#	RwInt32		m_eState;
#
#	VOID	(CNpcNotifyGui::*StateUpdate)(RwReal fElapsed);
#};

# #endif//__NPC_NOTIFY_GUI_H__
