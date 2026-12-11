# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CinematicGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/CinematicGui.cpp` (243 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CinematicGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLCinematicObject import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobMonster import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)



def SetCinematicBalloon(self, pData) -> "VOID":
    pBalloonData = SNtlEventCinematicBalloon( pData )

    if pBalloonData.bShow:
        if m_eBalloonState == BALLOON_STATE_TEXTAPPEAR or m_eBalloonState == BALLOON_STATE_IDLE or pBalloonData.byPlayType == SNtlEventCinematicBalloon.PLAY_PROGRESS:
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
            NTL_ASSERTFAIL( "CCinematicGui::SetCinematicBalloon : Wrong Gui Type!" )

        if pBalloonData.uiQuestTextTblId != INVALID_TBLIDX:
            pTextData = sQUEST_TEXT_DATA_TBLDAT( API_GetTableContainer().GetQuestTextDataTable().FindData( pBalloonData.uiQuestTextTblId ) )

            if pTextData:
                m_pCinematicObject.SetHtmlText( pTextData.wstrText.c_str(), pTextData.wstrText.size() )
            elif Logic_IsUIDevInfoVisible():
                GetAlarmManager().FormattedAlarmMessage( L"CCinematicGui::SetCinematicBalloon : QuestTextTable (%u) idx is missing", pBalloonData.uiQuestTextTblId )
    else:
        if m_eBalloonState != BALLOON_STATE_NONE:
            SetBalloonState( BALLOON_STATE_END )

#VOID CCinematicGui::SetCinematicFlash( void* pData )
#{
#	SNtlEventCinematicFlash* pFlashData = reinterpret_cast<SNtlEventCinematicFlash*>( pData );
#
#	if( pFlashData->bShow )
#	{
#		if( IsStateNone( ALL ) )
#		{
#			if( !GetDialogManager()->IsMode( DIALOGMODE_NARRATION ) )
#			{
#				NTL_WARNING(false, "Peessi !!! CinematicFlashStart" );
#				//GetDialogManager()->OnMode( DIALOGMODE_NARRATION );
#			}
#		}
#	}
#	else
#	{
#		if( IsStateNone( FLASH ) )
#		{
#			NTL_WARNING(false, "Peessi >>> CinematicFlashEnd" );
#			//GetDialogManager()->OffMode();
#			//GetDialogManager()->OpenGMDialog();
#			//GetDialogManager()->OpenDefaultDialog();
#		}
#	}
#
#	CNtlPLCinematicGui::SetCinematicFlash( pData );
#}

def SetCinematicState(self, eState) -> "VOID":
    match eState:
        case CINEMATIC_STATE_NONE:
            if IsStateNone(BALLOON):
                #NTL_WARNING(false,  "Peessi >>> CinematicEnd" );
                GetDialogManager().OffMode()
                GetDialogManager().OpenGMDialog()
                GetDialogManager().OpenDefaultDialog()

            SetSkipAble(False)
        break
        case CINEMATIC_STATE_BEGIN:
            if IsStateNone(ALL):
                if not GetDialogManager().IsMode(DIALOGMODE_NARRATION):
                    #NTL_WARNING(false, "Peessi !!! CinematicStart" );
                    GetDialogManager().OnMode(DIALOGMODE_NARRATION)

            SetSkipAble(GetNtlDTCinematicManager().CanSkip())
        break

    CNtlPLCinematicGui.SetCinematicState( eState )

def SetBalloonState(self, eState) -> "VOID":
    match eState:
        case BALLOON_STATE_NONE:
            if IsStateNone( CINEMATIC ):
                #NTL_WARNING(false, "Peessi >>> CinematicBalloonEnd" );
                GetDialogManager().OffMode()
                GetDialogManager().OpenGMDialog()
                GetDialogManager().OpenDefaultDialog()
        break
        case BALLOON_STATE_BEGIN:
            if IsStateNone( ALL ):
                if not GetDialogManager().IsMode( DIALOGMODE_NARRATION ):
                    #NTL_WARNING(false, "Peessi !!! CinematicBalloonStart" );
                    GetDialogManager().OnMode( DIALOGMODE_NARRATION )
        break

    CNtlPLCinematicGui.SetBalloonState( eState )

def SkipCinematics(self, hPc) -> None:
    if not m_pCinematicObject.IsShow():
        return

    wchPlayerName = Logic_GetName(GetNtlSobManager().GetSobObject(hPc))
    if wchPlayerName == None:
        return

    buf = [None] * 128  # was WCHAR[128]
    swprintf_s(buf, GetDisplayStringManager().GetString("DST_CINEMATIC_USER_CANCLE"), wchPlayerName)

    m_pCinematicObject.GetSkippedText().AddText(buf)

def SetSkipAble(self, bFlag) -> None:
    if bFlag:
        m_pCinematicObject.GetSkipHintText().SetText(GetDisplayStringManager().GetString("DST_CINEMATIC_EXPLAIN_ESCKEY"))
        m_pCinematicObject.GetSkipHintText().Show(True)
        m_pCinematicObject.GetSkippedText().Show(True)
        m_pCinematicObject.GetSkippedText().Clear()
    else:
        m_pCinematicObject.GetSkipHintText().Show(False)
        m_pCinematicObject.GetSkippedText().Clear()
        m_pCinematicObject.GetSkippedText().Show(False)
