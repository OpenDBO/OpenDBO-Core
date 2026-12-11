# -*- coding: utf-8 -*-
"""
DboClient/Client/Parser/DBOCheatCommand.py

Python module, lovingly hand-ported from `DboClient/Client/Parser/DBOCheatCommand.cpp` (1665 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DBOCheatCommand import *  # noqa: F403 (it is fine)

# shared
from QuestNarrationTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)
from TableFileNameList import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from DumpCommand import *  # noqa: F403 (it is fine)
from NtlLuaState import *  # noqa: F403 (it is fine)

# sound
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLOptionManager import *  # noqa: F403 (it is fine)
from NtlPLDojoContainer import *  # noqa: F403 (it is fine)
from NtlPLPalette import *  # noqa: F403 (it is fine)
from NtlPLCullingScheduling import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlWorldConceptTutorial import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)
from NtlSobFactory import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobCharPerfController import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)

# dbo
from DboEventGenerator import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DialogManager.h__..._woosungs_test import *  # noqa: F403 (it is fine)
from SideDialogManager.h_..._woosungs_test import *  # noqa: F403 (it is fine)
from PacketTracer import *  # noqa: F403 (it is fine)

# NtlGui						/// woosungs_test
from gui_component import *  # noqa: F403 (it is fine)
from gui_component_generic import *  # noqa: F403 (it is fine)
from gui_guimanager_generic import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from CommercialExtendGui import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_hSound(INVALID_SOUND_HANDLE)
    Register()
    m_iCurrOpenedDialogIndex = 0

def __del__(self):
    m_mapCheatHandler.clear()

def Register(self) -> None:
    m_mapCheatHandler["elapsedtime"] = CDBOCheatCommand.OnElapsedTime

    m_mapCheatHandler["dt_console"] = CDBOCheatCommand.OnDumpToConsole
    m_mapCheatHandler["dt_gui"] = CDBOCheatCommand.OnDumpToGui
    m_mapCheatHandler["dt_file"] = CDBOCheatCommand.OnDumpToFile
    m_mapCheatHandler["dump"] = CDBOCheatCommand.OnDump
    m_mapCheatHandler["dump_action"] = CDBOCheatCommand.OnDump_Action
    m_mapCheatHandler["dump_sobcd"] = CDBOCheatCommand.OnDump_Sob
    m_mapCheatHandler["dump_fsm"] = CDBOCheatCommand.OnDump_FSM
    m_mapCheatHandler["dump_contents"] = CDBOCheatCommand.OnDump_Contents

    m_mapCheatHandler["compilelua"] = CDBOCheatCommand.OnCompileLua
    m_mapCheatHandler["runlua"] = CDBOCheatCommand.OnRunLua
    m_mapCheatHandler["cangle"] = CDBOCheatCommand.OnCAngle
    m_mapCheatHandler["sangle"] = CDBOCheatCommand.OnSAngle
    m_mapCheatHandler["speech"] = CDBOCheatCommand.OnSpeech
    m_mapCheatHandler["resetgui"] = CDBOCheatCommand.OnResetGui
    m_mapCheatHandler["matrixdelaytime"] = CDBOCheatCommand.OnKnockdownMatrixDelayTime
    m_mapCheatHandler["matrixtime"] = CDBOCheatCommand.OnKnockdownMatrixTime
    m_mapCheatHandler["matrixvalue"] = CDBOCheatCommand.OnKnockdownMatrixValue
    m_mapCheatHandler["matrixcamera"] = CDBOCheatCommand.OnKnockdownMatrixCameraLifeTime
    m_mapCheatHandler["packlockmsg"] = CDBOCheatCommand.OnPacketLockMsg
    m_mapCheatHandler["servermsg"] = CDBOCheatCommand.OnServerMsg
    m_mapCheatHandler["shadow"] = CDBOCheatCommand.OnShadow
    m_mapCheatHandler["charloadtime"] = CDBOCheatCommand.OnCharLoadTime
    m_mapCheatHandler["test"] = CDBOCheatCommand.OnTest
    m_mapCheatHandler["test2"] = CDBOCheatCommand.OnTest2
    m_mapCheatHandler["test3"] = CDBOCheatCommand.OnTest3
    m_mapCheatHandler["tutorialscript"] = CDBOCheatCommand.OnTutorialScript
    m_mapCheatHandler["fn"] = CDBOCheatCommand.OnFlashNotify
    m_mapCheatHandler["avatarshow"] = CDBOCheatCommand.OnAvatarShowOnOff
    m_mapCheatHandler["serverchangeout"] = CDBOCheatCommand.OnServerChangeOut
    m_mapCheatHandler["lowcharacter"] = CDBOCheatCommand.OnLowSpecCharacter
    m_mapCheatHandler["skipedge"] = CDBOCheatCommand.OnSkipEdge
    m_mapCheatHandler["skipterrain"] = CDBOCheatCommand.OnSkipTerrain
    m_mapCheatHandler["objectdist"] = CDBOCheatCommand.OnObjectDistance
    m_mapCheatHandler["terraindist"] = CDBOCheatCommand.OnTerrainDistance
    m_mapCheatHandler["lowspeceffect"] = CDBOCheatCommand.OnLowSpecEffect
    m_mapCheatHandler["lowspeceffectratio"] = CDBOCheatCommand.OnLowSpecEffectRatio
    m_mapCheatHandler["rendermesh"] = CDBOCheatCommand.OnRenderMesh
    m_mapCheatHandler["renderdecal"] = CDBOCheatCommand.OnRenderDecal
    m_mapCheatHandler["scrollfactor"] = CDBOCheatCommand.OnTestInfoScrollTime

    m_mapCheatHandler["renderspecular"] = CDBOCheatCommand.OnRenderWaterSpecular
    m_mapCheatHandler["renderterrainshadow"] = CDBOCheatCommand.OnRenderTerrainShadow

    m_mapCheatHandler["weatherlevel"] = CDBOCheatCommand.OnWeatherLevel

    m_mapCheatHandler["broadcastposx"] = CDBOCheatCommand.OnBroadCastPosX
    m_mapCheatHandler["mininarration"] = CDBOCheatCommand.OnMiniNarration

    m_mapCheatHandler["animsync"] = CDBOCheatCommand.OnAnimSyncActive

    m_mapCheatHandler["reloadts"] = CDBOCheatCommand.OnTSReload

    m_mapCheatHandler["dpreview"] = CDBOCheatCommand.OnDeveloperPreview

    m_mapCheatHandler["dojo"] = CDBOCheatCommand.OnDojo
    m_mapCheatHandler["runanimspeed"] = CDBOCheatCommand.OnRunAnimSpeedChange

    m_mapCheatHandler["createpc"] = CDBOCheatCommand.OnCreatePC

    m_mapCheatHandler["loadpalette"] = CDBOCheatCommand.LoadPalette

    m_mapCheatHandler["reloadtable"] = CDBOCheatCommand.ReloadTable

    #	m_mapCheatHandler["testcull"]               = &CDBOCheatCommand::OnTestCull;

    m_mapCheatHandler["crash"] = CDBOCheatCommand.OnCrash

    m_mapCheatHandler["perf"] = CDBOCheatCommand.OnPerf

    m_mapCheatHandler["dialog"] = CDBOCheatCommand.OnDialog  #/ woosungs_test
    # _ENABLE_PACKET_TRACE_	/// Defalut로 Disable /// 프로토콜이 변경될수있다. 자동빌드가 실패할 수 있음
    m_mapCheatHandler["packettrace"] = CDBOCheatCommand.OnPacketTrace  #/ woosungs_test 20090804

    # sound
    m_mapCheatHandler["playmanysound"] = CDBOCheatCommand.OnPlayManySound
    m_mapCheatHandler["stopmanysound"] = CDBOCheatCommand.OnStopManySound

    m_mapCheatHandler["minmaxrate"] = CDBOCheatCommand.OnMinMaxRate

    m_mapCheatHandler["playsound"] = CDBOCheatCommand.OnPlaySound
    m_mapCheatHandler["stopsound"] = CDBOCheatCommand.OnStopSound

    m_mapCheatHandler["sharebgmrate"] = CDBOCheatCommand.OnShareBGMRate

    m_mapCheatHandler["destmove"] = CDBOCheatCommand.OnDestMove

def OnCmdParsing(self, strCmd) -> "RwBool":
    CNtlTokenizer lexer(strCmd.c_str())
    if not lexer.IsSuccess():
        return False

    # 첫 시작은 '/'로 시작해야 한다.
    iLine: "RwInt32" = None
    strToken = lexer.PeekNextToken(None, iLine)
    if strToken != "/":
        return False

    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        strToken = lexer.PeekNextToken(None, iLine)

        if strToken.empty():
            break

        it = m_mapCheatHandler.find(strToken)
        if it != m_mapCheatHandler.end():
            if (self.*(*it).second)(lexer):
                return True


    return False

def OnElapsedTime(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    g_fElapsedWeightValue = atof(strCommand.c_str())

    return True

def OnDump(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    if strCommand == "avatar":
        GetDumpCmdManager().OutputSobObj(GetNtlSLGlobal().GetSobAvatar().GetSerialID())
    elif strCommand == "target":
        GetDumpCmdManager().OutputSobObj(GetNtlSLGlobal().GetSobAvatar().GetTargetID())
    elif strCommand == "regi":
        GetDumpCmdManager().m_hRegisterSerialId = GetNtlSLGlobal().GetSobAvatar().GetTargetID()
    elif strCommand == "unreg":
        GetDumpCmdManager().m_hRegisterSerialId = INVALID_SERIAL_ID
    elif strCommand == "reg":
        strCommand = pLexer.PeekNextToken(None, iLine)
        GetDumpCmdManager().OutputSobObj(atoi(strCommand.c_str()))
    else:
        return False

    return True

def OnDumpToConsole(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    if strCommand == "on":
        GetDumpCmdManager().ActiveDumpTarget(CDumpCmdManager.DUMP_TARGET_CONSOLE, True)
    elif strCommand == "off":
        GetDumpCmdManager().ActiveDumpTarget(CDumpCmdManager.DUMP_TARGET_CONSOLE, False)
    else:
        return False

    return True

def OnDumpToGui(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    if strCommand == "on":
        GetDumpCmdManager().ActiveDumpTarget(CDumpCmdManager.DUMP_TARGET_GUI, True)
    elif strCommand == "off":
        GetDumpCmdManager().ActiveDumpTarget(CDumpCmdManager.DUMP_TARGET_GUI, False)
    else:
        return False

    return True

def OnDumpToFile(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    if strCommand == "on":
        GetAlarmManager().AlarmMessage(L"file dump target on")
        GetDumpCmdManager().ActiveDumpTarget(CDumpCmdManager.DUMP_TARGET_FILE, True)
    elif strCommand == "off":
        GetAlarmManager().AlarmMessage(L"file dump target off")
        GetDumpCmdManager().ActiveDumpTarget(CDumpCmdManager.DUMP_TARGET_FILE, False)
    else:
        return False

    return True

def OnDump_Action(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    if strCommand == "on":
        GetAlarmManager().AlarmMessage(L"action dump on")
        GetDumpCmdManager().ActiveDumpType(DUMP_ACTION, True)
    elif strCommand == "off":
        GetAlarmManager().AlarmMessage(L"action dump off")
        GetDumpCmdManager().ActiveDumpType(DUMP_ACTION, False)
    else:
        return False

    return True

def OnDump_Sob(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    if strCommand == "on":
        GetAlarmManager().AlarmMessage(L"sob create/destroy dump on")
        GetDumpCmdManager().ActiveDumpType(DUMP_SOB_CREATE_DESTROY, True)
    elif strCommand == "off":
        GetAlarmManager().AlarmMessage(L"sob create/destroy dump off")
        GetDumpCmdManager().ActiveDumpType(DUMP_SOB_CREATE_DESTROY, False)
    else:
        return False

    return True

def OnDump_FSM(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    if strCommand == "on":
        GetAlarmManager().AlarmMessage(L"FSM dump on")
        GetDumpCmdManager().ActiveDumpType(DUMP_FSM, True)
    elif strCommand == "off":
        GetAlarmManager().AlarmMessage(L"FSM dump off")
        GetDumpCmdManager().ActiveDumpType(DUMP_FSM, False)
    else:
        return False

    return True

def OnDump_Contents(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    if strCommand == "on":
        GetAlarmManager().AlarmMessage(L"contents dump on")
        GetDumpCmdManager().ActiveDumpType(DUMP_CONTENTS, True)
    elif strCommand == "off":
        GetAlarmManager().AlarmMessage(L"contents dump off")
        GetDumpCmdManager().ActiveDumpType(DUMP_CONTENTS, False)
    else:
        return False

    return True

def OnCompileLua(self, pLexer) -> "RwBool":
    SLLua_Setup()
    return True

def OnRunLua(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    strCommand += "()"

    # lua run
    pLuaState = GetLuaState()
    pLuaState.RunString(strCommand.c_str())

    return True

def OnCAngle(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    g_fCharColliAngle = atof(strCommand.c_str())

    return True

def OnSAngle(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    g_fCharSlippingAngle = atof(strCommand.c_str())

    return True


def OnSpeech(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    #g_fCharSlippingAngle = (RwReal)atof(strCommand.c_str());
    g_uiFlashBalloonWidth = atoi(strCommand.c_str())
    strCommand = pLexer.PeekNextToken(None, iLine)
    g_uiFlashBalloonHeight = atoi(strCommand.c_str())
    return True

def OnResetGui(self, pLexer) -> "RwBool":
    CDboEventGenerator.Debug_for_Developer(DEVELOPER_RESET_GUI)
    return True

def OnKnockdownMatrixDelayTime(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    g_fMatrixDelayTime = atof(strCommand.c_str())

    return True


def OnKnockdownMatrixTime(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    g_fMatrixTime = atof(strCommand.c_str())

    return True


def OnKnockdownMatrixValue(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    g_fMatrixValue = atof(strCommand.c_str())

    return True

def OnKnockdownMatrixCameraLifeTime(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    g_fMatrixCamera = atof(strCommand.c_str())

    return True


def OnPacketLockMsg(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    if strCommand == "on":
        g_bDispPacketLockMsg = True
    elif strCommand == "off":
        g_bDispPacketLockMsg = False

    return True

def OnServerMsg(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    if strCommand == "on":
        g_bDispServerMsg = True
    elif strCommand == "off":
        g_bDispServerMsg = False

    return True


def OnShadow(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    g_byShadowRed = atoi(strCommand.c_str())

    strCommand = pLexer.PeekNextToken(None, iLine)
    g_byShadowGreen = atoi(strCommand.c_str())

    strCommand = pLexer.PeekNextToken(None, iLine)
    g_byShadowBlue = atoi(strCommand.c_str())

    return True

#
# \brief PL단의 캐릭터 스케쥴링 로딩에 쓰일 변수
def OnCharLoadTime(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    g_fCharScheduleTime = atof(strCommand.c_str())

    return True

def OnTest(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    g_fTestVal = atof(strCommand.c_str())

    #/ commercialextend test
    strCommand2 = pLexer.PeekNextToken(iLine, iLine)
    pDialog = GetDialogManager().GetpDialogTEST(strCommand.c_str())
    if pDialog:
        pDialog.Show(True)
        if not strCommand2.empty():
            pExtendDialog = pDialog
            if strCommand2 == "1":
                pExtendDialog.OpenDialog(CCommercialExtendGui.ZENNY_EXTEND, None, 80)
            elif strCommand2 == "2":
                pExtendDialog.OpenDialog(CCommercialExtendGui.NETPY_EXTEND, None, 80)
            elif strCommand2 == "3":
                pExtendDialog.OpenDialog(CCommercialExtendGui.CASH_EXTEND, None, 80)
            elif strCommand2 == "4":
                pExtendDialog.OpenDialog(CCommercialExtendGui.CASH_BUY, None, 80)
    else:
        if strCommand == "1":
            GetAlarmManager().FormattedAlarmMessage("DST_COMMERCIAL_MB_DIRECT_BUY_MSG", False, None, L"test_item", 1000)
        elif strCommand == "2":
            GetAlarmManager().AlarmMessage("DST_COMMERCIAL_MB_ITEM_BUY_MSG")
        elif strCommand == "3":
            GetAlarmManager().AlarmMessage("DST_COMMERCIAL_MB_CAPSULEKIT_ITEM_TERM_EXTENTION")
        elif strCommand == "4":
            GetAlarmManager().AlarmMessage("DST_COMMERCIAL_MB_ITEM_BUY_CONFIRM_MSG")
        elif strCommand == "9":
            GetAlarmManager().AlarmMessage("DST_COMMERCIAL_MB_ITEM_BUY_CONFIRM_MSG")

    return True

def OnTest2(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    g_fTestVal2 = atof(strCommand.c_str())

    return True

def OnTest3(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    g_fTestVal3 = atof(strCommand.c_str())

    return True

def OnTestInfoScrollTime(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    g_nTestVal = atoi(strCommand.c_str())

    return True

def OnTutorialScript(self, pLexer) -> "RwBool":
    pTutorialConcept = CNtlWorldConceptTutorial( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TUTORIAL) )
    if pTutorialConcept == None:
        return True

    pTutorialConcept.LoadScript()

    return True

def OnFlashNotify(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    CDboEventGenerator.FlashNotifyString( strCommand.c_str(), None, False )

    return True


def OnAvatarShowOnOff(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    bShow = atoi(strCommand.c_str())

    pSystemEffect = None

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSobProxy = pSobAvatar.GetSobProxy()

    if bShow:
        if pSystemEffect:
            pSobProxy.RemoveVisualSystemEffectAlpha(pSystemEffect)
            pSystemEffect = None
    else:
        if pSystemEffect:
            pSobProxy.RemoveVisualSystemEffectAlpha(pSystemEffect)

        pSystemEffect = pSobProxy.AddVisualSystemEffectAlphaBlend(0.0, 10000.0, True)

    return True

def OnServerChangeOut(self, pLexer) -> "RwBool":
    CNtlSLEventGenerator.GameServerChangeOut()
    GetNtlSLGlobal().GetSobAvatar().ServerChangeOut()

    return True

def OnLowSpecCharacter(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    bLowSpec = atoi(strCommand.c_str())

    if bLowSpec:
        CNtlPLCharacter.SetSkipSimpleMaterial(False)
    else:
        CNtlPLCharacter.SetSkipSimpleMaterial(True)


    return True

def OnLowSpecEffect(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    bLowSpec = atoi(strCommand.c_str())
    CNtlInstanceEffect.SetLowSpecEnable(bLowSpec)

    return True


def OnLowSpecEffectRatio(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    fLowSpecRatio = atof(strCommand.c_str())
    CNtlInstanceEffect.SetLowSpecRatio(fLowSpecRatio)

    return True



def OnSkipEdge(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    bSkipEdge = atoi(strCommand.c_str())

    if bSkipEdge:
        CNtlPLCharacter.SetSkipEdge(True)
    else:
        CNtlPLCharacter.SetSkipEdge(False)

    return True

def OnSkipTerrain(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    bSkipTerrain = atoi(strCommand.c_str())

    if bSkipTerrain:
        CNtlPLGlobal.m_bWorldTerrainVisible = False
    else:
        CNtlPLGlobal.m_bWorldTerrainVisible = True

    return True

def OnObjectDistance(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    fDist = atof(strCommand.c_str())

    GetNtlPLOptionManager().SetObjectFar(fDist)

    return True

def OnTerrainDistance(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    fDist = atof(strCommand.c_str())

    GetNtlPLOptionManager().SetTerrainFar(fDist)

    return True

def OnRenderMesh(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    bEnable = atoi(strCommand.c_str())
    CNtlInstanceEffect.SetRenderMeshSystem(bEnable)

    return True

def OnRenderDecal(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    bEnable = atoi(strCommand.c_str())
    CNtlInstanceEffect.SetRenderDecalSystem(bEnable)

    return True

def OnRenderWaterSpecular(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    bEnable = atoi(strCommand.c_str())

    GetNtlPLOptionManager().SetWaterSpecular(bEnable)

    return True

def OnRenderTerrainShadow(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    bEnable = atoi(strCommand.c_str())

    GetNtlPLOptionManager().SetTerrainShadow(bEnable)

    return True

def OnWeatherLevel(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    GetNtlPLOptionManager().SetWeatherLevel(atoi(strCommand.c_str()))

    return True

def OnBroadCastPosX(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    g_nBroadCastGuiPosX = atoi(strCommand.c_str())

    return True

def OnMiniNarration(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    uiMiniNarrationIndex = atoi(strCommand.c_str())
    pQuestNarrationTable = API_GetTableContainer().GetQuestNarrationTable()

    pQUEST_NARRATION_TBLDAT = sQUEST_NARRATION_TBLDAT( pQuestNarrationTable.FindData(uiMiniNarrationIndex) )
    if not pQUEST_NARRATION_TBLDAT:
        GetAlarmManager().AlarmMessage(L"Not exist quest narration table")
        return False

    if not pQUEST_NARRATION_TBLDAT.bType:
        GetAlarmManager().AlarmMessage(L"Not exist quest narration table")
        return False

    CNtlSLEventGenerator.BroadMsgNfy_MiniNarration(uiMiniNarrationIndex)

    return True

def OnAnimSyncActive(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    g_bActiveAnimSync = atoi(strCommand.c_str())

    return True

def OnTSReload(self, pLexer) -> "RwBool":
    CNtlSLEventGenerator.ReloadTS()

    return True

def OnDeveloperPreview(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    if strCommand == "on":
        CDboEventGenerator.Debug_for_Developer(DEVELOPER_PREVIEW_OPEN)
    elif strCommand == "off":
        CDboEventGenerator.Debug_for_Developer(DEVELOPER_PREVIEW_CLOSE)
    else:
        return False

    return True

def OnDojo(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand1 = pLexer.PeekNextToken(None, iLine)
    strCommand2 = pLexer.PeekNextToken(iLine, iLine)
    strCommand3 = pLexer.PeekNextToken(iLine, iLine)

    iDojoID = atoi(strCommand1.c_str())
    iDojoLv = atoi(strCommand2.c_str())
    iRefresh = atoi(strCommand3.c_str())

    if iDojoID >= 0 and iDojoLv >= 0:
        EmblemFactor: "sEmblemFactor" = None
        EmblemFactor.byTypeA = 2
        EmblemFactor.byTypeB = 1
        EmblemFactor.byTypeC = 2
        EmblemFactor.byTypeAColor = 1
        EmblemFactor.byTypeBColor = 2
        EmblemFactor.byTypeCColor = 2
        GetSceneManager().GetDojoContainer().SetDojo(iDojoID, iDojoLv, EmblemFactor)
        if iRefresh > 0:
            GetSceneManager().GetDojoContainer().RefreshDojo()
    else:
        return False
    return True

def OnRunAnimSpeedChange(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand1 = pLexer.PeekNextToken(None, iLine)
    fRunAnimSpeed = atof(strCommand1.c_str())

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pMoveableAttr = CNtlSobMoveableAttr(pAvatar.GetSobAttr())
    pMoveableAttr.SetRunAnimSpeed(fRunAnimSpeed)

    return True

def OnCreatePC(self, pLexer) -> "RwBool":
    hSerialId = CNtlSobFactory.AcquireSerailId()

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarAttr = GetNtlSLGlobal().GetSobAvatar().GetSobAttr()

    vPos = pAvatar.GetPosition()
    vDir = pAvatar.GetDirection()

    #////////////////////////////////////////////////////////////////////////
    # Brief 정보 채워 넣기
    #////////////////////////////////////////////////////////////////////////

    sPcBrief: "sPC_BRIEF" = None

    sPcBrief.charId = hSerialId
    sPcBrief.tblidx = pAvatarAttr.GetPcTbl().tblidx
    sPcBrief.bIsAdult = B2b(pAvatarAttr.IsAdult())

    wcscpy_s( sPcBrief.awchName, NTL_MAX_SIZE_CHAR_NAME, L"이름1" )
    wcscpy_s( sPcBrief.wszGuildName, NTL_MAX_SIZE_CHAR_NAME, L"길드1" )

    sPcBrief.sPcShape.byFace = 1
    sPcBrief.sPcShape.byHair = 1
    sPcBrief.sPcShape.byHairColor = 1
    sPcBrief.sPcShape.bySkinColor = 1

    sPcBrief.curLp = 100
    sPcBrief.maxLp = 100
    sPcBrief.wCurEP = 100
    sPcBrief.wMaxEP = 100
    sPcBrief.byLevel = 100

    sPcBrief.fLastRunSpeed = 10.

    for i in range(0, EQUIP_SLOT_TYPE_COUNT):
        sPcBrief.sItemBrief[i].tblidx = INVALID_TBLIDX

    sPcBrief.wAttackSpeedRate = 1

    memset( sPcBrief.sMark, 0xffffffff, len( sPcBrief.sMark ) )

    #sPcBrief.sMarking.byCode = INVALID_MARKING_TYPE;

    memset( sPcBrief.sDogi, 0xffffffff, len( sPcBrief.sDogi ) )

    #////////////////////////////////////////////////////////////////////////
    # State 정보 채워 넣기
    #////////////////////////////////////////////////////////////////////////

    sCharState: "sCHARSTATE" = None

    sCharState.sCharStateBase.bFightMode = False
    sCharState.sCharStateBase.byStateID = CHARSTATE_SPAWNING
    sCharState.sCharStateBase.dwConditionFlag = 0
    sCharState.sCharStateBase.aspectState.sAspectStateBase.byAspectStateId = 0
    sCharState.sCharStateBase.dwStateTime = 0
    sCharState.sCharStateBase.vCurLoc.x = vPos.x
    sCharState.sCharStateBase.vCurLoc.y = vPos.y
    sCharState.sCharStateBase.vCurLoc.z = vPos.z
    sCharState.sCharStateBase.vCurDir.x = vDir.x
    sCharState.sCharStateBase.vCurDir.y = vDir.y
    sCharState.sCharStateBase.vCurDir.z = vDir.z

    return CNtlSLEventGenerator.SobPlayerCreate( SLCLASS_PLAYER, hSerialId, vPos, vDir, sPcBrief, sCharState, True ) ? True : False

def LoadPalette(self, pLexer) -> "RwBool":
    if not Logic_IsDevUser():
        return False

    awcBuffer = [None] * 256  # was WCHAR[256]
    eResult = GetNtlPLPalette().LoadPalette_forDeveloper()

    match eResult:
        case LOAD_RESULT_OK:
            GetAlarmManager().AlarmMessage(L"Success load palette")
            break
        case LOAD_RESULT_FAIL_LOAD_FILE:
            GetAlarmManager().AlarmMessage(L"Error! Not exist Palette.xml file")
            break
        case LOAD_RESULT_NOT_EXIST_PALETTE:
            swprintf_s(awcBuffer, 256, L"Error! Not exist element %s", dPALETTE_EMBLEM_ELEMENT_NAME)
            GetAlarmManager().AlarmMessage(awcBuffer)
            break
        case LOAD_RESULT_LESS_ELEMENT_COUNT:
            swprintf_s(awcBuffer, 256, L"Error! Less element count than %d", dEMBLEM_PALETTE_COUNT)
            GetAlarmManager().AlarmMessage(awcBuffer)
            break
        case LOAD_RESULT_MORE_ELEMENT_COUNT:
            swprintf_s(awcBuffer, 256, L"Error! More element count than %d", dEMBLEM_PALETTE_COUNT)
            GetAlarmManager().AlarmMessage(awcBuffer)
            break
        case _:
            GetAlarmManager().AlarmMessage(L"Error! I have no idea")
            return False

    return True

def ReloadTable(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)

    if strCommand == "worldmap":
        pass  # TODO(snake): port the rest of this
        #CTableFileNameList FileNameList;
        #
        #FileNameList.SetFileName(CTableContainer::TABLE_WORLD_MAP, "Table_Worldmap_Data");

        #API_GetTableContainer()->Reload(CTableContainer::TABLE_FLAG_WORLD_MAP, &FileNameList);

    return True

# RwBool CDBOCheatCommand::OnTestCull(CNtlTokenizer* pLexer)
# {
# 	RwInt32 iLine;
# 	std::string strCommand = pLexer->PeekNextToken(NULL, &iLine);
#
# 	g_fTestVal = (RwReal)atof(strCommand.c_str());
#
#  	CNtlPLCullingScheduling *pCullScheduling = GetNtlPLCullingScheduler();
#  	if(pCullScheduling)
#  	{
#  		pCullScheduling->SetMaxCullAtomicNum(PLENTITY_OBJECT, (RwInt32)g_fTestVal);
#  	}
#
# 	return TRUE;
# }

def OnCrash(self, pLexer) -> "RwBool":
    p = None
    *p = 0

    return True

def OnPerf(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None

    strCommand1 = pLexer.PeekNextToken(None, iLine)
    strCommand2 = pLexer.PeekNextToken(iLine, iLine)
    strCommand3 = pLexer.PeekNextToken(iLine, iLine)
    strCommand4 = pLexer.PeekNextToken(iLine, iLine)
    strCommand5 = pLexer.PeekNextToken(iLine, iLine)

    CNtlSobCharPerfController.s_fStandFrame = not strCommand1.empty() ? atof( strCommand1.c_str() ) : 5.
    CNtlSobCharPerfController.s_fRemainIntervalFrame = not strCommand2.empty() ? atof( strCommand2.c_str() ) : 0.5
    CNtlSobCharPerfController.s_fIncRenderCharPerSec = not strCommand3.empty() ? atof( strCommand3.c_str() ) : 10.
    CNtlSobCharPerfController.s_fDecRenderCharPerSec = not strCommand4.empty() ? atof( strCommand4.c_str() ) : 10.
    CNtlSobCharPerfController.s_fMinRenderChar = not strCommand5.empty() ? atof( strCommand5.c_str() ) : 20.

    return True

def OnDialog(self, pLexer) -> "RwBool":  #/ woosungs_test
    iLine: "RwInt32" = None

    strCommand1 = pLexer.PeekNextToken(None, iLine)
    strCommand2 = pLexer.PeekNextToken(iLine, iLine)
    strCommand3 = pLexer.PeekNextToken(iLine, iLine)

    if not strCommand1.empty():
        if strCommand1 == "mouseover" and not strCommand2.empty():  #/ mouse overed dialog
            if strCommand2 == "dump":  #/ dump  overed dialog info
                pComp = gui.CSetupGUI.m_pGuiManager.GetpGUIManager_Generic().GetMouseOver()
                if pComp:
                    strTemp = "Frm File Path: " + pComp.GetComponent_Generic().m_strPage + "\n"
                    + "Dialog Name: " + pComp.GetComponent_Generic().m_strID + "\n"

                    GetDumpCmdManager().OutputDump(strTemp.c_str())
                    return True
            else:
                return False

        iDialogType = 0  #/ all dialog
        if strCommand1 == "side":  #/ side dialog manager
            strCommand1 = strCommand2
            strCommand2 = strCommand3
            iDialogType = 1  #/ side dialog

        if not strCommand2.empty():
            bOpen = True
            if strCommand2 == "open":
                bOpen = True
            elif strCommand2 == "close":
                bOpen = False
            else:
                return False

            if strCommand1 == "all":
                if 1 == iDialogType:
                    GetSideDialogManager().ShowAllDialogTEST(bOpen)  #/ side
                else:
                    GetDialogManager().ShowAllDialogTEST(bOpen)  #/ side 포함 all
            elif strCommand1 == "inc":
                if bOpen:
                    iLimit = DIALOG_UNKNOWN
                    while iLimit -= 1:
                        m_iCurrOpenedDialogIndex += 1
                        if GetDialogManager().ShowDialogTEST(m_iCurrOpenedDialogIndex, bOpen):
                            return True

                        if DIALOG_UNKNOWN - 1 < m_iCurrOpenedDialogIndex:
                            m_iCurrOpenedDialogIndex = 0
                else:
                    return False
            elif strCommand1 == "dec":
                if bOpen:
                    iLimit = DIALOG_UNKNOWN
                    while iLimit -= 1:
                        m_iCurrOpenedDialogIndex -= 1
                        if GetDialogManager().ShowDialogTEST(m_iCurrOpenedDialogIndex, bOpen):
                            return True

                        if DIALOG_UNKNOWN - 1 < m_iCurrOpenedDialogIndex:
                            m_iCurrOpenedDialogIndex = 0
                else:
                    return False
            elif strCommand1.c_str()[0] <= '9' and strCommand1.c_str()[0] >= '0':  #/ dialog번호로 해당 dialog open(close)
                m_iCurrOpenedDialogIndex = atoi( strCommand1.c_str())
                if DIALOG_UNKNOWN - 1 < m_iCurrOpenedDialogIndex:
                    m_iCurrOpenedDialogIndex = 0

                GetDialogManager().ShowDialogTEST(m_iCurrOpenedDialogIndex, bOpen)
            else:  #/ dialog frm file명으로 open(close)
                pDialog = GetDialogManager().GetpDialogTEST(strCommand1.c_str())
                if pDialog:
                    pDialog.Show(bOpen)


            return True
        else:
            return False
    else:
        {/*
    CDboEventGenerator.OpenTestGui()  #/ open test dialog
    CNtlSLEventGenerator.PopoNotify(GetDisplayStringManager().GetString("DST_SKILL_NOTYFY_UPGRADE_TITLE"), GetDisplayStringManager().GetString("DST_SKILL_NOTYFY_UPGRADE_ALARM"), True, 30.0);*/
    return False

return True

def OnPacketTrace(self, pLexer) -> "RwBool":  #/ woosungs_test
    iLine: "RwInt32" = None

    strCommand1 = pLexer.PeekNextToken(None, iLine)
    strCommand2 = pLexer.PeekNextToken(iLine, iLine)
    strCommand3 = pLexer.PeekNextToken(iLine, iLine)

    if not strCommand1.empty():
        if strCommand1 == "dump":
            if not strCommand2.empty():
                if strCommand2 == "on":
                    if CPacketTracer.GetInstance():
                        CPacketTracer.GetInstance().Activate()
                elif strCommand2 == "off":
                    if CPacketTracer.GetInstance():
                        CPacketTracer.GetInstance().Deactivate()
                else:
                    return False
            else:
                return False
        elif strCommand1 == "range":
            if not strCommand2.empty() and CPacketTracer.GetInstance():
                #/ atoi( strCommand2.c_str())
                if not strCommand3.empty():
                    CPacketTracer.GetInstance().SetRangeOpCode(atoi( strCommand2.c_str()), atoi( strCommand3.c_str()))
                else:
                    CPacketTracer.GetInstance().SetRangeOpCode(atoi( strCommand2.c_str()))
            else:
                return False
        elif strCommand1 == "mode":
            if not strCommand2.empty() and CPacketTracer.GetInstance():
                if strCommand2 == "A" or strCommand2 == "a":
                    CPacketTracer.GetInstance().SetTraceMode(CPacketTracer.CAPTURE_ALL)
                if strCommand2 == "R" or strCommand2 == "r":
                    CPacketTracer.GetInstance().SetTraceMode(CPacketTracer.CAPTURE_RECEIVE)
                if strCommand2 == "S" or strCommand2 == "s":
                    CPacketTracer.GetInstance().SetTraceMode(CPacketTracer.CAPTURE_SEND)
            else:
                return False
        else:
            return False
    else:
        return False

    return True

def OnPlayManySound(self, pLexer) -> "RwBool":
    if False == m_listPlayList.empty():
        GetAlarmManager().AlarmMessage(L"It's already working")
        return False

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    v3Pos = pAvatar.GetPosition()
    char acBuffer[][50] = [ "Effect\\NFI_SKL_TVE_001.wav",
    "Effect\\NFI_SKL_TVE_003.wav",
    "Effect\\NFI_SKL_TVE_004.wav",
    "Effect\\NMY_SKL_TVE_004_U.wav",
    "Effect\\NMY_SKL_TVE_021.wav",
    "Effect\\NMY_SKL_TVE_021_02.wav",
    "Effect\\NMY_SKL_TVE_021_03.wav",
    "Effect\\NMY_SKL_TVE_001.wav",
    "Effect\\NMY_SKL_TVE_018.wav",
    "Effect\\NMY_SKL_TVE_018_S.wav",
    "Effect\\NMY_SKL_TVE_020_02.wav",
    "Effect\\NMY_SKL_TVE_020_03.wav",
    "Effect\\NPC_PGM_TVE_002.wav",
    "Effect\\NPS_SKL_TVE_021.wav",
    "Effect\\NPS_SKL_TVE_021_02.wav",
    "Effect\\NPS_SKL_TVE_023.wav",
    "Effect\\NPS_SKL_TVE_023_S.wav",
    "Effect\\NPS_SKL_TVE_023_U.wav",
    "Effect\\NPS_SKL_TVE_024.wav",
    "Effect\\NSK_SKL_TVE_022.wav",
    "Effect\\NSK_SKL_TVE_026.wav",
    "Effect\\HMY_SKL_TVE_003.wav",
    "Effect\\HMY_SKL_TVE_004_02.wav",
    "Effect\\HMY_SKL_TVE_004_02_U.wav",
    "Effect\\HMY_SKL_TVE_004_03.wav",}

    iPlayCount = 0

    for i in range(0, 25):
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_EFFECT_SOUND
        tSoundParam.pcFileName = acBuffer[i]
        tSoundParam.bLoop = True
        tSoundParam.fXPos = v3Pos.x
        tSoundParam.fYPos = v3Pos.y
        tSoundParam.fZPos = v3Pos.z

        if SOUNDRESULT_OK == GetSoundManager().Play(tSoundParam):
            iPlayCount += 1

        m_listPlayList.push_back(tSoundParam.hHandle)

    awcBuf = L""
    swprintf_s(awcBuf, 64, L"Play Count : %d", iPlayCount)
    GetAlarmManager().AlarmMessage(awcBuf)
    swprintf_s(awcBuf, 64, L"Position  x : %f, y : %f, z : %f", v3Pos.x, v3Pos.y, v3Pos.z)
    GetAlarmManager().AlarmMessage(awcBuf)

    return True

def OnStopManySound(self, pLexer) -> "RwBool":
    if m_listPlayList.empty():
        return False

    for each( SOUND_HANDLE hHandle in m_listPlayList )
    GetSoundManager().Stop(hHandle)

    return True

def OnMinMaxRate(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    fMinMaxRate = atof( strCommand.c_str() )

    CNtlSoundEventGenerator.SendMinMaxRate(fMinMaxRate)

    return True

def OnPlaySound(self, pLexer) -> "RwBool":
    class eParametaType(IntEnum):
        PT_PLAY_TYPE = auto()  # 1 : 2D sound, 2 : 3D sound
        PT_FILE_NAME = auto()  # DBO_Resource\sound 폴더에서만 파일을 찾는다
        PT_POS_X = auto()
        PT_POS_Y = auto()
        PT_POS_Z = auto()
        PT_LOOP = auto()
        PT_VOLUME = auto()
        PT_MIN = auto()
        PT_MAX = auto()

        NUM_PT = auto()

    iLine: "RwInt32" = None
    iParametaType = PT_PLAY_TYPE
    byPlayType = 0xff
    strFileName: "str" = None

    # SoundManager에서의 디폴트 값과 일치시켜서 차후 인자로 받지 않은 것이
    # 있더라도 따로 받은 인자가 무엇무엇인지 검사하지 않고 전부 인자로 넘길 수
    # 있도록 한다
    v3Pos: "RwV3d" = None
    bLoop = False
    fVolume = 1.
    fMin = 10.
    fMax = 50.

    v3Pos.x = 0.
    v3Pos.y = 0.
    v3Pos.z = 0.


    strCommand: "str" = None
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        strCommand = pLexer.PeekNextToken(None, iLine)
        if strCommand.empty():
            break


        if iParametaType == PT_PLAY_TYPE:
            if strCommand.empty():
                return False

            byPlayType = atoi( strCommand.c_str() )
            if byPlayType == 0:
                return False
        elif iParametaType == PT_FILE_NAME:
            strFileName = strCommand

            if byPlayType == 1:
                # 2D Sound
                if not strCommand.empty():
                    tSoundParam: "sNtlSoundPlayParameta" = None
                    tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                    tSoundParam.pcFileName = strCommand.c_str()
                    tSoundParam.bLoop = True
                    tSoundParam.fXPos = v3Pos.x
                    tSoundParam.fYPos = v3Pos.y
                    tSoundParam.fZPos = v3Pos.z

                    GetSoundManager().Play(tSoundParam)

                    m_hSound = tSoundParam.hHandle
                    return True

                return False
        elif iParametaType == PT_POS_X:
            if strCommand == "-":
                strCommand = pLexer.PeekNextToken(None, iLine)
                v3Pos.x = atof( strCommand.c_str() ) * -1.
            else:
                v3Pos.x = atof( strCommand.c_str() )

            if v3Pos.x == 0:
                return False
        elif iParametaType == PT_POS_Y:
            if strCommand == "-":
                strCommand = pLexer.PeekNextToken(None, iLine)
                v3Pos.y = atof( strCommand.c_str() ) * -1.
            else:
                v3Pos.y = atof( strCommand.c_str() )

            if v3Pos.y == 0:
                return False
        elif iParametaType == PT_POS_Z:
            if strCommand == "-":
                strCommand = pLexer.PeekNextToken(None, iLine)
                v3Pos.z = atof( strCommand.c_str() ) * -1.
            else:
                v3Pos.z = atof( strCommand.c_str() )

            if v3Pos.z == 0:
                return False
        elif iParametaType == PT_LOOP:
            if strCommand.compare("1"):
                bLoop = True
        elif iParametaType == PT_VOLUME:
            fVolume = atof( strCommand.c_str() )

            if fVolume == 0:
                return False
        elif iParametaType == PT_MIN:
            if strCommand == "-":
                strCommand = pLexer.PeekNextToken(None, iLine)
                fMin = atof( strCommand.c_str() ) * -1.
            else:
                fMin = atof( strCommand.c_str() )

            if fMin == 0:
                return False
        elif iParametaType == PT_MAX:
            if strCommand == "-":
                strCommand = pLexer.PeekNextToken(None, iLine)
                fMax = atof( strCommand.c_str() ) * -1.
            else:
                fMax = atof( strCommand.c_str() )

            if fMax == 0:
                return False

        iParametaType += 1

        if iParametaType == NUM_PT:
            iParametaType -= 1
            break

    if byPlayType == 2:
        # 3D Sound
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_EFFECT_SOUND
        tSoundParam.pcFileName = strFileName.c_str()
        tSoundParam.bLoop = bLoop
        tSoundParam.fVolume = fVolume
        tSoundParam.fXPos = v3Pos.x
        tSoundParam.fYPos = v3Pos.y
        tSoundParam.fZPos = v3Pos.z
        tSoundParam.fMinDistance = fMin
        tSoundParam.fMaxDistance = fMax

        GetSoundManager().Play(tSoundParam)

        m_hSound = tSoundParam.hHandle

        return True

    return False

def OnStopSound(self, pLexer) -> "RwBool":
    if m_hSound != INVALID_SOUND_HANDLE:
        GetSoundManager().Stop(m_hSound)

    return True

def OnShareBGMRate(self, pLexer) -> "RwBool":
    iLine: "RwInt32" = None
    strCommand = pLexer.PeekNextToken(None, iLine)
    fPlayRate = atof( strCommand.c_str() )

    CNtlSoundEventGenerator.SendShareBGM_PlayRate(fPlayRate)

    return True

def OnDestMove(self, pLexer) -> "RwBool":
    pPathList = None

    pFile = None
    fopen_s(pFile, "destmove.txt", "rt" )

    if pFile:
        nCnt: "int" = None

        fscanf( pFile, "%d ", nCnt )

        pPathList = RwV3d[nCnt]

        pAvatar = GetNtlSLGlobal().GetSobAvatar()

        vCurPos = pAvatar.GetPosition()

        for i in range(0, nCnt):
            RwReal fX, fY

            fscanf_s( pFile, "%f ", pPathList[i].x )
            fscanf_s( pFile, "%f ", pPathList[i].z )

            pPathList[i].y = vCurPos.y + 1.

        fclose( pFile )

        if pPathList:
            CNtlSLEventGenerator.SobDestMove( pAvatar.GetSerialID(), NTL_MOVE_FLAG_RUN, vCurPos, pPathList[0], 0, nCnt, pPathList )

            del pPathList

    return True
