# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBNewsGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBNewsGui.h` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TBNewsGui.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 10. 21
# Abstract		: DBO 천하제일 무도회 소식지 리뉴얼
#
# Desc         :

# #ifndef __TBNEWSGUI_H__  (preprocessor? i barely know her)
__TBNEWSGUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# 천하제일 무도회 GUI 스크립트 파일
dTBNEWS_SCRIPT_FILE_FOLDER = L"script\\tenkaichibudokai\\"
dTBNEWS_GUI_FRAMEWORK_FILE = "gui\\TBNewsGui.frm"
dTBNEWS_GUI_SURFACE_FILE = "gui\\TBNewsGui.srf"

# 천하제일 무도회의 스크롤 되는 스태틱 박스의 갯수
dTBNEWS_INFO_BOX_NUMS = 2

# 천하제일 무도회 스크롤 박스의 최소 크기
dTBNEWS_INFO_BOX_MIN_WIDTH = 245

# 천하제일 무도회 스크롤 박스의 간격
dTBNEWS_INFO_BOX_MARGIN = 10

#
# \ingroup client
# \brief 천하제일 무도회 소식지 GUI
class CTBNewsGui(CNtlPLGui, RWS.CEventHandler):
    class eNewsType(IntEnum):
        TYPE_INDIVIDIAUL = 0  #/< 개인전 소식지
        TYPE_TEAM = auto()  #/< 팀전 소식지

        TYPE_NUMS = auto()
        INVALID_TYPE = 0xFF

    class eStaticInfo(IntEnum):
        INFO_STATE = 0  #/< 개인의 참가 정보
        INFO_INDITIME = auto()  #/< 개인전 시간 정보
        INFO_TEAMTIME = auto()  #/< 파티전 시간 정보

        INFO_NUMS = auto()
        INVALID_INFO = 0xFF

    class eTextLine(IntEnum):
        TL_1 = 0
        TL_2 = auto()
        TL_3 = auto()
        TL_4 = auto()

        TL_NUMS = auto()

    class eNoticeType(IntEnum):
        NIT_STATE_GUIDE = auto()
        NIT_STATE_END = auto()

        NIT_NUMS = auto()
        INVALID_NIT = 0xFF

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> None: ...

    # public:  (we are all consenting adults here)
    def UpdateInterface(self) -> None: ...
    def SetNews(self, byIndiMatchState, byTeamMatchState) -> None: ...
    def SetMatchNotice(self, byIndiMatchState, byTeamMatchState) -> None: ...
    def SetPrizeText(self, eNitType, byMatchType, pComponent, awcWinner, awcSecondWinner) -> None: ...
    def UpdateNoticeImage(self, eNitType) -> None: ...
    def UpdateButtons(self) -> None: ...

    def OnClickedBtnClose(self, pComponent) -> None: ...
    def OnClickedBtnSoloRequest(self, pComponent) -> None: ...
    def OnClickedBtnPartyRequest(self, pComponent) -> None: ...
    def OnClickedBtnLicense(self, pComponent) -> None: ...
    def OnClickedBtnTournenment(self, pComponent) -> None: ...

    # Info
    # public:  (we are all consenting adults here)
    def InitInfoBox(self) -> None: ...
    def GetNextStepString(self, byMatchType) -> "WCHAR": ...  #/< 다음 상태에 대한 메시지 출력
    def SetInfoBox(self, byInfoBoxNum, pStbInfoBox) -> None: ...
    def UpdateInstanceInfo(self) -> None: ...


    # protected:  (we are all consenting adults here)
    self.m_pStbTitle: "gui.CStaticBox" = None  #/< 소식지의 이름
    self.m_pStbHeadLine: "gui.CStaticBox" = None  #/< 소식지의 HeadLine
    self.m_pStbNewsMark: "gui.CStaticBox" = None  #/< 소식지의 Mark

    self.m_pPnlImage: "gui.CPanel" = None  #/< 소식지에 삽일된 이미지
    self.m_pHtmlNews: "gui.CHtmlBox" = None  #/< 소식지가 출력될 Html 박스

    self.m_pStbNoticeText = [None] * TL_NUMS  # was gui.CStaticBox[TL_NUMS]  #/< 소식지의 출력될 텍스트들

    self.m_pBtnClose: "gui.CButton" = None  #/< 닫기 버튼
    self.m_pBtnSoloRequest: "gui.CButton" = None  #/< 개인전 신청하기 의 버튼
    self.m_pBtnPartyRequest: "gui.CButton" = None  #/< 파티전 신청하기 의 버튼
    self.m_pBtnLicense: "gui.CButton" = None  #/< 접수증의 버튼
    self.m_pBtnTournement: "gui.CButton" = None  #/< 대진표의 버튼

    # Scroll infotext
    self.m_pDlgInfo: "gui.CDialog" = None  #/< Clipping 되는 dialog
    self.m_paStbInfoBox = [None] * dTBNEWS_INFO_BOX_NUMS  # was gui.CStaticBox[dTBNEWS_INFO_BOX_NUMS]
    self.m_aBoxPresentInfo = [None] * dTBNEWS_INFO_BOX_NUMS  # was RwUInt8[dTBNEWS_INFO_BOX_NUMS]
    self.m_fBoxPresentPosX = [None] * dTBNEWS_INFO_BOX_NUMS  # was RwReal[dTBNEWS_INFO_BOX_NUMS]

    self.m_byCurFirstBox: "RwUInt8" = None  #/< 현재 앞서고 있는 박스의 번호

    # Slot
    self.m_slotClickedBtnClose: "gui.CSlot" = None
    self.m_slotClickedBtnSoloRequest: "gui.CSlot" = None
    self.m_slotClickedBtnPartyRequest: "gui.CSlot" = None
    self.m_slotClickedBtnLicense: "gui.CSlot" = None
    self.m_slotClickedBtnTournement: "gui.CSlot" = None

    self.m_bMudosaUpdate: "RwBool" = None
    self.m_uiMudosaReaminTime: "RwUInt32" = None

# #endif//__TBNEWS_GUI_H__
