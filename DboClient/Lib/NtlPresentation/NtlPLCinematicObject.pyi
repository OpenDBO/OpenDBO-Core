# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCinematicObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCinematicObject.h` (195 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: CinematicObject.h
# Desc: CinematicObject
#
# 2007.08.2 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __NTL_PL_CINEMATIC_OBJECT_H__  (preprocessor? i barely know her)
__NTL_PL_CINEMATIC_OBJECT_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlCallbackWidget import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

CINEMATIC_MOVETIME = 1.0
CINEMATIC_TEXT_NORMALAPPEARTIME = 1.0
CINEMATIC_TEXT_APPEARTIME = 0.2
CINEMATIC_DEFAULT_WIDTH = 1024
CINEMATIC_DEFAULT_HEIGHT = 768

CINEMATIC_MAX_PC_SELECT = 4

class CNtlPLCinematicFlash:
    # public:  (we are all consenting adults here)
    def __init__(self, rtPos, pParent, pFilename): ...
    def __del__(self, arg1): ...

    def Update(self, fElapsedTime) -> "RwBool": ...

    def GetFlashObject(self, arg1) -> "gui.CFlash":
        return m_pFlash

    # protected:  (we are all consenting adults here)
    self.m_pFlash: "gui.CFlash" = None

class CNtlPLCinematicObject(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enum
    class BALLOONTYPE(IntEnum):
        BALLOON_TYPE_NORMAL = auto()
        BALLOON_TYPE_BOMB = auto()
    class TEXTDISPLAYTYPE(IntEnum):
        TEXT_NORMAL = auto()
        TEXT_HTML = auto()

    #! Destructor
    def __del__(self, arg1): ...

    def CreateInstance(self, arg1) -> "RwBool": ...
    def DeleteInstance(self, arg1) -> "VOID": ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsedTime) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def HandleEvents(self, msg) -> "VOID": ...

    #! Access
    def GetInstance(self, arg1) -> "CNtlPLCinematicObject":
        return m_pInstance

    def GetImageFrame(self, arg1) -> "gui.CFrame":
        return m_pImageFrame
    def GetFlashPanel(self, arg1) -> "gui.CPanel":
        return m_pCinematicBack
    def GetBalloon(self, arg1) -> "gui.CDialog":
        return m_pBalloon
    def GetHtmlText(self, arg1) -> "gui.CHtmlBox":
        return m_pHtmlText
    def GetText(self, arg1) -> "gui.CStaticBox":
        return m_pText

    def GetPCFrame(self, arg1) -> "gui.CDialog":
        return m_pfrmPCFrame
    def GetPCMessage(self, arg1) -> "gui.CHtmlBox":
        return m_phtmlPCMessage

    def GetPCPCName(self, arg1) -> "gui.CStaticBox":
        return m_pstbPCName
    def GetPCSelect(self, byIndex) -> "gui.CButton": ...
    def GetPCSelectFocus(self, arg1) -> "gui.CPanel":
        return m_ppnlPCSelectFocus
    def GetPCSelectValue(self, arg1) -> "RwUInt8":
        return m_byPCSelect

    def GetSkipHintText(self) -> "gui.CStaticBox":
        return m_pstbCanSkipHint
    def GetSkippedText(self) -> "gui.COutputBox":
        return m_pstbNameSkipped

    def CinematicFadeIn(self, bAlpha, bDirect) -> "VOID": ...
    def CinematicFadeOut(self, bAlpha, bDirect) -> "VOID": ...
    def CinematicBackFadeIn(self, bDirect, fCurrentTime=0.0) -> "VOID": ...
    def CinematicBackFadeOut(self, bDirect, fCurrentTime=0.0) -> "VOID": ...
    def IsCinematicShow(self, arg1) -> "RwBool": ...

    def SetBalloonType(self, eBalloonType) -> "VOID": ...
    def SetImageTexture(self, pFilename) -> "RwBool": ...
    def SetImageTexture(self, szPrefix, eState) -> "RwBool": ...
    def SetImageAlpha(self, bAlpha) -> "VOID": ...
    def ShowImage(self, bShow) -> "VOID": ...
    def SetStaticText(self, pText) -> "VOID": ...
    def SetHtmlText(self, pText, nSize) -> "VOID": ...
    def SetName(self, pName) -> "VOID": ...

    def SetFocusOnNPCBar(self, bFocusOnNPC) -> "VOID": ...

    def SetPCMessage(self, pText, nSize) -> "VOID": ...
    def SetPCName(self, pName) -> "VOID": ...
    def SetPCSelect(self, byIndex, strText) -> "VOID": ...
    def SetPCSelectValue(self, byIndex) -> "VOID": ...
    def SetPCSelectRegion(self, byTotalCount, byPCSelectRegionHeight, bShowProc) -> "VOID": ...
    def DisableAllPCSelect(self, arg1) -> "VOID": ...

    def AddFlashObject(self, pFlash) -> "VOID": ...  # 반드시 New로 생성해서 넘겨야함.
    def DeleteAllFlashObject(self, arg1) -> "VOID": ...
    def IsFlashObjectUpdated(self, arg1) -> "RwBool": ...

    def GetCinematicCurrentTime(self, arg1) -> "RwReal":
        return m_fCurrentTime
    def SetCinematicCurrentTime(self, fCurrentTime) -> "VOID":
        m_fCurrentTime = fCurrentTime
    def ResetCinematicCurrentTime(self, arg1) -> "VOID":
        m_fCurrentTime = 0.0

    #! Operation
    # template<class CallbackClass>  (duck typing has entered the chat)
    def LinkUpdateCallBack(self, cbclass, uintptr_t) -> "VOID": ...
    def UnLinkUpdateCallBack(self, arg1) -> "VOID":
        NTL_DELETE( m_pUpdateCallback )

    def InitShowSetting(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def FitSizeToScreen(self, nWidth, nHeight) -> "VOID": ...

    def LoadImageTexture(self, pFilename) -> "RwBool": ...
    def UnloadImageTexture(self, arg1) -> "VOID": ...

    #! CallBack
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    #! Variable
    self.m_fCurrentTime: "RwReal" = None

    self.m_nCinematicUpperInPosY: "RwInt32" = None
    self.m_nCinematicUpperOutPosY: "RwInt32" = None
    self.m_nCinematicLowerInPosY: "RwInt32" = None
    self.m_nCinematicLowerOutPosY: "RwInt32" = None

    self.m_eBalloonType: "RwInt32" = None

    self.m_pCinematicBack: "gui.CPanel" = None
    self.m_pCinematicUpper: "gui.CPanel" = None
    self.m_pCinematicLower: "gui.CPanel" = None
    self.m_pBalloon: "gui.CDialog" = None
    self.m_pHtmlText: "gui.CHtmlBox" = None
    self.m_pText: "gui.CStaticBox" = None
    self.m_pNameBox: "gui.CDialog" = None
    self.m_pName: "gui.CStaticBox" = None

    self.m_pImageFrame: "gui.CFrame" = None

    self.m_surImage: "gui.CSurface" = None
    self.m_bShowImage: "RwBool" = None

    self.m_pfrmPCFrame: "gui.CDialog" = None
    self.m_phtmlPCMessage: "gui.CHtmlBox" = None

    self.m_pdlgPCNameBar: "gui.CDialog" = None
    self.m_pstbPCName: "gui.CStaticBox" = None
    self.m_pbtnPCSelect = [None] * CINEMATIC_MAX_PC_SELECT  # was gui.CButton[CINEMATIC_MAX_PC_SELECT]
    self.m_ppnlPCSelectFocus: "gui.CPanel" = None
    self.m_byPCSelect: "RwUInt8" = None
    self.m_byPCSelectCount: "RwUInt8" = None

    self.m_pstbCanSkipHint: "gui.CStaticBox" = None
    self.m_pstbNameSkipped: "gui.COutputBox" = None

    list m_vecFlash

    self.m_pUpdateCallback: "CNtlCallbackParam1" = None

    self.m_pInstance: "CNtlPLCinematicObject" = None

    #! Constructor
    def __init__(self, arg1): ...
    def __init__(self, pName): ...

# template<class CallbackClass>  (duck typing has entered the chat)
def LinkUpdateCallBack(self, cbclass, uiElapsedTime) -> "VOID":
    UnLinkUpdateCallBack()
    m_pUpdateCallback = NTL_NEW CNtlCallbackWidget1<CallbackClass>( cbclass, callback )

def GetNtlPLCinematicObject(arg0) -> "CNtlPLCinematicObject":
    return CNtlPLCinematicObject.GetInstance()

# #endif
