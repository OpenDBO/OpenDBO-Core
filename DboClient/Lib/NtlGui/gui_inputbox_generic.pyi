# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_inputbox_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_inputbox_generic.h` (461 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_INPUTBOX_GENERIC_H__  (preprocessor? i barely know her)
__GUI_INPUTBOX_GENERIC_H__ = True

#--------------------------------------//
# WM_IME_STARTCOMPOSITION							//
#  - 한글의 조합이 시작되는 것을 알림. //
#--------------------------------------//

#--------------------------------------//
# WM_IME_ENDCOMPOSITION								//
#  - 한글 조합이 끝나는 것을 알림.     //
#--------------------------------------//

#--------------------------------------//
# WM_IME_NOTIFY                        //
#  - 한/영 키가 바뀔때 발생된다.       //
#--------------------------------------//

#---------------------------------------------------------//
# WM_IME_COMPOSITION												  						 //
#  - 현재 한글이 조합중이라는 것을 알려준다.              //
#  - LPARAM : GCS_RESULTSTR => 한글 한글자 입력이 끝났당. //
#  - LPARAM : GCS_COMPSTR => 한글 한글자 입력중...        //
#---------------------------------------------------------//

IME_IN_COMPOSITION = 1
IME_IN_CHOSECAND = 2

MAX_CANDLIST = 10
MAX_COMPSTRING_SIZE = 256

from gui_inputbox import *  # noqa: F403 (it is fine)
from gui_unibuffer import *  # noqa: F403 (it is fine)

START_GUI


@dataclass  # was a struct
class _SCaretMoveInfo:
    self.nCaretIdx: "INT" = None
    self.nCaretLine: "INT" = None
    self.nCaretPosX: "INT" = None
    self.nCaretPosY: "INT" = None

class CInputBoxLineInfo:
    # private:  (we are all consenting adults here)

    class AnonymousEnum8426(IntEnum):
        LINEITEM_GROW_SIZE = 50

    @dataclass  # was a struct
    class SLineItem:
        self.bNewLine: "BOOL" = None
        self.bCompString: "BOOL" = None
        self.nStringIdx: "INT" = None
        self.nStringLen: "INT" = None
        self.nLineIdx: "INT" = None
        self.rtArea: "CRectangle" = None

    self.m_nLineNum: "INT" = None
    self.m_nActiveNum: "INT" = None
    self.m_pLineItem: "SLineItem" = None
    self.m_rtClientArea: "CRectangle" = None
    self.m_rtValidArea: "CRectangle" = None
    self.m_nCurrHeight: "INT" = None

    # private:  (we are all consenting adults here)

    def AddItem(self, nStringIdx, nStringLen, rtArea, nLineIdx, bCompString, bNewLine) -> None: ...
    def CheckGrowItem(self) -> "BOOL": ...
    def GrowItem(self) -> None: ...
    def Clear(self) -> None: ...

    def FindLineIndex(self, nCaret) -> "INT": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetClientArea(self, nWidth, nHeight) -> None: ...
    def FindStringIndex(self, pString, sCurrCaretInfo, bMouseClick=True) -> "SCaretMoveInfo": ...
    def SetString(self, pString, pCompString, nCaret, nLineInterval, nTextHeight) -> "SCaretMoveInfo": ...
    def SelectArea(self, pString, nStartCaret, nEndCaret, listArea) -> None: ...
    def GetValidArea(self) -> "CRectangle":
        return m_rtValidArea

    def Home(self, pString, sCurrCaretInfo) -> "SCaretMoveInfo": ...
    def End(self, pString, sCurrCaretInfo) -> "SCaretMoveInfo": ...
    def Up(self, pString, sCurrCaretInfo) -> "SCaretMoveInfo": ...
    def Down(self, pString, sCurrCaretInfo) -> "SCaretMoveInfo": ...

    def TextOut(self, rtClipping, pString, pCompString, pFont, pTexture, textcolor, bkcolor) -> None: ...

CGuiFont = object  # forward declaration (python: "what is a forward declaration")

class CInputBox_Generic:
    # public:  (we are all consenting adults here)

    @dataclass  # was a struct
    class _SCandList:
        WCHAR awszCandidate[MAX_CANDLIST][256]
        self.HoriCand: "CUniBuffer" = None  # Candidate list string (for horizontal candidate window)
        self.nFirstSelected: "int" = None  # First character position of the selected string in HoriCand
        self.nHoriSelectedLen: "int" = None  # Length of the selected string in HoriCand
        self.dwCount: "DWORD" = None  # Number of valid entries in the candidate list
        self.dwSelection: "DWORD" = None  # Currently selected candidate entry relative to page top
        self.dwPageSize: "DWORD" = None
        self.nReadingError: "int" = None  # Index of the error character
        self.bShowWindow: "bool" = None  # Whether the candidate list window is visible
        self.rcCandidate: "RECT" = None  # Candidate rectangle computed and filled each time before rendered

    @dataclass  # was a struct
    class _SInputLocale:
        self.m_hKL: "HKL" = None  # Keyboard layout
        self.m_wszLangAbb = [None] * 3  # was WCHAR[3]  # Language abbreviation
        self.m_wszLang = [None] * 64  # was WCHAR[64]  # Localized language name

    self.m_hWindow: "HWND" = None

    self.m_hDllImm32: "HINSTANCE" = None  # IMM32 DLL handle
    self.m_hDllVer: "HINSTANCE" = None  # Version DLL handle
    self.m_hImcDef: "HIMC" = None  # Default input context

    self.m_hklCurrent: "HKL" = None  # Current keyboard layout of the process
    self.m_hDllIme: "HINSTANCE" = None  # Instance handle of the current IME module
    self.m_ImeState: "IMESTATE" = None  # IME global state
    self.m_SavedImeState: "IMESTATE" = None
    self.m_bSaveImeState: "BOOL" = None  # Is Enable to Save ImeState. Generally, Focused state is true.

    self.m_wszCurrIndicator: "LPWSTR" = None  # Points to an indicator string that corresponds to current input locale
    static WCHAR m_aszIndicator[5][3]  # String to draw to indicate current input locale
    self.m_bVerticalCand: "bool" = None  # Indicates that the candidates are listed vertically
    self.m_CompString: "CUniBuffer" = None
    self.m_ptCompString: "CPos" = None  # Composition string position. Updated every frame.
    self.m_abCompStringAttr = [None] * MAX_COMPSTRING_SIZE  # was BYTE[MAX_COMPSTRING_SIZE]
    self.m_adwCompStringClause = [None] * MAX_COMPSTRING_SIZE  # was DWORD[MAX_COMPSTRING_SIZE]
    self.m_wszReadingString = [None] * 32  # was WCHAR[32]  # Used only with horizontal reading window (why?)

    self.m_bEnableImeSystem: "bool" = None  # Whether the IME system is active

    self.m_nCompCaret: "int" = None
    self.m_bInsertOnType: "bool" = None  # Insert the character as soon as a key is pressed (Korean behavior)
    self.m_sCandList: "SCandList" = None  # Data relevant to the candidate list
    self.m_bShowReadingWindow: "bool" = None  # Indicates whether reading window is visible
    self.m_bHorizontalReading: "bool" = None  # Indicates whether the reading window is vertical or horizontal
    self.m_bChineseIME: "bool" = None
    static list m_Locale  # Array of loaded keyboard layout on system

    # public:  (we are all consenting adults here)

    def __init__(self, pSelf, dwStyle, nMaxLength): ...
    def __del__(self): ...

    self.m_pInputBox: "CInputBox" = None

    #----------------------------------------
    # attribute

    self.m_dwStyle: "DWORD" = None
    self.m_nMaxLength: "int" = None
    self.m_TextColor: "COLORREF" = None
    self.m_BkColor: "COLORREF" = None
    self.m_nBkMode: "int" = None
    self.m_nMultiLineInterval: "int" = None

    #----------------------------------------
    # font
    self.m_pFont: "CGuiFont" = None
    self.m_strFont: "str" = None
    self.m_nFontH: "int" = None
    self.m_czFontText: "CPos" = None

    #----------------------------------------
    # Caret

    self.m_bHideCaret: "bool" = None  # If true, we don't render the caret.
    self.m_bShowCaret: "bool" = None
    self.m_bCaretMode: "bool" = None
    self.m_nCaretCX: "int" = None  # caret size x
    self.m_nCaretCY: "int" = None  # caret size y
    self.m_nCaret: "int" = None  # Caret position, in characters
    self.m_nCaretLine: "int" = None  # 현재의 caret이 위치한 line
    self.m_nCaretPosX: "int" = None  # 현재 caret 위치 X.
    self.m_nCaretPosY: "int" = None  # 현재 caret 위치 Y.
    self.m_nCaretRenderPosX: "int" = None
    self.m_nCaretRenderPosY: "int" = None

    #----------------------------------------
    # string

    self.m_Buffer: "CUniBuffer" = None  # Buffer to hold text
    self.m_PwBuffer: "CUniBuffer" = None  # Buffer to password text
    self.m_bInsertMode: "bool" = None  # If true, control is in insert mode. Else, overwrite mode.
    self.m_nSelStart: "int" = None  # Starting position of the selection. The caret marks the end.
    self.m_nFirstVisible: "int" = None  # First visible character in the edit control

    self.m_nCompLineStartX: "int" = None
    self.m_nCompLineEndX: "int" = None
    self.m_nCompCaretPosX: "int" = None
    self.m_nCompAttrStartX: "int" = None
    self.m_nCompAttrEndX: "int" = None

    self.m_bMouseDrag: "bool" = None  # True to indicate drag in progress

    #------------------------------------------
    # multi line

    self.m_bMultiLine: "bool" = None
    self.m_pMultiLine: "CInputBoxLineInfo" = None
    self.m_listMultiSelArea: "list" = None
    self.m_listMultiSelSurface: "list" = None

    self.m_nScrollNum: "int" = None
    self.m_nCurrScrollIdx: "int" = None
    self.m_ptScrollPos: "CPos" = None
    self.m_bAutoScrollDec: "bool" = None

    #----------------------------------------
    # Surface

    self.m_TextSurface: "CSurface" = None
    self.m_CaretSurface: "CSurface" = None
    self.m_SelSurface: "CSurface" = None
    self.m_CompSurface: "CSurface" = None
    self.m_CompAttrSurface: "CSurface" = None

    self.m_stlSurface: "list" = None

    #----------------------------------------
    # Sound
    self.m_strKeyDownSound: "str" = None

    # signals
    # public:  (we are all consenting adults here)

    CSignal_v1<const str &> m_SigChanged
    self.m_SigReturnPressed: "CSignal_v0" = None
    self.m_SigSpaceUp: "CSignal_v0" = None
    self.m_SigActivity: "CSignal_v0" = None
    self.m_SigEscKeyUp: "CSignal_v0" = None
    self.m_SigIMEChanged: "CSignal_v1<INT>" = None

    # callback function
    # private:  (we are all consenting adults here)

    def OnSetOptions(self, options) -> "VOID": ...
    def OnResize(self, nX, nY) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnWheel(self, nFlags, shDelta, ptPos) -> "VOID": ...
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...
    def OnGotFocus(self, arg1) -> "VOID": ...
    def OnLostFocus(self, arg1) -> "VOID": ...

    self.m_SlotSetOptions: "CSlot" = None
    self.m_SlotResize: "CSlot" = None
    self.m_SlotMove: "CSlot" = None
    self.m_SlotWheel: "CSlot" = None
    self.m_SlotSetAlpha: "CSlot" = None
    self.m_SlotGotFocus: "CSlot" = None
    self.m_SlotLostFocus: "CSlot" = None
    self.m_SlotScrollChange: "CSlot" = None
    self.m_SlotSliderMove: "CSlot" = None

    self.m_SlotMouseDown: "CSlot" = None
    self.m_SlotMouseUp: "CSlot" = None
    self.m_SlotMouseMove: "CSlot" = None
    self.m_SlotKeyDown: "CSlot" = None

    # public:  (we are all consenting adults here)
    def SetKeyDownSound(self, szClickSoundFilename) -> "VOID": ...
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMouseMove(self, int, int, int) -> "VOID": ...
    def OnKeyDown(self, arg1, arg2, CKey) -> "VOID": ...
    def OnScrollMove(self, nPos) -> "VOID": ...

    # private:  (we are all consenting adults here)

    #: IME procedure
    def SetOpenStatus(self, arg1) -> "BOOL": ...

    def GetCaretPosition(self, arg1) -> "int": ...

    def IsPasswordMode(self, arg1) -> "BOOL": ...

    def IsReadOnly(self, arg1) -> "BOOL": ...

    def GetOutBuffer(self, arg1) -> "CUniBuffer": ...

    #: edit procedure

    def SingleLineTextOut(self, arg1) -> "VOID": ...
    def MultiLineTextCalc(self, arg1) -> "VOID": ...
    def MultiLineTextOut(self, arg1) -> "VOID": ...
    def MultiLineAutoScrollDecrement(self, nOldCaretLine) -> "VOID": ...

    def MakeCurrentCaretInfo(self, sCaretInfo) -> "VOID": ...
    def MakeCurrentCaretInfo(self, sCaretInfo, nCaretPosX, nCaretPosY) -> "VOID": ...
    def CalcScrollPosition(self, arg1) -> "VOID": ...
    def CalcCaretInfo(self, sCaretInfo) -> "VOID": ...

    def IncrementScroll(self, arg1) -> "VOID": ...
    def DecrementScroll(self, arg1) -> "VOID": ...

    def GetScrollBarWidth(self, arg1) -> "INT": ...

    # protected:  (we are all consenting adults here)

    # Empty implementation of the IMM32 API
    def Dummy_ImmLockIMC(self, arg1) -> "INPUTCONTEXT* WINAPI":
        return None
    def Dummy_ImmUnlockIMC(self, arg1) -> "BOOL WINAPI":
        return False
    def Dummy_ImmLockIMCC(self, arg1) -> "LPVOID WINAPI":
        return None
    def Dummy_ImmUnlockIMCC(self, arg1) -> "BOOL WINAPI":
        return False
    def Dummy_ImmDisableTextFrameService(self, arg1) -> "BOOL WINAPI":
        return True
    def Dummy_ImmGetCompositionStringW(self, arg1, arg2, arg3, arg4) -> "LONG WINAPI":
        return IMM_ERROR_GENERAL
    def Dummy_ImmGetCandidateListW(self, arg1, arg2, arg3, arg4) -> "DWORD WINAPI":
        return 0
    def Dummy_ImmGetContext(self, arg1) -> "HIMC WINAPI":
        return None
    def Dummy_ImmReleaseContext(self, arg1, arg2) -> "BOOL WINAPI":
        return False
    def Dummy_ImmAssociateContext(self, arg1, arg2) -> "HIMC WINAPI":
        return None
    def Dummy_ImmGetOpenStatus(self, arg1) -> "BOOL WINAPI":
        return 0
    def Dummy_ImmSetOpenStatus(self, arg1, arg2) -> "BOOL WINAPI":
        return 0
    def Dummy_ImmGetConversionStatus(self, arg1, arg2, arg3) -> "BOOL WINAPI":
        return 0
    def Dummy_ImmGetDefaultIMEWnd(self, arg1) -> "HWND WINAPI":
        return None
    def Dummy_ImmGetIMEFileNameA(self, arg1, arg2, arg3) -> "UINT WINAPI":
        return 0
    def Dummy_ImmGetVirtualKey(self, arg1) -> "UINT WINAPI":
        return 0
    def Dummy_ImmNotifyIME(self, arg1, arg2, arg3, arg4) -> "BOOL WINAPI":
        return False
    def Dummy_ImmSetConversionStatus(self, arg1, arg2, arg3) -> "BOOL WINAPI":
        return False
    def Dummy_ImmSimulateHotKey(self, arg1, arg2) -> "BOOL WINAPI":
        return False
    def Dummy_ImmIsIME(self, arg1) -> "BOOL WINAPI":
        return False

    # Traditional Chinese IME
    def Dummy_GetReadingString(self, arg1, arg2, arg3, arg4, arg5, arg6) -> "UINT WINAPI":
        return 0
    def Dummy_ShowReadingWindow(self, arg1, arg2) -> "BOOL WINAPI":
        return False

    # Verion library imports
    def Dummy_VerQueryValueA(self, LPVOID, arg2, arg3, arg4) -> "BOOL APIENTRY":
        return 0
    def Dummy_GetFileVersionInfoA(self, arg1, arg2, arg3, arg4) -> "BOOL APIENTRY":
        return 0
    def Dummy_GetFileVersionInfoSizeA(self, arg1, arg2) -> "DWORD APIENTRY":
        return 0

    # Function pointers: IMM32
    static INPUTCONTEXT* (WINAPI * _ImmLockIMC)( HIMC )
    def BOOL(self, HIMC): ...
    def LPVOID(self, HIMCC): ...
    def BOOL(self, HIMCC): ...
    def BOOL(self, DWORD): ...
    def LONG(self, HIMC, arg2, arg3, arg4): ...
    def DWORD(self, HIMC, arg2, arg3, arg4): ...
    def HIMC(self, HWND): ...
    def BOOL(self, HWND, arg2): ...
    def HIMC(self, HWND, arg2): ...
    def BOOL(self, HIMC): ...
    def BOOL(self, HIMC, arg2): ...
    def BOOL(self, HIMC, arg2, arg3): ...
    def HWND(self, HWND): ...
    def UINT(self, HKL, arg2, arg3): ...
    def UINT(self, HWND): ...
    def BOOL(self, HIMC, arg2, arg3, arg4): ...
    def BOOL(self, HIMC, arg2, arg3): ...
    def BOOL(self, HWND, arg2): ...
    def BOOL(self, HKL): ...

    # Function pointers: Traditional Chinese IME
    def UINT(self, HIMC, arg2, arg3, arg4, arg5, arg6): ...
    def BOOL(self, HIMC, arg2): ...

    # Function pointers: Verion library imports
    def BOOL(self, LPVOID, arg2, arg3, arg4): ...
    def BOOL(self, LPSTR, arg2, arg3, arg4): ...
    def DWORD(self, LPSTR, arg2): ...

    # public:  (we are all consenting adults here)

    def Initialize(self, arg1) -> "VOID": ...
    def Uninitialize(self, arg1) -> "VOID": ...

    def SendKey(self, nVirtKey) -> "VOID": ...
    def GetLanguage(self, arg1) -> "WORD":
        return LOWORD( m_hklCurrent )
    def GetPrimaryLanguage(self, arg1) -> "WORD":
        return PRIMARYLANGID( LOWORD( m_hklCurrent ) )
    def GetSubLanguage(self, arg1) -> "WORD":
        return SUBLANGID( LOWORD( m_hklCurrent ) )
    def GetImeId(self, uIndex=0) -> "DWORD": ...
    def CheckInputLocale(self, arg1) -> "VOID": ...
    def CheckToggleState(self, arg1) -> "VOID": ...
    def SetupImeApi(self, arg1) -> "VOID": ...
    def GetReadingWindowOrientation(self, dwId) -> "VOID": ...
    def ResetCompositionString(self, arg1) -> "VOID": ...
    def GetPrivateReadingString(self, arg1) -> "VOID": ...

    def StaticOnCreateDevice(self, hWnd) -> "HRESULT": ...
    def OnStaticMsgProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT": ...

    def SetEnglishMode(self, bSet=False) -> "VOID": ...
    def SetEnglishModeDefault(self) -> "VOID": ...
    def SetNativeMode(self, bSet=False) -> "VOID": ...
    def SetNativeModeDefault(self, arg1) -> "VOID": ...

    # public:  (we are all consenting adults here)

    #----------------------------------------
    #: text clear
    def Clear(self, arg1) -> "VOID": ...
    def SetPasswordMode(self, bPwMode) -> "VOID": ...
    def SetNumberOnly(self, bNumberMode) -> "VOID": ...
    def SetMultilineMode(self, bMultilineMode) -> "VOID": ...
    def SetReadOnly(self, bReadOnly) -> "VOID": ...
    def SetMaxLength(self, nLength) -> "VOID": ...
    def SetLineInterval(self, nInterval) -> "VOID": ...
    def SetText(self, text) -> "VOID": ...
    def SetText(self, text) -> "VOID": ...

    #-------------------------------------------------------------------------
    #: font Create
    def CreateFont(self, pFaceName, nHeight, nAttributes=0) -> "VOID": ...
    def CreateFont(self, arg1) -> "VOID": ...

    #: Caret Create
    #: int nCX : caret width , int nCY : caret height
    def CreateCaret(self, nCX, nCY) -> "VOID": ...
    def CreateCaret(self, arg1) -> "VOID": ...
    def SetCaretSize(self, nCX, nCY) -> "VOID": ...
    def SetCaretColor(self, byRed, byGreen, byBlue, byAlpha) -> "VOID": ...

    def CaretRenderPosition(self, arg1) -> "VOID": ...
    def SingleLineCaretRenderPosition(self, arg1) -> "VOID": ...
    def MultiLineCaretRenderPosition(self, arg1) -> "VOID": ...

    def TextOut(self, arg1) -> "VOID": ...
    def Render(self, arg1) -> "VOID": ...
    def RenderCaret(self, arg1) -> "VOID": ...

    def TruncateCompString(self, bUseBackSpace=True, iNewStrLen=0) -> "VOID": ...
    def SendCompString(self, hWnd) -> "VOID": ...
    def ResetCaretBlink(self, arg1) -> "VOID": ...
    def PlaceCaret(self, nCP) -> "VOID": ...
    def DeleteSelectionText(self, arg1) -> "VOID": ...
    def CopyToClipboard(self, arg1) -> "VOID": ...
    def PasteFromClipboard(self, arg1) -> "VOID": ...
    def IsNumberOnly(self, arg1) -> "BOOL": ...

    #! Signals:
    # public:  (we are all consenting adults here)

    self.m_SigCharChanged: "CSignal_v1<int>" = None

    def OnWindowProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT": ...
    def OnMsgProc(self, hWnd, uMsg, wParam, lParam) -> "bool": ...
    def OnIMEMsgProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT": ...

END_GUI

# #endif
