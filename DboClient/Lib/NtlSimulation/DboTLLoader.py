# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTLLoader.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTLLoader.cpp` (1116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DboTLLoader import *  # noqa: F403 (it is fine)
from NtlLuaState import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from DboTLEntity import *  # noqa: F403 (it is fine)
from DboTLDefine import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    # tl.lua defines its own numbers for the tutorial enums and they are older than the C++ ones (mascot entries
    # added to the mouse inputs, one scouter mode key instead of on/off), so a lock/unlock or a condition of the
    # script hit another input. Its definitions are rewritten to the C++ values before the script runs.
    @dataclass  # was a struct
    class sTL_SCRIPT_CONSTANT:
        self.pcName: "char" = None
        self.nValue: "int" = None

    const sTL_SCRIPT_CONSTANT s_aTLScriptConstant[] =

    def FindTLScriptConstant(strName) -> "sTL_SCRIPT_CONSTANT":
        for i in range(0, (len( s_aTLScriptConstant ) / len( s_aTLScriptConstant[0] ))):
            if strName == s_aTLScriptConstant[i].pcName:
                return &s_aTLScriptConstant[i]

        return None

    # "NAME = number;" at the start of a line (indented or not) gets the C++ value of NAME
    def FixTLScriptConstants(strScript) -> None:
        strResult: "str" = None
        strResult.reserve( strScript.size() )

        uiPos = 0
        while uiPos < strScript.size():
            uiEnd = strScript.find( '\n', uiPos )
            if uiEnd == str.npos:
                uiEnd = strScript.size()
                else += 1uiEnd

            strLine = strScript.substr( uiPos, uiEnd - uiPos )
            uiPos = uiEnd

            uiName = strLine.find_first_not_of( " \t" )
            if uiName != str.npos and strLine.compare( uiName, 4, "ETL_" ) == 0:
                uiNameEnd = strLine.find_first_not_of( "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_", uiName )
                uiEqual = strLine.find_first_not_of( " \t", uiNameEnd )
                if uiNameEnd != str.npos and uiEqual != str.npos and strLine[uiEqual] == '=':
                    uiValue = strLine.find_first_not_of( " \t", uiEqual + 1 )
                    uiValueEnd = strLine.find_first_not_of( "-0123456789", uiValue )
                    pConstant = FindTLScriptConstant( strLine.substr( uiName, uiNameEnd - uiName ) )

                    if pConstant and uiValue != str.npos and uiValueEnd != str.npos and uiValueEnd > uiValue:
                        acValue = [None] * 16  # was char[16]
                        sprintf_s( acValue, len( acValue ), "%d", pConstant.nValue )
                        strLine.replace( uiValue, uiValueEnd - uiValue, acValue )

            strResult += strLine

        strScript.swap( strResult )

CDboTLLoader* CDboTLLoader.s_pIntance = None


def __init__(self):
    m_pScript = None


def __del__(self):
    Unload()


def Load(self) -> "RwBool":
    Unload()

    NTL_ASSERTE( None == s_pIntance )
    s_pIntance = self

    if Load_Script() or Load_CPP():
        return True

    NtlLogFilePrint( "TL loader failed" )

    return False


def Unload(self) -> None:
    m_defTLSyncGroupList.clear()

    it = m_defTLEntityList.begin()
    while True:  # was: for(; it != m_defTLEntityList.end(); ++it)  TODO(snake): figure out what this loop does
        NTL_DELETE( *it )
    m_defTLEntityList.clear()

    NTL_DELETE( m_pScript )

    s_pIntance = None


def GetTLSyncGroupList(self) -> "CDboTLLoader.listdef_TLSyncGroupList":
    return &m_defTLSyncGroupList


def Load_Script(self) -> "RwBool":
    bResult = True

    m_pScript = NTL_NEW CNtlLuaState

    # 에러 핸들러 연결
    m_pScript.LinkErrorHandler( CDboTLLoader.Script_Error )

    # Lua glue 연결
    bResult &= (m_pScript.AddFunction( "TLSyncGroup", CDboTLLoader.LuaGlue_TLSyncGroup ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLPause", CDboTLLoader.LuaGlue_TLPause ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLDefaultSkin", CDboTLLoader.LuaGlue_TLDefaultSkin ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLGuideMsg_Show", CDboTLLoader.LuaGlue_TLGuideMsg_Show ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLGuideMsg_Hide", CDboTLLoader.LuaGlue_TLGuideMsg_Hide ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLGuideMsg_ChangeColor", CDboTLLoader.LuaGlue_TLGuideMsg_Color ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLGuideIMG_Show", CDboTLLoader.LuaGlue_TLGuideIMG_Show ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLGuideIMG_Hide", CDboTLLoader.LuaGlue_TLGuideIMG_Hide ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLGuideIMGOk_Show", CDboTLLoader.LuaGlue_TLGuideIMGOk_Show ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLGuideIMGOk_Hide", CDboTLLoader.LuaGlue_TLGuideIMGOk_Hide ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLCheckPoint", CDboTLLoader.LuaGlue_TLCheckPoint ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLUIIndicator_Show", CDboTLLoader.LuaGlue_TLUIIndicator_Show ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLUIIndicator_Hide", CDboTLLoader.LuaGlue_TLUIIndicator_Hide ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLMouseInputLock", CDboTLLoader.LuaGlue_TLMouseInputLock ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLMouseInputUnlock", CDboTLLoader.LuaGlue_TLMouseInputUnlock ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLKeyboardInputLock", CDboTLLoader.LuaGlue_TLKeyboardInputLock ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLKeyboardInputUnlock", CDboTLLoader.LuaGlue_TLKeyboardInputUnlock ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLActionMapBackup", CDboTLLoader.LuaGlue_TLActionMapBackup ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLActionMapRestore", CDboTLLoader.LuaGlue_TLActionMapRestore ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLExcuteQuest", CDboTLLoader.LuaGlue_TLExcuteQuest ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLBroadMsg", CDboTLLoader.LuaGlue_TLBroadMsg ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLAttackLock", CDboTLLoader.LuaGlue_TLAttackLock ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLAttackUnlock", CDboTLLoader.LuaGlue_TLAttackUnlock ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLPlayCinematic", CDboTLLoader.LuaGlue_TLPlayCinematic ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLPlaySound", CDboTLLoader.LuaGlue_TLPlaySound ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLPlayCamera_TBLIDX", CDboTLLoader.LuaGlue_TLPlayCamera_TBLIDX ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLPlayCamera_POS", CDboTLLoader.LuaGlue_TLPlayCamera_POS ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLSoundOnOff", CDboTLLoader.LuaGlue_TLSoundOnOff ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLCondition", CDboTLLoader.LuaGlue_TLCondition ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLDisableDialogMoveOption", CDboTLLoader.LuaGlue_TLDisableDialogMoveOption ) ? True : False)
    bResult &= (m_pScript.AddFunction( "TLEnableSkip", CDboTLLoader.LuaGlue_TLEnableSkip ) ? True : False)



    # Script 실행
    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_SCRIPT:
        pBuffer = None
        nBufferSize = 0

        GetNtlResourcePackManager().LoadScript( TL_SCRIPT_FILE_NAME, pBuffer, nBufferSize )

        if None == pBuffer:
            DBO_ASSERTE( pBuffer )
            return False

        str strScript( pBuffer, nBufferSize )
        NTL_ARRAY_DELETE( pBuffer )

        FixTLScriptConstants( strScript )

        bResult &= (m_pScript.RunString( strScript.c_str() ) ? True : False)
    else:
        fp = None
        if fopen_s( fp, TL_SCRIPT_FILE_NAME, "rb" ) != 0 or None == fp:
            DBO_FAIL( "CDboTLLoader::Load_Script - can not open " << TL_SCRIPT_FILE_NAME )
            return False

        strScript: "str" = None
        acBuffer = [None] * 4096  # was char[4096]
        uiRead: "size_t" = None
        while (uiRead = fread( acBuffer, 1, len( acBuffer ), fp )) > 0:
            strScript.append( acBuffer, uiRead )
        fclose( fp )

        FixTLScriptConstants( strScript )

        bResult &= (m_pScript.RunString( strScript.c_str() ) ? True : False)

    return bResult


def Load_CPP(self) -> "RwBool":
    return False


def GetCurrentSyncGroup(self) -> "CDboTLSyncGroup":
    if m_defTLSyncGroupList.empty():
        Create_TLSyncGroup(False)

    return *m_defTLSyncGroupList -= 1.end()


def Create_TLSyncGroup(self, bSKipable) -> None:
    pTLSyncGroup = NTL_NEW CDboTLSyncGroup

    m_defTLEntityList.push_back( pTLSyncGroup )

    m_defTLSyncGroupList.push_back( pTLSyncGroup )


def Create_TLPause(self, fPauseTime) -> None:
    pTLPause = NTL_NEW CDboTLPause

    pTLPause.SetPauseTime( fPauseTime )

    m_defTLEntityList.push_back( pTLPause )
    GetCurrentSyncGroup().PushChildEntity( pTLPause )


def Create_TLDefaultSkin(self, pFontName, rgbFontBackColor, rgbFontColor, nFontSize, uiFontAllign, vFontOffset, vMsgLayerOffset, vIMGOKset, vIMGOffset) -> None:
    pDefSkin = NTL_NEW CDboTLDefaultSkin

    pDefSkin.SetFontName( pFontName )
    pDefSkin.SetFontBackColor( rgbFontBackColor )
    pDefSkin.SetFontColor( rgbFontColor )
    pDefSkin.SetFontSize( nFontSize )
    pDefSkin.SetFontAllign( uiFontAllign )
    pDefSkin.SetFontOffset( vFontOffset )

    pDefSkin.SetMsgLayerOffset( vMsgLayerOffset )
    pDefSkin.SetOkOffset( vIMGOKset )
    pDefSkin.SetIMGOffset( vIMGOffset )

    m_defTLEntityList.push_back( pDefSkin )
    GetCurrentSyncGroup().PushChildEntity( pDefSkin )

def Create_TLGuideMsg_Show(self, uiTextTblIdx, fFadeInTime) -> None:
    pTLGuideMsgShow = NTL_NEW CDboTLGuideMsg_Show

    pTLGuideMsgShow.SetTextTblIdx( uiTextTblIdx )
    pTLGuideMsgShow.SetFadeInTime( fFadeInTime )

    m_defTLEntityList.push_back( pTLGuideMsgShow )
    GetCurrentSyncGroup().PushChildEntity( pTLGuideMsgShow )


def Create_TLGuideMsg_Hide(self, uiTextTblIdx, fFadeOutTime) -> None:
    pTLGuideMsgHide = NTL_NEW CDboTLGuideMsg_Hide

    pTLGuideMsgHide.SetTextTblIdx( uiTextTblIdx )
    pTLGuideMsgHide.SetFadeOutTime( fFadeOutTime )

    m_defTLEntityList.push_back( pTLGuideMsgHide )
    GetCurrentSyncGroup().PushChildEntity( pTLGuideMsgHide )


def Create_TLGuideMsg_Color(self, uiTextTblIdx, rgbFontBackColor, rgbFontColor, fFadeInOutTime) -> None:
    pTLGuideMsgChangeColor = NTL_NEW CDboTLGuideMsg_ChangeColor

    pTLGuideMsgChangeColor.SetTextTblIdx( uiTextTblIdx )
    pTLGuideMsgChangeColor.SetFontBackColor( rgbFontBackColor )
    pTLGuideMsgChangeColor.SetFontColor( rgbFontColor )
    pTLGuideMsgChangeColor.SetFadeInOutTime( fFadeInOutTime )

    m_defTLEntityList.push_back( pTLGuideMsgChangeColor )
    GetCurrentSyncGroup().PushChildEntity( pTLGuideMsgChangeColor )


def Create_TLGuideIMG_Show(self, pIMGName, fFadeInTime, fSizeRate) -> None:
    pTLGuideIMGShow = NTL_NEW CDboTLGuideIMG_Show

    pTLGuideIMGShow.SetIMGName( pIMGName )
    pTLGuideIMGShow.SetFadeInTime( fFadeInTime )
    pTLGuideIMGShow.SetSizeRate( fSizeRate )

    m_defTLEntityList.push_back( pTLGuideIMGShow )
    GetCurrentSyncGroup().PushChildEntity( pTLGuideIMGShow )


def Create_TLGuideIMG_Hide(self, pIMGName, fFadeOutTime) -> None:
    pTLGuideIMGHide = NTL_NEW CDboTLGuideIMG_Hide

    pTLGuideIMGHide.SetIMGName( pIMGName )
    pTLGuideIMGHide.SetFadeOutTime( fFadeOutTime )

    m_defTLEntityList.push_back( pTLGuideIMGHide )
    GetCurrentSyncGroup().PushChildEntity( pTLGuideIMGHide )


def Create_TLGuideIMGOk_Show(self, fFadeInTime) -> None:
    pTLGuideIMGOkShow = NTL_NEW CDboTLGuideIMGOk_Show

    pTLGuideIMGOkShow.SetFadeInTime( fFadeInTime )

    m_defTLEntityList.push_back( pTLGuideIMGOkShow )
    GetCurrentSyncGroup().PushChildEntity( pTLGuideIMGOkShow )


def Create_TLGuideIMGOk_Hide(self, fFadeOutTime) -> None:
    pTLGuideIMGOkHide = NTL_NEW CDboTLGuideIMGOk_Hide

    pTLGuideIMGOkHide.SetFadeOutTime( fFadeOutTime )

    m_defTLEntityList.push_back( pTLGuideIMGOkHide )
    GetCurrentSyncGroup().PushChildEntity( pTLGuideIMGOkHide )


def Create_TLCheckPoint(self, vPos) -> None:
    pTLCheckPoint = NTL_NEW CDboTLCheckPoint

    pTLCheckPoint.SetTargetPos( vPos )

    m_defTLEntityList.push_back( pTLCheckPoint )
    GetCurrentSyncGroup().PushChildEntity( pTLCheckPoint )


def Create_TLUIIndicator_Show(self, uiTLIndicatorType, pcFlashName, vFocusOffPos) -> None:
    pTLUIIndicatorShow = NTL_NEW CDboTLUIIndicator_Show

    pTLUIIndicatorShow.SetTLWindowType( uiTLIndicatorType )
    pTLUIIndicatorShow.SetFlashName( pcFlashName )
    pTLUIIndicatorShow.SetTLFocusOffsetPos( vFocusOffPos )

    m_defTLEntityList.push_back( pTLUIIndicatorShow )
    GetCurrentSyncGroup().PushChildEntity( pTLUIIndicatorShow )


def Create_TLUIIndicator_Hide(self, uiTLIndicatorType) -> None:
    pTLUIIndicatorHide = NTL_NEW CDboTLUIIndicator_Hide

    pTLUIIndicatorHide.SetTLWindowType( uiTLIndicatorType )

    m_defTLEntityList.push_back( pTLUIIndicatorHide )
    GetCurrentSyncGroup().PushChildEntity( pTLUIIndicatorHide )


def Create_TLMouseInputLock(self, uiMouseInputType) -> None:
    pTLMouseInputLock = NTL_NEW CDboTLMouseInputLock

    pTLMouseInputLock.SetTLMouseInputType( uiMouseInputType )

    m_defTLEntityList.push_back( pTLMouseInputLock )
    GetCurrentSyncGroup().PushChildEntity( pTLMouseInputLock )


def Create_TLMouseInputUnlock(self, uiMouseInputType) -> None:
    pTLMouseInputUnlock = NTL_NEW CDboTLMouseInputUnlock

    pTLMouseInputUnlock.SetTLMouseInputType( uiMouseInputType )

    m_defTLEntityList.push_back( pTLMouseInputUnlock )
    GetCurrentSyncGroup().PushChildEntity( pTLMouseInputUnlock )


def Create_TLKeyboardInputLock(self, uiKeyboardInputType) -> None:
    pTLKeyboardInputLock = NTL_NEW CDboTLKeyboardInputLock

    pTLKeyboardInputLock.SetTLKeyboardInputType( uiKeyboardInputType )

    m_defTLEntityList.push_back( pTLKeyboardInputLock )
    GetCurrentSyncGroup().PushChildEntity( pTLKeyboardInputLock )


def Create_TLKeyboardInputUnlock(self, uiKeyboardInputType) -> None:
    pTLKeyboardInputUnlock = NTL_NEW CDboTLKeyboardInputUnlock

    pTLKeyboardInputUnlock.SetTLKeyboardInputType( uiKeyboardInputType )

    m_defTLEntityList.push_back( pTLKeyboardInputUnlock )
    GetCurrentSyncGroup().PushChildEntity( pTLKeyboardInputUnlock )


def Create_TLActionMapBackup(self) -> None:
    pTLActionMapBackup = NTL_NEW CDboTLActionMapBackup

    m_defTLEntityList.push_back( pTLActionMapBackup )
    GetCurrentSyncGroup().PushChildEntity( pTLActionMapBackup )


def Create_TLActionMapRestore(self) -> None:
    pTLActionMapRestore = NTL_NEW CDboTLActionMapRestore

    m_defTLEntityList.push_back( pTLActionMapRestore )
    GetCurrentSyncGroup().PushChildEntity( pTLActionMapRestore )


def Create_TLExcuteQuest(self, tQuestID) -> None:
    pTLExcuteQuest = NTL_NEW CDboTLExcuteQuest

    pTLExcuteQuest.SetQuestID( tQuestID )

    m_defTLEntityList.push_back( pTLExcuteQuest )
    GetCurrentSyncGroup().PushChildEntity( pTLExcuteQuest )


def Create_TLBroadMsg(self, uiNPCTblIdx, uiSpeechTblIdx, fRemainTime) -> None:
    pTLBroadMsg = NTL_NEW CDboTLBroadMsg

    pTLBroadMsg.SetNPCTableIndex( uiNPCTblIdx )
    pTLBroadMsg.SetSpeechTableIndex( uiSpeechTblIdx )
    pTLBroadMsg.SetRemainTime( fRemainTime )

    m_defTLEntityList.push_back( pTLBroadMsg )
    GetCurrentSyncGroup().PushChildEntity( pTLBroadMsg )


def Create_TLAttackLock(self, uiAttackType) -> None:
    pTLAttackLock = NTL_NEW CDboTLAttackLock

    pTLAttackLock.SetAttackType( uiAttackType )

    m_defTLEntityList.push_back( pTLAttackLock )
    GetCurrentSyncGroup().PushChildEntity( pTLAttackLock )


def Create_TLAttackUnlock(self, uiAttackType) -> None:
    pTLAttackUnlock = NTL_NEW CDboTLAttackUnlock

    pTLAttackUnlock.SetAttackType( uiAttackType )

    m_defTLEntityList.push_back( pTLAttackUnlock )
    GetCurrentSyncGroup().PushChildEntity( pTLAttackUnlock )


def Create_TLPlayCinematic(self, pLuaFuncName) -> None:
    pTLPlayCinematic = NTL_NEW CDboTLPlayCinematic

    pTLPlayCinematic.SetLuaFuncName( pLuaFuncName )

    m_defTLEntityList.push_back( pTLPlayCinematic )
    GetCurrentSyncGroup().PushChildEntity( pTLPlayCinematic )


def Create_TLPlaySound(self, pSoundName) -> None:
    pTLPlaySound = NTL_NEW CDboTLPlaySound

    pTLPlaySound.SetSoundName( pSoundName )

    m_defTLEntityList.push_back( pTLPlaySound )
    GetCurrentSyncGroup().PushChildEntity( pTLPlaySound )


def Create_TLPlayCamera_TBLIDX(self, uiCameraType, uiTblIdx) -> None:
    pTLPlayCamera = NTL_NEW CDboTLPlayCamera

    pTLPlayCamera.SetCameraType( uiCameraType )
    pTLPlayCamera.SetCameraData( uiTblIdx )

    m_defTLEntityList.push_back( pTLPlayCamera )
    GetCurrentSyncGroup().PushChildEntity( pTLPlayCamera )


def Create_TLPlayCamera_POS(self, uiCameraType, vTargetPos) -> None:
    pTLPlayCamera = NTL_NEW CDboTLPlayCamera

    pTLPlayCamera.SetCameraType( uiCameraType )
    pTLPlayCamera.SetCameraData( vTargetPos )

    m_defTLEntityList.push_back( pTLPlayCamera )
    GetCurrentSyncGroup().PushChildEntity( pTLPlayCamera )


def Create_TLSoundOnOff(self, bSoundOn) -> None:
    pTLSoundOnOff = NTL_NEW CDboTLSoundOnOff

    pTLSoundOnOff.SetSoundOnOff( bSoundOn )

    m_defTLEntityList.push_back( pTLSoundOnOff )
    GetCurrentSyncGroup().PushChildEntity( pTLSoundOnOff )


def Create_TLCondition(self, uiCondType, uiParam1) -> None:
    pTLCondition = NTL_NEW CDboTLCondition

    pTLCondition.SetConditionType( uiCondType )
    pTLCondition.SetParam1( uiParam1 )

    m_defTLEntityList.push_back( pTLCondition )
    GetCurrentSyncGroup().PushChildEntity( pTLCondition )

def Create_TLDisableDialogMoveOption(self, bDialogMove) -> None:
    pTLDialogMove = NTL_NEW CDboTLDialogMove

    pTLDialogMove.DisableDialogMoveOption( bDialogMove )

    m_defTLEntityList.push_back( pTLDialogMove )
    GetCurrentSyncGroup().PushChildEntity( pTLDialogMove )

def Create_TLEnableSkip(self, bEnableSkip) -> None:
    pTLEnableSkip = NTL_NEW CDboTLEnableSkip

    pTLEnableSkip.EnableSkip( bEnableSkip )

    m_defTLEntityList.push_back( pTLEnableSkip )
    GetCurrentSyncGroup().PushChildEntity( pTLEnableSkip )

def Script_Error(self, pError) -> None:
    NtlLogFilePrint( pError )


def LuaGlue_TLSyncGroup(self, L) -> "int":
    bSKipable = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLSyncGroup(bSKipable)

    return 0


def LuaGlue_TLPause(self, L) -> "int":
    fPauseTime = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLPause( fPauseTime )

    return 0


def LuaGlue_TLDefaultSkin(self, L) -> "int":
    pFontName = s_pIntance.m_pScript.GetStringArgument( 1 )

    rgbFontBackColor: "RwRGBA" = None
    rgbFontBackColor.alpha = 255
    rgbFontBackColor.red = s_pIntance.m_pScript.GetNumberArgument( 2 )
    rgbFontBackColor.green = s_pIntance.m_pScript.GetNumberArgument( 3 )
    rgbFontBackColor.blue = s_pIntance.m_pScript.GetNumberArgument( 4 )

    rgbFontColor: "RwRGBA" = None
    rgbFontColor.alpha = 255
    rgbFontColor.red = s_pIntance.m_pScript.GetNumberArgument( 5 )
    rgbFontColor.green = s_pIntance.m_pScript.GetNumberArgument( 6 )
    rgbFontColor.blue = s_pIntance.m_pScript.GetNumberArgument( 7 )

    nFontSize = s_pIntance.m_pScript.GetNumberArgument( 8 )

    uiFontAllign = s_pIntance.m_pScript.GetNumberArgument( 9 )

    vFontOffset: "RwV2d" = None
    vFontOffset.x = s_pIntance.m_pScript.GetNumberArgument( 10 )
    vFontOffset.y = s_pIntance.m_pScript.GetNumberArgument( 11 )

    vMsgLayerOffset: "RwV2d" = None
    vMsgLayerOffset.x = s_pIntance.m_pScript.GetNumberArgument( 12 )
    vMsgLayerOffset.y = s_pIntance.m_pScript.GetNumberArgument( 13 )

    vIMGOKset: "RwV2d" = None
    vIMGOKset.x = s_pIntance.m_pScript.GetNumberArgument( 14 )
    vIMGOKset.y = s_pIntance.m_pScript.GetNumberArgument( 15 )

    vIMGOffset: "RwV2d" = None
    vIMGOffset.x = s_pIntance.m_pScript.GetNumberArgument( 16 )
    vIMGOffset.y = s_pIntance.m_pScript.GetNumberArgument( 17 )

    CDboTLLoader.s_pIntance.Create_TLDefaultSkin( pFontName, rgbFontBackColor, rgbFontColor, nFontSize, uiFontAllign, vFontOffset, vMsgLayerOffset, vIMGOKset, vIMGOffset )

    return 0


def LuaGlue_TLGuideMsg_Show(self, L) -> "int":
    uiTextTblIdx = s_pIntance.m_pScript.GetNumberArgument( 1 )
    fFadeInTime = s_pIntance.m_pScript.GetNumberArgument( 2 )

    CDboTLLoader.s_pIntance.Create_TLGuideMsg_Show( uiTextTblIdx, fFadeInTime )

    return 0


def LuaGlue_TLGuideMsg_Hide(self, L) -> "int":
    uiTextTblIdx = s_pIntance.m_pScript.GetNumberArgument( 1 )
    fFadeOutTime = s_pIntance.m_pScript.GetNumberArgument( 2 )

    CDboTLLoader.s_pIntance.Create_TLGuideMsg_Hide( uiTextTblIdx, fFadeOutTime )

    return 0


def LuaGlue_TLGuideMsg_Color(self, L) -> "int":
    uiTextTblIdx = s_pIntance.m_pScript.GetNumberArgument( 1 )

    rgbFontBackColor: "RwRGBA" = None
    rgbFontBackColor.alpha = 255
    rgbFontBackColor.red = s_pIntance.m_pScript.GetNumberArgument( 2 )
    rgbFontBackColor.green = s_pIntance.m_pScript.GetNumberArgument( 3 )
    rgbFontBackColor.blue = s_pIntance.m_pScript.GetNumberArgument( 4 )

    rgbFontColor: "RwRGBA" = None
    rgbFontColor.alpha = 255
    rgbFontColor.red = s_pIntance.m_pScript.GetNumberArgument( 5 )
    rgbFontColor.green = s_pIntance.m_pScript.GetNumberArgument( 6 )
    rgbFontColor.blue = s_pIntance.m_pScript.GetNumberArgument( 7 )

    fFadeInOutTime = s_pIntance.m_pScript.GetNumberArgument( 8 )

    CDboTLLoader.s_pIntance.Create_TLGuideMsg_Color( uiTextTblIdx, rgbFontBackColor, rgbFontColor, fFadeInOutTime )

    return 0


def LuaGlue_TLGuideIMG_Show(self, L) -> "int":
    pIMGName = s_pIntance.m_pScript.GetStringArgument( 1 )
    fFadeInTime = s_pIntance.m_pScript.GetNumberArgument( 2 )
    fSizeRate = s_pIntance.m_pScript.GetNumberArgument( 3 )

    CDboTLLoader.s_pIntance.Create_TLGuideIMG_Show( pIMGName, fFadeInTime, fSizeRate )

    return 0


def LuaGlue_TLGuideIMG_Hide(self, L) -> "int":
    pIMGName = s_pIntance.m_pScript.GetStringArgument( 1 )
    fFadeOutTime = s_pIntance.m_pScript.GetNumberArgument( 2 )

    CDboTLLoader.s_pIntance.Create_TLGuideIMG_Hide( pIMGName, fFadeOutTime )

    return 0


def LuaGlue_TLGuideIMGOk_Show(self, L) -> "int":
    fFadeInTime = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLGuideIMGOk_Show( fFadeInTime )

    return 0


def LuaGlue_TLGuideIMGOk_Hide(self, L) -> "int":
    fFadeOutTime = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLGuideIMGOk_Hide( fFadeOutTime )

    return 0


def LuaGlue_TLCheckPoint(self, L) -> "int":
    vPos: "RwV3d" = None
    vPos.x = s_pIntance.m_pScript.GetNumberArgument( 1 )
    vPos.y = s_pIntance.m_pScript.GetNumberArgument( 2 )
    vPos.z = s_pIntance.m_pScript.GetNumberArgument( 3 )

    CDboTLLoader.s_pIntance.Create_TLCheckPoint( vPos )

    return 0


def LuaGlue_TLUIIndicator_Show(self, L) -> "int":
    uiTLIndicatorType = s_pIntance.m_pScript.GetNumberArgument( 1 )
    pcFlashName = s_pIntance.m_pScript.GetStringArgument( 2 )
    vFocusOffset: "RwV2d" = None

    vFocusOffset.x = s_pIntance.m_pScript.GetNumberArgument( 3 )
    vFocusOffset.y = s_pIntance.m_pScript.GetNumberArgument( 4 )

    CDboTLLoader.s_pIntance.Create_TLUIIndicator_Show( uiTLIndicatorType, pcFlashName, vFocusOffset )

    return 0


def LuaGlue_TLUIIndicator_Hide(self, L) -> "int":
    uiTLIndicatorType = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLUIIndicator_Hide( uiTLIndicatorType )

    return 0


def LuaGlue_TLMouseInputLock(self, L) -> "int":
    uiMouseInputType = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLMouseInputLock( uiMouseInputType )

    return 0


def LuaGlue_TLMouseInputUnlock(self, L) -> "int":
    uiMouseInputType = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLMouseInputUnlock( uiMouseInputType )

    return 0


def LuaGlue_TLKeyboardInputLock(self, L) -> "int":
    uiMouseInputType = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLKeyboardInputLock( uiMouseInputType )

    return 0


def LuaGlue_TLKeyboardInputUnlock(self, L) -> "int":
    uiMouseInputType = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLKeyboardInputUnlock( uiMouseInputType )

    return 0


def LuaGlue_TLActionMapBackup(self, L) -> "int":
    CDboTLLoader.s_pIntance.Create_TLActionMapBackup()

    return 0


def LuaGlue_TLActionMapRestore(self, L) -> "int":
    CDboTLLoader.s_pIntance.Create_TLActionMapRestore()

    return 0


def LuaGlue_TLExcuteQuest(self, L) -> "int":
    tQuestID = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLExcuteQuest( tQuestID )

    return 0


def LuaGlue_TLBroadMsg(self, L) -> "int":
    uiNPCTblIdx = s_pIntance.m_pScript.GetNumberArgument( 1 )
    uiSpeechTblIdx = s_pIntance.m_pScript.GetNumberArgument( 2 )
    fRemainTime = s_pIntance.m_pScript.GetNumberArgument( 3 )

    CDboTLLoader.s_pIntance.Create_TLBroadMsg( uiNPCTblIdx, uiSpeechTblIdx, fRemainTime )

    return 0


def LuaGlue_TLAttackLock(self, L) -> "int":
    uiAttackType = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLAttackLock( uiAttackType )

    return 0


def LuaGlue_TLAttackUnlock(self, L) -> "int":
    uiAttackType = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLAttackUnlock( uiAttackType )

    return 0


def LuaGlue_TLPlayCinematic(self, L) -> "int":
    pLuaFuncName = s_pIntance.m_pScript.GetStringArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLPlayCinematic( pLuaFuncName )

    return 0


def LuaGlue_TLPlaySound(self, L) -> "int":
    pSoundName = s_pIntance.m_pScript.GetStringArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLPlaySound( pSoundName )

    return 0


def LuaGlue_TLPlayCamera_TBLIDX(self, L) -> "int":
    uiCameraType = s_pIntance.m_pScript.GetNumberArgument( 1 )
    uiTblIdx = s_pIntance.m_pScript.GetNumberArgument( 2 )

    CDboTLLoader.s_pIntance.Create_TLPlayCamera_TBLIDX( uiCameraType, uiTblIdx )

    return 0


def LuaGlue_TLPlayCamera_POS(self, L) -> "int":
    uiCameraType = s_pIntance.m_pScript.GetNumberArgument( 1 )

    vTargetPos: "RwV3d" = None
    vTargetPos.x = s_pIntance.m_pScript.GetNumberArgument( 2 )
    vTargetPos.z = s_pIntance.m_pScript.GetNumberArgument( 3 )
    vTargetPos.y = 0.

    CDboTLLoader.s_pIntance.Create_TLPlayCamera_POS( uiCameraType, vTargetPos )

    return 0


def LuaGlue_TLSoundOnOff(self, L) -> "int":
    bSoundOn = (s_pIntance.m_pScript.GetNumberArgument( 1 ) != 0.) ? True : False

    CDboTLLoader.s_pIntance.Create_TLSoundOnOff( bSoundOn )

    return 0


def LuaGlue_TLCondition(self, L) -> "int":
    uiCondType = s_pIntance.m_pScript.GetNumberArgument( 1 )
    uiParam1 = s_pIntance.m_pScript.GetNumberArgument( 2 )

    CDboTLLoader.s_pIntance.Create_TLCondition( uiCondType, uiParam1 )

    return 0

def LuaGlue_TLDisableDialogMoveOption(self, L) -> "int":
    bDialogMove = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLDisableDialogMoveOption( bDialogMove )

    return 0

def LuaGlue_TLEnableSkip(self, L) -> "int":
    bEnableSkip = s_pIntance.m_pScript.GetNumberArgument( 1 )

    CDboTLLoader.s_pIntance.Create_TLEnableSkip( bEnableSkip )

    return 0
