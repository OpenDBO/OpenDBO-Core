# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTLEntity.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTLEntity.cpp` (809 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DboTLEntity import *  # noqa: F403 (it is fine)

from GUISoundDefine import *  # noqa: F403 (it is fine)
from DboTLDefine import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from gui_define import *  # noqa: F403 (it is fine)
from NtlLuaState import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlSobGroup import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLEntity
#
#////////////////////////////////////////////////////////////////////////


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLSyncGroup
#
#////////////////////////////////////////////////////////////////////////


def IsFinish(self) -> "RwBool":
    return m_defChildEntities.empty() ? True : False

def Enter(self) -> None:
    it = m_defChildEntities.begin()
    while True:  # was: for(; it != m_defChildEntities.end(); ++it)  TODO(snake): figure out what this loop does
        (*it).Enter()

def Update(self, fElapsedTime) -> None:
    pEntity: "CDboTLEntity" = None

    it = m_defChildEntities.begin()
    while True:  # was: for(; it != m_defChildEntities.end();)  TODO(snake): figure out what this loop does
        pEntity = *it

        pEntity.Update( fElapsedTime )

        if pEntity.IsFinish():
            pEntity.Leave()

            it = m_defChildEntities.erase( it )
        else:
            it += 1

def Leave(self) -> None:
    it = m_defChildEntities.begin()
    while True:  # was: for(; it != m_defChildEntities.end(); ++it)  TODO(snake): figure out what this loop does
        (*it).Leave()

def HandleEvents(self, pMsg) -> None:
    it = m_defChildEntities.begin()
    while True:  # was: for(; it != m_defChildEntities.end(); ++it)  TODO(snake): figure out what this loop does
        (*it).HandleEvents( pMsg )

def PushChildEntity(self, pEntity) -> None:
    m_defChildEntities.push_back( pEntity )

def ClearChildEntityList(self) -> None:
    m_defChildEntities.clear()


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLPause
#
#////////////////////////////////////////////////////////////////////////


def Update(self, fElapsedTime) -> None:
    m_fPauseTime -= fElapsedTime

    if m_fPauseTime <= 0.:
        m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLDefaultSkin
#
#////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_strFontName = DEFAULT_FONT

    m_rgbFontBackColor.red = DEFAULT_TEXTCOLOR_RED
    m_rgbFontBackColor.green = DEFAULT_TEXTCOLOR_GREEN
    m_rgbFontBackColor.blue = DEFAULT_TEXTCOLOR_BLUE
    m_rgbFontBackColor.alpha = 255

    m_rgbFontColor.red = DEFAULT_TEXTCOLOR_RED
    m_rgbFontColor.green = DEFAULT_TEXTCOLOR_GREEN
    m_rgbFontColor.blue = DEFAULT_TEXTCOLOR_BLUE
    m_rgbFontColor.alpha = 255

    m_nFontSize = DEFAULT_FONT_SIZE
    m_uiFontAllign = DEFAULT_FONT_ATTR

    m_vFontOffset.x = m_vFontOffset.y = 0.

    m_vMsgLayerOffset.x = m_vMsgLayerOffset.y = 0.

    m_vOkOffset.x = m_vOkOffset.y = 0.

    m_vIMGOffset.x = m_vIMGOffset.y = 0.


def Enter(self) -> None:
    CNtlSLEventGenerator.TLDefaultSkin( m_strFontName.c_str(), m_rgbFontBackColor, m_rgbFontColor, m_nFontSize, m_uiFontAllign, m_vFontOffset, m_vMsgLayerOffset, m_vOkOffset, m_vIMGOffset )
    m_bFinish = True

#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideMsg_Show
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLGuideMsg_ShowHide( m_uiTextTblIdx, m_fFadeInTime, True )

def Update(self, fElapsedTime) -> None:
    m_fFadeInTime -= fElapsedTime

    if m_fFadeInTime <= 0.:
        m_bFinish = True

def SetFadeInTime(self, fFadeInTime) -> None:
    m_fFadeInTime = fFadeInTime + TL_SAFE_GUIDE_TIME


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideMsg_Hide
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLGuideMsg_ShowHide( m_uiTextTblIdx, m_fFadeOutTime, False )

def Update(self, fElapsedTime) -> None:
    m_fFadeOutTime -= fElapsedTime

    if m_fFadeOutTime <= 0.:
        m_bFinish = True

def SetFadeOutTime(self, fFadeOutTime) -> None:
    m_fFadeOutTime = fFadeOutTime + TL_SAFE_GUIDE_TIME


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideMsg_ChangeColor
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_uiTextTblIdx = 0xffffffff

    m_rgbFontBackColor.red = DEFAULT_TEXTCOLOR_RED
    m_rgbFontBackColor.green = DEFAULT_TEXTCOLOR_GREEN
    m_rgbFontBackColor.blue = DEFAULT_TEXTCOLOR_BLUE
    m_rgbFontBackColor.alpha = 255

    m_rgbFontColor.red = DEFAULT_TEXTCOLOR_RED
    m_rgbFontColor.green = DEFAULT_TEXTCOLOR_GREEN
    m_rgbFontColor.blue = DEFAULT_TEXTCOLOR_BLUE
    m_rgbFontColor.alpha = 255

    m_fFadeInOutTime = 0.


def Enter(self) -> None:
    CNtlSLEventGenerator.TLGuideMsg_ChangeColor( m_uiTextTblIdx, m_fFadeInOutTime, m_rgbFontBackColor, m_rgbFontColor )


def Update(self, fElapsedTime) -> None:
    m_fFadeInOutTime -= fElapsedTime

    if m_fFadeInOutTime <= 0.:
        m_bFinish = True


def SetFadeInOutTime(self, fFadeInOutTime) -> None:
    m_fFadeInOutTime = m_fFadeInOutTime + TL_SAFE_GUIDE_TIME


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideIMG_Show
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLGuideIMG_ShowHide( m_strIMGName.c_str(), m_fFadeInTime, True, m_fSizeRate )


def Update(self, fElapsedTime) -> None:
    m_fFadeInTime -= fElapsedTime

    if m_fFadeInTime <= 0.:
        m_bFinish = True


def SetFadeInTime(self, fFadeInTime) -> None:
    m_fFadeInTime = fFadeInTime + TL_SAFE_GUIDE_TIME


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideIMG_Hide
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLGuideIMG_ShowHide( m_strIMGName.c_str(), m_fFadeOutTime, False )


def Update(self, fElapsedTime) -> None:
    m_fFadeOutTime -= fElapsedTime

    if m_fFadeOutTime <= 0.:
        m_bFinish = True


def SetFadeOutTime(self, fFadeOutTime) -> None:
    m_fFadeOutTime = fFadeOutTime + TL_SAFE_GUIDE_TIME


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideIMGOk_Show
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLGuideIMGOk_ShowHide( m_fFadeInTime, True )


def Update(self, fElapsedTime) -> None:
    m_fFadeInTime -= fElapsedTime

    if m_fFadeInTime <= 0.:
        m_bFinish = True


def SetFadeInTime(self, fFadeInTime) -> None:
    m_fFadeInTime = fFadeInTime + TL_SAFE_GUIDE_TIME


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideIMGOk_Hide
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLGuideIMGOk_ShowHide( m_fFadeOutTime, False )


def Update(self, fElapsedTime) -> None:
    m_fFadeOutTime -= fElapsedTime

    if m_fFadeOutTime <= 0.:
        m_bFinish = True


def SetFadeOutTime(self, fFadeOutTime) -> None:
    m_fFadeOutTime = fFadeOutTime + TL_SAFE_GUIDE_TIME

#////////////////////////////////////////////////////////////////////////
#
#	CDboTLCheckPoint
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.SLDirection_Nfy( True, m_vTargetPos )

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLUIIndicator_Show
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_uiTLIndicatorType = 0xffffffff
    m_vFocusOffPos.x = m_vFocusOffPos.y = 0.


def Enter(self) -> None:
    CNtlSLEventGenerator.TLUIIndicator_ShowHide( m_uiTLIndicatorType, m_strFlashName.c_str(), m_vFocusOffPos, True )

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLUIIndicator_Hide
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    vBlank: "RwV2d" = None
    vBlank.x = vBlank.y = 0.
    CNtlSLEventGenerator.TLUIIndicator_ShowHide( m_uiTLIndicatorType, None, vBlank, False )

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLMouseInputLock
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLMouseInputLockUnlock( m_uiMouseInputType, True )

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLMouseInputUnlock
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLMouseInputLockUnlock( m_uiMouseInputType, False )

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLKeyboardInputLock
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLKeyboardInputLockUnlock( m_uiKeyboardInputType, True )

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLKeyboardInputUnlock
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLKeyboardInputLockUnlock( m_uiKeyboardInputType, False )

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLActionMapBackup
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLActionMapBackup()

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLActionMapRestore
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLActionMapRestore()

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLExcuteQuest
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLExcuteQuest( m_tQuestID )

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLBroadMsg
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_uiNPCTblIdx = 0xffffffff
    m_uiSpeechTblIdx = INVALID_TBLIDX
    m_fRemainTime = 0.


def Enter(self) -> None:
    CNtlSLEventGenerator.TLDisableMinimap()

    CNtlSLEventGenerator.BroadMsgNfy_TSBeg( eBROAD_MSG_UI_DIR_TYPE_NORMAL, eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE_NORMAL, eBROAD_MSG_UI_BALLOON_SHAPE_TYPE_BC_NORMAL, eBROAD_MSG_UI_SPEECH_DIR_TYPE_LINE, eBROAD_MSG_OWNER_CONDITION_1, eBROAD_MSG_OWNER_TYPE_NPC, m_uiNPCTblIdx, m_uiSpeechTblIdx, m_fRemainTime )

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLAttackLock
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLAttackLockUnlock( m_uiAttackType, True )

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLAttackUnlock
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    CNtlSLEventGenerator.TLAttackLockUnlock( m_uiAttackType, False )

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLPlayCinematic
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    pLuaState = GetLuaState()
    pLuaState.RunString( m_strLuaFuncName.c_str() )

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLPlaySound
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    strSoundName = "System\\"
    strSoundName += m_strSoundName.c_str()

    Logic_PlayGUISound(strSoundName.c_str())

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLPlayCamera
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_uiCameraType = ETL_CAMERA_TYPE_MOB
    m_uiTblIdx = 0xffffffff
    m_vTargetPos.x = m_vTargetPos.y = m_vTargetPos.z = 0.


def Update(self, fElapsedTime) -> None:
    match m_uiCameraType:
        case ETL_CAMERA_TYPE_MOB:
            pGroup = GetNtlSobManager().GetSobGroup( SLCLASS_MONSTER )
            if None == pGroup:
                return

            pAttr = None

            it = pGroup.Begin()
            itEnd = pGroup.End()

            while True:  # was: for(; it != itEnd; ++it)  TODO(snake): figure out what this loop does
                pAttr = it.second.GetSobAttr()

                if pAttr.GetMobTbl().tblidx == m_uiTblIdx:
                    CNtlSLEventGenerator.TLPlayCamera_TBLIDX( m_uiCameraType, m_uiTblIdx )

                    m_bFinish = True

                    return
        break

        case ETL_CAMERA_TYPE_NPC:
            hHandle = GetNtlSobManager().GetNpcTriggerSerialFromId( m_uiTblIdx )

            pSobObj = GetNtlSobManager().GetSobObject( hHandle )

            if None == pSobObj:
                return

            CNtlSLEventGenerator.TLPlayCamera_TBLIDX( m_uiCameraType, m_uiTblIdx )

            m_bFinish = True

            return
        break

        case ETL_CAMERA_TYPE_POSITION:
            CNtlSLEventGenerator.TLPlayCamera_POS( m_uiCameraType, m_vTargetPos )

            m_bFinish = True

            return
        break


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLSoundOnOff
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_bSoundOn = True

def Enter(self) -> None:
    # 먼가 사운드 연출을 필요로 할 때까지 무조건 다 끄고 킨다
    if m_bSoundOn:
        for i in range(0, NUM_CHANNEL_GROUP):
            GetSoundManager().FadeIn(i, 1., dBGM_FADE_OUT_TIME)
    else:
        for i in range(0, NUM_CHANNEL_GROUP):
            GetSoundManager().FadeOut(i, 0., 0)

    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLCondition
#
#////////////////////////////////////////////////////////////////////////


def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventTLCondition:
        pData = pMsg.pData

        if pData.uiCondType == m_uiCondType:
            if m_uiCondType == ETL_CONDITION_TYPE_QUEST_FINISH:
                if pData.uiParam1 == m_uiParam1:
                    m_bFinish = True
            else:
                m_bFinish = True
    elif pMsg.Id == g_EventDirectionNfy:
        pData = pMsg.pData

        if not pData.bCreate and (m_uiCondType == ETL_CONDITION_TYPE_IN_CHECK_POINT):
            m_bFinish = True



#////////////////////////////////////////////////////////////////////////
#
#	CDboTLDialogMove
#
#////////////////////////////////////////////////////////////////////////

def Enter(self) -> None:
    CNtlSLEventGenerator.TLDisableDialogMoveOption(m_bDisableDialogMoveOption)
    m_bFinish = True


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLEnableSkip
#
#////////////////////////////////////////////////////////////////////////

def Enter(self) -> None:
    CNtlSLEventGenerator.TLEnableSkip(m_bEnableSkip)
    m_bFinish = True
