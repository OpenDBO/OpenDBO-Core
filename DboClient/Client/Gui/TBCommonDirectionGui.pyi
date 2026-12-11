# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBCommonDirectionGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBCommonDirectionGui.h` (326 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: TBCommonDirectionGui.h
# Desc: 천하제일 무도회 공통 연출 Gui
#
# 2008.09.17 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __TB_COMMON_DIRECTION_GUI_H__  (preprocessor? i barely know her)
__TB_COMMON_DIRECTION_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlParty import *  # noqa: F403 (it is fine)

TB_DIRECT_BASIS_WIDTH = 1024
TB_DIRECT_BASIS_HEIGHT = 768

#! Struct
@dataclass  # was a struct
class stCOMMONINFO:
    def __init__(self, FALSE):
        pass

    self.bValid: "RwBool" = None

    def Valid(self, valid) -> "VOID":
        bValid = valid
    def IsValid(self, arg1) -> "RwBool":
        return bValid

    def SizePosCalculation(self, pComponent, rtOriginal, nScreenWidth, nScreenHeight, bResize=False) -> "VOID": ...

@dataclass  # was a struct
class stSCROLLINFO(stCOMMONINFO):
    def __init__(self, NULL):
        pass

    self.pflaScroll: "gui.CFlash" = None
    self.phtmlText: "gui.CHtmlBox" = None
    self.rtOriginalScroll: "CRectangle" = None

    self.slotScrollMovieEnd: "gui.CSlot" = None
    self.slotScrollFSCallBack: "gui.CSlot" = None
    self.slotHtmlPageDone: "gui.CSlot" = None

    def Create(self, pScroll, pText) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...
    def Update(self, fElapsedTime) -> "VOID": ...
    def StartMovie(self, arg1) -> "VOID": ...
    def EndMovie(self, arg1) -> "VOID": ...
    def SetHtmlText(self, szHtmlFileName) -> "VOID": ...
    def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    def OnScrollMovieEnd(self, pComponent) -> "VOID": ...
    def OnScrollFSCallBack(self, szCommand, szArgs) -> "VOID": ...
    def OnScrollPageDone(self, nPage) -> "VOID": ...

@dataclass  # was a struct
class stONELINE(stCOMMONINFO):
    def __init__(self, xFF):
        pass

    self.pflaFirst: "gui.CFlash" = None
    self.rtOriginalFirst: "CRectangle" = None
    self.byObjectID: "RwUInt8" = None

    self.slotFirstMovieEnd: "gui.CSlot" = None

    def Create(self, pFirst) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...
    def LoadFlash(self, szFirst, byID) -> "VOID": ...
    def Update(self, fElapsedTime) -> "VOID": ...
    def StartMovie(self, arg1) -> "VOID": ...
    def EndMovie(self, arg1) -> "VOID": ...
    def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    def OnFirstMovieEnd(self, pComponent) -> "VOID": ...

@dataclass  # was a struct
class stTWOLINE(stCOMMONINFO):
    def __init__(self, FALSE):
        pass

    self.pflaFirst: "gui.CFlash" = None
    self.pflaSecond: "gui.CFlash" = None
    self.rtOriginalFirst: "CRectangle" = None
    self.rtOriginalSecond: "CRectangle" = None
    self.byObjectID: "RwUInt8" = None
    self.bAutoFoward: "RwBool" = None

    self.slotFirstMovieEnd: "gui.CSlot" = None
    self.slotSecondMovieEnd: "gui.CSlot" = None

    def Create(self, pFirst, pSecond) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...
    def LoadFlash(self, szFirst, szSecond, byID, autoFoward) -> "VOID": ...
    def Update(self, fElapsedTime) -> "VOID": ...
    def StartFirstMovie(self, arg1) -> "VOID": ...
    def StartSecondMovie(self, arg1) -> "VOID": ...
    def EndMovie(self, arg1) -> "VOID": ...
    def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    def OnFirstMovieEnd(self, pComponent) -> "VOID": ...
    def OnSecondMovieEnd(self, pComponent) -> "VOID": ...

class CTBCommonDirectionGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Constructor and Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Update(self, fElapsed) -> "VOID": ...

    #! Attibutes

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    #! Implementation

    def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    #! Variables
    #stSCROLLINFO		m_stScroll;
    self.m_stOneLine: "stONELINE" = None
    self.m_stTwoLine: "stTWOLINE" = None

@dataclass  # was a struct
class stCOMMONMEMBERINFO:
    def __init__(self, NULL):
        pass
    def __del__(self, arg1): ...

    self.pDialog: "gui.CDialog" = None

    @abstractmethod
    def Create(self, pParent) -> "VOID": ...
    @abstractmethod
    def SetBluePos(self, arg1) -> "VOID": ...
    @abstractmethod
    def SetRedPos(self, arg1) -> "VOID": ...
    def Show(self, bShow) -> "VOID": ...

stTBudokaiMember = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class stINDIVIDUALINFO(stCOMMONMEMBERINFO):
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    self.pstbName: "gui.CStaticBox" = None
    self.pstbLevel: "gui.CStaticBox" = None
    self.pstbLevelValue: "gui.CStaticBox" = None
    self.pstbBattleRecord: "gui.CStaticBox" = None
    self.pstbBattleRecordValue: "gui.CStaticBox" = None
    self.pstbGuildName: "gui.CStaticBox" = None
    self.pstbGuildNameValue: "gui.CStaticBox" = None
    self.ppnlClass: "gui.CPanel" = None

    def Create(self, pParent) -> "VOID": ...
    def SetBluePos(self, arg1) -> "VOID": ...
    def SetRedPos(self, arg1) -> "VOID": ...
    def SetData(self, pMember) -> "VOID": ...

@dataclass  # was a struct
class stPARTYMEMBERITEM:
    def __init__(self, arg1): ...

    self.pItemDialog: "gui.CDialog" = None
    self.ppnlClass: "gui.CPanel" = None
    self.pstbName: "gui.CStaticBox" = None
    self.pstbLevel: "gui.CStaticBox" = None
    self.pstbRankPoint: "gui.CStaticBox" = None

    def Create(self, pParent) -> "VOID": ...
    def SetPos(self, byIndex) -> "VOID": ...
    def SetData(self, pMember) -> "VOID": ...
    def Show(self, bShow) -> "VOID": ...

stTBudokaiTeam = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class stPARTYINFO(stCOMMONMEMBERINFO):
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    self.aPartyMemberItem = [None] * NTL_MAX_MEMBER_IN_PARTY  # was stPARTYMEMBERITEM[NTL_MAX_MEMBER_IN_PARTY]

    def Create(self, pParent) -> "VOID": ...
    def SetBluePos(self, arg1) -> "VOID": ...
    def SetRedPos(self, arg1) -> "VOID": ...

#! Struct
@dataclass  # was a struct
class stMEMBERINFO(stCOMMONINFO):
    def __init__(self, FALSE):
        pass
    def __del__(self, arg1): ...

    self.pflaTeam: "gui.CFlash" = None
    self.rtOriginalTeam: "CRectangle" = None

    self.pMemberInfo: "stCOMMONMEMBERINFO" = None

    self.bParty: "RwBool" = None

    self.slotMovieEnd: "gui.CSlot" = None
    self.slotFSCallBack: "gui.CSlot" = None

    def Create(self, pTeam) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...
    def LoadFlash(self, szFile) -> "VOID": ...
    def SetMemberInfo(self, pInfo) -> "VOID": ...
    def Update(self, fElapsedTime) -> "VOID": ...
    def StartMovie(self, arg1) -> "VOID": ...
    def EndMovie(self, arg1) -> "VOID": ...
    def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    def OnMovieEnd(self, pComponent) -> "VOID": ...
    def OnFSCallBack(self, szCommand, szArgs) -> "VOID": ...

@dataclass  # was a struct
class stSCOREINFO(stCOMMONINFO):
    def __init__(self, NULL):
        pass

    self.pflaScore: "gui.CFlash" = None
    self.rtOriginalScore: "CRectangle" = None

    def Create(self, pScore) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...
    def LoadFlash(self, szFile) -> "VOID": ...
    def Update(self, fElapsedTime) -> "VOID": ...
    def StartMovie(self, arg1) -> "VOID": ...
    def EndMovie(self, arg1) -> "VOID": ...
    def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...
    def SetScore(self, nBlue, nRed) -> "VOID": ...

class CTBMainCommonDirectionGui(CTBCommonDirectionGui):
    # public:  (we are all consenting adults here)
    #! Constructor and Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Update(self, fElapsed) -> "VOID": ...

    #! Attibutes

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    #! Implementation
    def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    #! Variables
    self.m_stBlueMember: "stMEMBERINFO" = None
    self.m_stRedMember: "stMEMBERINFO" = None
    self.m_stScore: "stSCOREINFO" = None

class CTBFlashName:
    # public:  (we are all consenting adults here)
    #! Destructor
    def __del__(self, arg1):
        pass

    #! Access
    def GetInstance(self, arg1) -> "CTBFlashName":
        instance: "CTBFlashName" = None
        return &instance

    #! Functions
    def GetWait(self, arg1) -> "RwChar":
        return "TB_Pleasewait.swf"
    def GetDepth(self, byDepth) -> "RwChar": ...
    def GetWin(self, arg1) -> "RwChar":
        return "TB_Win.swf"
    def GetLose(self, arg1) -> "RwChar":
        return "TB_Lose.swf"
    def GetDraw(self, arg1) -> "RwChar":
        return "TB_Draw.swf"
    def GetScroll(self, arg1) -> "RwChar":
        return "TB_Scroll.swf"
    def GetReady(self, arg1) -> "RwChar":
        return "TB_Ready.swf"
    def GetStart(self, arg1) -> "RwChar":
        return "TB_Start.swf"
    def GetTitle(self, arg1) -> "RwChar":
        return "TB_Title.swf"

    def GetPreliminary(self, arg1) -> "RwChar":
        return "TB_Preliminary.swf"
    def GetPreliminaryEnd(self, arg1) -> "RwChar":
        return "TB_Preliminary_End.swf"
    def GetWinner(self, arg1) -> "RwChar":
        return "TB_TheWinner.swf"

    def GetNormalRound(self, byRound) -> "RwChar": ...
    def GetNormalRoundStart(self, arg1) -> "RwChar":
        return "TB_Normal_Round_start.swf"
    def GetNormalBlueTitle(self, arg1) -> "RwChar":
        return "TB_Normal_Title_Blue.swf"
    def GetNormalRedTitle(self, arg1) -> "RwChar":
        return "TB_Normal_Title_Red.swf"
    def GetNormalCounter(self, arg1) -> "RwChar":
        return "TB_Normal_Round_Counter.swf"

    def GetSpecialRound(self, byRound) -> "RwChar": ...
    def GetSpecialRoundStart(self, arg1) -> "RwChar":
        return "TB_Special_Round_start.swf"
    def GetSpecialBlueTitle(self, arg1) -> "RwChar":
        return "TB_Special_Title_Blue.swf"
    def GetSpecialRedTitle(self, arg1) -> "RwChar":
        return "TB_Special_Title_Red.swf"
    def GetSpecialPartyKameTitle(self, arg1) -> "RwChar":
        return "TB_Special_PartyInfo_Blue.swf"
    def GetSpecialPartyTsuruTitle(self, arg1) -> "RwChar":
        return "TB_Special_PartyInfo_Red.swf"
    def GetSpecialCounter(self, arg1) -> "RwChar":
        return "TB_Special_Round_Counter.swf"

    def GetFirstPrize(self, arg1) -> "RwChar":
        return "TB_First_Prize.swf"
    def GetSecondPrize(self, arg1) -> "RwChar":
        return "TB_Second_Prize.swf"
    def Get34Prize(self, arg1) -> "RwChar":
        return "TB_34_Prize.swf"

    def GetLuaPreFinal(self, arg1) -> "RwChar":
        return "Tenkaichi_preFinal()"
    def GetLuaFinal(self, arg1) -> "RwChar":
        return "Tenkaichi_Final()"
    def GetLuaAward(self, arg1) -> "RwChar":
        return "Tenkaichi_AwardingPrizes()"

    def GetLuaBlueTeamInfoCallBack(self, arg1) -> "RwChar":
        return "TurtleTeamInfoGui"
    def GetLuaRedTeamInfoCallBack(self, arg1) -> "RwChar":
        return "CraneTeamInfoGui"
    def GetLuaAwardInfoCallBack(self, arg1) -> "RwChar":
        return "AwardInfoGui"

    # private:  (we are all consenting adults here)
    def __init__(self, arg1):
        pass

def GetTBFlashName(arg0) -> "CTBFlashName":
    return CTBFlashName.GetInstance()

# #endif //__TB_MAJOR_DIRECTION_GUI_H__
