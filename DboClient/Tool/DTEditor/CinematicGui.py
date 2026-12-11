# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/CinematicGui.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/CinematicGui.cpp` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CinematicGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLCinematicObject import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobMonster import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)


def SetCinematicBalloon(self, pData) -> "VOID":
    pBalloonData = SNtlEventCinematicBalloon( pData )

    if pBalloonData.bShow:
        if m_eBalloonState == BALLOON_STATE_TEXTAPPEAR or m_eBalloonState == BALLOON_STATE_IDLE:
            SetBalloonState( BALLOON_STATE_TEXTAPPEAR )
        else:
            SetBalloonState( BALLOON_STATE_BEGIN )

        pSobObject = GetNtlSobManager().GetSobObject( pBalloonData.hSerialId )
        NTL_ASSERT( pSobObject, "CCinematicGui::SetCinematicBalloon : Invalid target" )

        if pSobObject.GetClassID() == SLCLASS_NPC:
            pNPCAttr = CNtlSobNpcAttr( pSobObject.GetSobAttr() )
            pNPCData = pNPCAttr.GetNpcTbl()
            pNPCText = API_GetTableContainer().GetTextAllTable().GetNPCTbl()

            m_pCinematicObject.ShowImage( True )

            if not m_pCinematicObject.SetImageTexture( pNPCData.szILLust, pBalloonData.byEmotionType ):
                # 그림이 없으면 기본값 출력. 이래도 없으면 흰색 그림 출력
                m_pCinematicObject.SetImageTexture( pNPCData.szILLust, 0 )
            m_pCinematicObject.SetName( pNPCText.GetText( pNPCData.Name ).c_str() )
        elif pSobObject.GetClassID() == SLCLASS_MONSTER:
            pMobAttr = CNtlSobMonsterAttr( pSobObject.GetSobAttr() )
            pMobData = pMobAttr.GetMobTbl()
            pMobText = API_GetTableContainer().GetTextAllTable().GetMobTbl()

            m_pCinematicObject.ShowImage( True )

            if not m_pCinematicObject.SetImageTexture( pMobData.szILLust, pBalloonData.byEmotionType ):
                # 그림이 없으면 기본값 출력. 이래도 없으면 흰색 그림 출력
                m_pCinematicObject.SetImageTexture( pMobData.szILLust, 0 )
            m_pCinematicObject.SetName( pMobText.GetText( pMobData.Name ).c_str() )

        if pBalloonData.byBalloonType == eNARRATION_GUI_TYPE_NORMAL:
            m_pCinematicObject.SetBalloonType( CNtlPLCinematicObject.BALLOON_TYPE_NORMAL )
        elif pBalloonData.byBalloonType == eNARRATION_GUI_TYPE_BOMB:
            m_pCinematicObject.SetBalloonType( CNtlPLCinematicObject.BALLOON_TYPE_BOMB )
        else:
            NTL_ASSERTFAIL( "CQuestNarrationGui::SetUIData : Wrong Gui Type!" )

        if pBalloonData.uiQuestTextTblId != INVALID_TBLIDX:
            pTextData = sQUEST_TEXT_DATA_TBLDAT( API_GetTableContainer().GetQuestTextDataTable().FindData( pBalloonData.uiQuestTextTblId ) )

            if pTextData:
                m_pCinematicObject.SetHtmlText( pTextData.wstrText.c_str(), pTextData.wstrText.size() )
    else:
        if m_eBalloonState != BALLOON_STATE_NONE:
            SetBalloonState( BALLOON_STATE_END )
