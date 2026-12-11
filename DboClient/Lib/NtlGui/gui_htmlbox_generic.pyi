# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_htmlbox_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_htmlbox_generic.h` (271 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_HTMLBOX_GENERIC_H__  (preprocessor? i barely know her)
__GUI_HTMLBOX_GENERIC_H__ = True

from gui_htmlbox import *  # noqa: F403 (it is fine)
from gui_htmlbox_item import *  # noqa: F403 (it is fine)

START_GUI

# HTML ITEM 갯수를 정의
MAX_HTML_ITEM = 1000
MAX_HTML_ITEM_ALIGN = 100
HTML_LINE_INTERVAL = 5 ///< 라인당 간격을 Define으로 정의(기본)

#
# \brief Link 되는 영역을 저장하고 있는다.
@dataclass  # was a struct
class sLinkRect:
    self.pLinkItem: "CHtml_LinkItem" = None  #/< 링크 아이템
    self.rectArea: "CRectangle" = None  #/< 계산될 영역( 스크롤, 페이지 포함 )

# Callback
# typedef VOID (*HtmlLinkTagFunc)(gui::CComponent* pComponent, BYTE byType, UINT32 uiIndex, std::wstring& strFilename)

# 전방선언
CHtmlDoc = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup client
# \brief RowHtml_Item 클래스는 Html에서 각 행을 담고 있는 Item들이다.
class CRowHtml_Item:
    # public:  (we are all consenting adults here)

    def __init__(self, nCurrIdx, rtClient, bFixedTopDown, nLineIntervalY): ...
    def __del__(self): ...

    def ItemDisposition(self, pItem, nLineIntervalY) -> "CHtml_Item": ...
    def ItemFinishDisposition(self, arg1) -> "VOID": ...
    def ItemTBCSorting(self, arg1) -> "VOID": ...

    def OnPrePaint(self, nOffsetX, nOffsetY, rtPaint, pTexture, dwAlign) -> "VOID": ...
    def OnPaint(self, rtScreen) -> "VOID": ...
    def OnBackPaint(self, rtScreen) -> "VOID": ...
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...

    def Update(self, fElasped) -> "VOID": ...

    def IsFull(self, arg1) -> "BOOL": ...
    def IsEmpty(self, arg1) -> "BOOL": ...
    def GetArea(self, arg1) -> "CRectangle": ...
    def GetAreaHeight(self, arg1) -> "INT": ...
    def GetCurrentIndex(self, arg1) -> "INT": ...
    def GetItemCount(self, arg1) -> "INT": ...

    # 리스트에 현재 가지고 있는 string 아이템의 모든 글자 크기를 기록한다.
    def GetItemRect(self, list) -> "VOID": ...
    def GetLinkRect(self, list) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def GetAlignOffsetX(self, dwAlign, nClipWidth, nItemWidth) -> "INT": ...
    def GetChildRowHtmlWidth(self, arg1) -> "INT": ...
    def GetChildRowHtmlHeight(self, nLineIntervalY) -> "INT": ...

    # private:  (we are all consenting adults here)
    self.m_nCurrIdx: "INT" = None  #/< 현재 Index ( Line Index )
    self.m_nLineIntervalY: "INT" = None  #/< Item 당 Y 간격
    self.m_bFull: "BOOL" = None  #/< 현재 Row가 꽉 찼는지의 여부
    self.m_bFixedTopDown: "BOOL" = None
    self.m_rtClipping: "CRectangle" = None
    self.m_rtArea: "CRectangle" = None
    self.m_rtCurrArea: "CRectangle" = None
    self.m_dwWarpAlign: "DWORD" = None
    list m_listItems
    list m_listRowHtmlItem

#
# \ingroup client
# \brief HtmlBox가 사용할 수 있는 Generic 속성들
class CHtmlBox_Generic:
    # public:  (we are all consenting adults here)
    def __init__(self, pSelf, bDynamic=False): ...
    def __del__(self): ...

    def SetHtmlFromFile(self, pFileName) -> "VOID": ...  #/< 파일에서 파싱
    def SetHtmlFromMemory(self, pMemory, nSize) -> "VOID": ...  #/< 메모리에서 파싱

    def SetFontRatio(self, fRatio) -> "BOOL": ...  #/< 텍스트 배율 지정
    def SetStyle(self, dwStyle) -> "VOID": ...  #/< Style 지정
    def SetLineSpace(self, nSpace) -> "VOID": ...  #/< 라인 간격 지정
    def SetTextBackgroundColor(self, color) -> "VOID": ...  #/< 텍스트 배경색깔 지정

    def Clear(self, arg1) -> "VOID": ...  #/< Item, Texture 초기화

    # public:  (we are all consenting adults here)
    #: Sets the surface.
    def AddSurface(self, surface) -> "VOID": ...

    def CreateTextTexture(self) -> "VOID": ...  #/< Text Texture 생성
    def DeleteTextTexture(self) -> "VOID": ...  #/< Text Texture 해제

    #: 2007-11-16 한 글자씩 순서대로 출력하는 모드
    # public:  (we are all consenting adults here)
    def SetIntervalTextEnable(self, fIntervalTime) -> "VOID": ...  #/< 모드 온 : 출력 간격 (초)
    def SetIntervalTextDisable(self) -> "VOID": ...  #/< 한 글자씩 출력하는 모드를 해제

    def Update(self, fElapsedTime) -> "VOID": ...  #/< 업데이트

    def GetIntervalPageNums(self, arg1) -> "INT": ...  #/< 출력되는 총 페이지 갯수
    def GetCurrentPage(self, arg1) -> "INT": ...  #/< 현재 페이지

    def SetNextPage(self, arg1) -> "BOOL": ...  #/< 다음 페이지
    def SetPrevPage(self, arg1) -> "BOOL": ...  #/< 이전 페이지
    def SetSkipPage(self, arg1) -> "BOOL": ...  #/< 현재 페이지 SKIP

    def SetPlayPage(self, nPage) -> "BOOL": ...  #/< nPage부터 플레이

    def SetPause(self, bPause=True) -> "VOID": ...  #/< 일시멈춤 ( FALSE를 넣으면 재개 )
    def SetImmediate(self, bImmediate=True) -> "VOID": ...  #/< 페이지를 바로 보여주는 모드

    def SetPresentNum(self, nNum) -> "VOID": ...  #/< 한번에 출력될 글자의 갯수 설정
    def GetPresentNum(self) -> "INT": ...  #/< 현재 출력되는 글자 갯수

    self.m_SigPageDone: "CSignal_v1<int>" = None  #/< 페이지가 완료 됐을 때 날라가는 호출되는 Signal

    # private:  (we are all consenting adults here)
    def DeleteItem(self, arg1) -> "VOID": ...  #/< m_pHtmlDoc 해제
    def DeleteRenderItem(self, arg1) -> "VOID": ...  #/< m_listRowHtml 초기화

    def ItemDisposition(self, arg1) -> "VOID": ...  #/< HtmlBox 컴포넌트에 맞춘 Item들 계산
    def ItemLineSorting(self, arg1) -> "VOID": ...  #/< HtmlBox 영역 계산
    def ItemRenderToTexture(self, nVScrollPos) -> "VOID": ...  #/< 영역에 알맞게 렌더링

    def GetAlignOffsetX(self, dwAlign, nClipWidth, nItemWidth) -> "INT": ...
    def GetAlignOffsetY(self, dwAlign, nClipHeight, nItemHeight) -> "INT": ...

    def SetVScrollEnable(self, bEnable) -> "VOID": ...
    def SetVScrollRange(self, nRange) -> "VOID": ...
    def SetVScrollPos(self, nPos) -> "VOID": ...

    def IntervalTextPosCalc(self, arg1) -> "VOID": ...  #/< 글자 위치를 계산
    def IntervalPagePosCalc(self, arg1) -> "VOID": ...  #/< 페이지의 크기 계산

    def IntervalPageInit(self, nPage) -> "VOID": ...  #/< 출력을 위한 업데이트 정보 초기화
    def IntervalPageDone(self, nPage) -> "VOID": ...  #/< IntervalText 페이지 완료

    def DeleteIntervalText(self, arg1) -> "VOID": ...  #/< IntervalText의 모든 자원 삭제

    # Dynamic 관련 함수
    def AdjustToWidthString(self, arg1) -> "VOID": ...  #/< Dynamic 속성 일때 컴포넌트의 Width를 조절한다.
    def AdjustToHeightString(self, arg1) -> "VOID": ...  #/< Dynamic 속성 일때 컴포넌트의 Height를 조절한다.

    def FindMaxWidthItem(self, arg1) -> "INT": ...

    # Link 관련 함수
    def LinkRectCalc(self, arg1) -> "VOID": ...  #/< 링크되는 위치를 계산
    def LinkVScrollCalc(self, nPos) -> "VOID": ...  #/< 링크되는 영역을 스크롤에 따라 계산해준다.
    def DeleteIntervalLink(self, arg1) -> "VOID": ...  #/< Interval Text Mode일 때 링크 영역 계산 한것을 삭제한다.

    # public:  (we are all consenting adults here)
    # Link 관련 콜백 함수
    self.m_fnHtmlLinkTag: "HtmlLinkTagFunc" = None

    def LinkHtmlLinkTag(self, fnLinkTag) -> "VOID": ...

    # signals
    # public:  (we are all consenting adults here)

    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...
    def OnResize(self, nCx, nCy) -> "VOID": ...
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...
    def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...
    def OnScrollMove(self, nPos) -> "VOID": ...
    def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID": ...
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...

    self.m_SlotSetOption: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotMove: "CSlot" = None
    self.m_SlotResize: "CSlot" = None
    self.m_SlotSetAlpha: "CSlot" = None
    self.m_SlotSetColor: "CSlot" = None
    self.m_SlotScrollChange: "CSlot" = None
    self.m_SlotSliderMove: "CSlot" = None
    self.m_SlotMouseMove: "CSlot" = None
    self.m_SlotMouseDown: "CSlot" = None
    self.m_SlotMouseUp: "CSlot" = None

    # private:  (we are all consenting adults here)
    self.m_pHtmlBox: "CHtmlBox" = None
    self.m_stlSurface: "list" = None
    self.m_TextSurface: "CSurface" = None

    # html document
    self.m_pHtmlDoc: "CHtmlDoc" = None

    # rendering HTML item : 속도를 위하여 따로 자료구조를 마련하였다.
    list m_listRowHtml

    # component attribute
    self.m_dwStyle: "DWORD" = None
    self.m_nLineInterY: "INT" = None  #/< line 간격.
    self.m_nItemCx: "INT" = None  #/< 전체 item의 width
    self.m_nItemCy: "INT" = None  #/< 전체 item의 height
    self.m_bVScrollEnable: "BOOL" = None  #/< vertical scroll enable
    self.m_nVScrollRange: "INT" = None  #/< vertical scroll range
    self.m_BgColor: "COLORREF" = None  #/< 배경 색깔
    self.m_nVScrollPos: "INT" = None

    self.m_fRatio: "float" = None

    self.m_bIntervalText: "BOOL" = None  #/< 현재의 모드 default = FALSE
    self.m_bDonePage: "BOOL" = None  #/< 현재의 페이지를 모두 출력 완료
    self.m_bPause: "BOOL" = None  #/< 일시멈춤
    self.m_bImmediate: "BOOL" = None  #/< 페이지를 바로 보여줌

    self.m_fIntervalTime: "float" = None  #/< 간격의 시간
    self.m_fElapsedTime: "float" = None  #/< 누적된 시간

    self.m_nCurrentRow: "INT" = None  #/< 출력하는 현재 글자의 위치의 높이
    self.m_nCurrentPage: "INT" = None  #/< 출력하는 현재 페이지

    self.m_planeInterval: "PlaneSnapShot" = None  #/< 현재 진행중인 줄의 rect
    self.m_nPageCount: "INT" = None  #/< 페이지의 갯수

    self.m_nPresentNum: "INT" = None  #/< 한번에 보여줄 글자의 갯수 ( 1 ~ 10 , default 1 )

    LISTRECTANGLE = list
    self.m_pListRectangle: "LISTRECTANGLE" = None  #/< 페이지 별로 글자의 크기를 담은 리스트
    self.itListRect: "LISTRECTANGLE.iterator" = None  #/< 글자의 반복자

    VECINT = list
    self.m_vecNewLineIdx: "VECINT" = None  #/< CRowHtml_Item의 [br]태그의 index
    self.m_vecNewPageIdx: "VECINT" = None  #/< 페이지를 구분하는 [br]태그의 index

    VECRECTANGLE = list
    self.m_vecPageRect: "VECRECTANGLE" = None  #/< 각 페이지의 크기

    # Dynamic 속성
    self.m_bDynamic: "BOOL" = None  #/< Dynamic 속성
    self.m_nMaxCX: "INT" = None  #/< 최대 확장할 수 있는 X
    self.m_nMaxCY: "INT" = None  #/< 최대 확장할 수 있는 Y
    self.m_nMinCX: "INT" = None  #/< 최대 줄일 수 있는 X
    self.m_nMinCY: "INT" = None  #/< 최대 줄일 수 있는 Y

    self.m_rectScreen: "CRectangle" = None  #/< 초기 컴포넌트의 영역 ( Dynamic 속성일때 계산의 기준이 된다 )
    self.m_rectClient: "CRectangle" = None  #/< 초기 컴포넌트의 영역

    self.m_nMaxWidth: "INT" = None  #/< 현재 아이템 중에서 가장 큰 사이즈를 보관하는 변수

    # Link 속성
    LISTLINK = list
    self.m_listOriginLink: "LISTLINK" = None  #/< Link 영역을 담고 원본 리스트
    self.m_listDuplicateLink: "LISTLINK" = None  #/< Scroll과 Page 계산까지 마친 링크 영역 리스트(실제 계산시 참조)
    self.m_pListLink: "LISTLINK" = None  #/< Link 영역을 페이지 별로 담고 있는 리스트(IntervalText 사용시)
    self.m_itCaptureLink: "LISTLINK.iterator" = None


END_GUI

# #endif
