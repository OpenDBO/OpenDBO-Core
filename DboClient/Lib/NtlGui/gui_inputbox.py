# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_inputbox.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_inputbox.cpp` (525 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_inputbox import *  # noqa: F403 (it is fine)
from gui_inputbox_generic import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

g_fnCallInputBoxFocus = None

def LinkGuiInputBoxFocus(fn) -> None:
    g_fnCallInputBoxFocus = fn

def UnLinkGuiInputBoxFocus() -> None:
    g_fnCallInputBoxFocus = None

START_GUI

#///////////////////////////////////////////////////////////////////////////
# Construction:

def __init__(self, pParent, pSurfaceManager, dwStyle):
    super().__init__()  # was a C++ initializer list: CComponent(pParent,pSurfaceManager), m_pImpl(NULL)
    m_pScrollBar = NTL_NEW CScrollBar( CRectangle( 0, 0, 0, 0 ), False, self, pSurfaceManager )

    m_pImpl = NTL_NEW CInputBox_Generic(self,dwStyle,1024)

    m_SlotSetOptions = SigSetOptions().Connect( self, CInputBox.OnSetOptions)
    m_SlotPaint = SigPaint().Connect( self, CInputBox.OnPaint)
    m_SlotGotFocus = SigGotFocus().Connect( self,CInputBox.OnGotFocus)
    m_SlotLostFocus = SigLostFocus().Connect( self,CInputBox.OnLostFocus)
    m_SlotKeyDown = SigKeyDown().Connect( self,CInputBox.OnKeyDown)
    m_SlotKeyUp = SigKeyUp().Connect( self,CInputBox.OnKeyUp)
    m_SlotMove = SigMove().Connect( self,CInputBox.OnMove)

def __init__(self, ptRect, pParent, pSurfaceManager, dwStyle):
    super().__init__()  # was a C++ initializer list: CComponent(ptRect, pParent,pSurfaceManager), m_pImpl(NULL)
    rtScrollBar: "CRectangle" = None
    CalcScrollBarRect( rtScrollBar, DEFAULT_SLIDER_WIDTH )

    m_pScrollBar = NTL_NEW CScrollBar( rtScrollBar, False, self, pSurfaceManager )

    m_pImpl = NTL_NEW CInputBox_Generic(self,dwStyle, 1024)

    m_SlotSetOptions = SigSetOptions().Connect( self, CInputBox.OnSetOptions)
    m_SlotPaint = SigPaint().Connect( self, CInputBox.OnPaint)
    m_SlotGotFocus = SigGotFocus().Connect( self,CInputBox.OnGotFocus)
    m_SlotLostFocus = SigLostFocus().Connect( self,CInputBox.OnLostFocus)
    m_SlotKeyDown = SigKeyDown().Connect( self,CInputBox.OnKeyDown)
    m_SlotKeyUp = SigKeyUp().Connect( self,CInputBox.OnKeyUp)
    m_SlotMove = SigMove().Connect( self,CInputBox.OnMove)


def __del__(self):
    CEventTimer.RemoveTimer(m_hTimer)

    NTL_DELETE( m_pImpl )

#///////////////////////////////////////////////////////////////////////////
# Attributes:

def GetText(self, arg1) -> "WCHAR":
    return m_pImpl.m_Buffer.GetBuffer()

def GetLength(self, arg1) -> "int":
    return m_pImpl.m_Buffer.GetTextSize()

def GetMaxLength(self, arg1) -> "int":
    return m_pImpl.m_nMaxLength

def GetSurface(self, arg1) -> "list":
    return &m_pImpl.m_stlSurface

def GetCurrentIMEState(self, arg1) -> "INT":
    return CInputBox_Generic.m_SavedImeState

def IsNumberOnly(self, arg1) -> "BOOL":
    return m_pImpl.IsNumberOnly()

#///////////////////////////////////////////////////////////////////////////
# Operations:

def SetPasswordMode(self, bPwMode) -> "VOID":
    m_pImpl.SetPasswordMode(bPwMode)

def SetNumberOnly(self, bNumberMode) -> "VOID":
    m_pImpl.SetNumberOnly( bNumberMode )

def SetMultilineMode(self, bMultilineMode) -> "VOID":
    m_pImpl.SetMultilineMode(bMultilineMode)

def SetLineInterval(self, nInterval) -> "VOID":
    m_pImpl.SetLineInterval(nInterval)

def SetReadOnly(self, bReadOnly) -> "VOID":
    m_pImpl.SetReadOnly(bReadOnly)


def SetText(self, text) -> "VOID":
    Clear()

    m_pImpl.SetText(text)

def SetText(self, text) -> "VOID":
    Clear()

    m_pImpl.SetText(text.c_str())

def SetText(self, number) -> "VOID":
    Clear()

    temp = [None] * 10  # was char[10]
    memset(temp,0,10)

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    sprintf_s(temp,10, "%d",number)
    # #else
    sprintf(temp,"%d",number)
    # #endif

    m_pImpl.SetText(temp)


def SetText(self, text) -> "VOID":
    Clear()

    m_pImpl.SetText(text)

def SetMaxLength(self, nLength) -> "VOID":
    if nLength < 0:
        return

    m_pImpl.m_nMaxLength = nLength
    m_pImpl.Clear()


def Clear(self, arg1) -> "VOID":
    m_pImpl.Clear()


def AddSurface(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect
    rtScreen = GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    m_pImpl.m_stlSurface.push_back(surface)

def ResizeSurface(self, arg1) -> "VOID":
    CRectangle rtScreen,rtSnap

    pSurface: "CSurface" = None
    stlPSurface = GetSurface()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        rtScreen = GetScreenRect()

        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

def CalcScrollBarRect(self, prtScrollBar, nScrollBarWidth) -> "VOID":
    rtRect = GetClientRect()

    prtScrollBar.left = rtRect.right - nScrollBarWidth
    prtScrollBar.top = rtRect.top
    prtScrollBar.right = rtRect.right
    prtScrollBar.bottom = rtRect.bottom

def SetTextColor(self, color) -> "VOID":
    m_pImpl.m_TextColor = color

def SetTextBkColor(self, color) -> "VOID":
    m_pImpl.m_BkColor = color

def SetTextBkMode(self, nBkMode) -> "VOID":
    m_pImpl.m_nBkMode = nBkMode

#: Set Caret Draw show
def ShowCaret(self, arg1) -> "VOID":
    m_pImpl.m_bShowCaret = True

#: Set Caret Draw hide
def HideCaret(self, arg1) -> "VOID":
    m_pImpl.m_bShowCaret = False

def SetCaretSize(self, nWidth, nHeight) -> "VOID":
    m_pImpl.SetCaretSize(nWidth,nHeight)

#: Set Caret Color
def SetCaretColor(self, byRed, byGreen, byBlue, byAlpha) -> "VOID":
    m_pImpl.SetCaretColor(byRed,byGreen,byBlue,byAlpha)

def SetEnglishMode(self, arg1) -> "VOID":
    CInputBox_Generic.SetEnglishMode()

def SetEnglishModeDefault(self) -> "VOID":
    CInputBox_Generic.SetEnglishModeDefault()

def SetNativeMode(self, arg1) -> "VOID":
    CInputBox_Generic.SetNativeMode()

def SetNativeModeDefault(self, arg1) -> "VOID":
    CInputBox_Generic.SetNativeModeDefault()

#///////////////////////////////////////////////////////////////////////////
# Signals:

def SigChanged(self, arg1) -> "CSignal_v1<const str &>":
    return m_pImpl.m_SigChanged

def SigReturnPressed(self, arg1) -> "CSignal_v0":
    return m_pImpl.m_SigReturnPressed

def SigSpaceUp(self, arg1) -> "CSignal_v0":
    return m_pImpl.m_SigSpaceUp

def SigActivity(self, arg1) -> "CSignal_v0":
    return m_pImpl.m_SigActivity

def SigIMEChanged(self, arg1) -> "CSignal_v1<INT>":
    return CInputBox_Generic.m_SigIMEChanged


#///////////////////////////////////////////////////////////////////////////
# callback functions:

def OnSetOptions(self, options) -> "VOID":
    nX = 0,nY=0,nWidth=0,nHeight=0

    if options.Exists("x"):
        nX = options.GetValueAsInt("x")
    if options.Exists("y"):
        nY = options.GetValueAsInt("y")
    if options.Exists("width"):
        nWidth = options.GetValueAsInt("width")
    if options.Exists("height"):
        nHeight = options.GetValueAsInt("height")

    SetPosition(CRectangle(nX,nY,nX+nWidth,nY+nHeight))

    COLORREF color,bkcolor

    byRed = DEFAULT_TEXTCOLOR_RED
    byGreen = DEFAULT_TEXTCOLOR_GREEN
    byBlue = DEFAULT_TEXTCOLOR_BLUE

    if options.Exists("text_color_red"):
        byRed = options.GetValueAsInt("text_color_red")
    if options.Exists("text_color_green"):
        byGreen = options.GetValueAsInt("text_color_green")
    if options.Exists("text_color_blue"):
        byBlue = options.GetValueAsInt("text_color_blue")

    color = RGB(byRed,byGreen,byBlue)
    SetTextColor(color)

    byRed = DEFAULT_BKCOLOR_RED
    byGreen = DEFAULT_BKCOLOR_GREEN
    byBlue = DEFAULT_BKCOLOR_BLUE

    if options.Exists("text_bkcolor_red"):
        byRed = options.GetValueAsInt("text_bkcolor_red")
    if options.Exists("text_bkcolor_green"):
        byGreen = options.GetValueAsInt("text_bkcolor_green")
    if options.Exists("text_bkcolor_blue"):
        byBlue = options.GetValueAsInt("text_bkcolor_blue")

    bkcolor = RGB(byRed,byGreen,byBlue)
    SetTextBkColor(bkcolor)

    if options.Exists("surface_file"):
        file = options.GetValue("surface_file")
        pSurfaceManager = GetSurfaceManager()
        if pSurfaceManager:
            nCount: "int" = None
            if options.Exists("surface"):
                nCount = options.Count("surface")
                for i in range(0, nCount):
                    AddSurface(pSurfaceManager.GetSurface(file,options.GetValue("surface",i)))

    # scroll bar

    suboptions = options
    suboptions.RemoveOption( "x" )
    suboptions.RemoveOption( "y" )
    suboptions.RemoveOption( "width" )
    suboptions.RemoveOption( "height" )

    rtScrollBar: "CRectangle" = None
    nScrollBarWidth = DEFAULT_SLIDER_WIDTH

    if suboptions.Exists( "slider_width" ):
        nScrollBarWidth = suboptions.GetValueAsInt( "slider_width" )

    CalcScrollBarRect( rtScrollBar, nScrollBarWidth )

    suboptions.AddOption( "x", rtScrollBar.left )
    suboptions.AddOption( "y", rtScrollBar.top )
    suboptions.AddOption( "width", rtScrollBar.GetWidth() )
    suboptions.AddOption( "height", rtScrollBar.GetHeight() )

    m_pScrollBar.SigSetOptions()( suboptions )
    m_pScrollBar.SetRange( 0, 0 )


def OnPaint(self, arg1) -> "VOID":
    stlPSurface = GetSurface()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        g_GuiRenderer.RenderQueue(&(*the).m_SnapShot, (*the).m_pTexture)

    m_pImpl.Render()

def OnGotFocus(self, arg1) -> "VOID":
    m_pImpl.m_bShowCaret = True
    m_pImpl.m_bCaretMode = True
    m_pImpl.CaretRenderPosition()

    m_hTimer = CEventTimer.AddTimer(500,self,CInputBox.OnTimer)

    if g_fnCallInputBoxFocus:
        (*g_fnCallInputBoxFocus)(True)


def OnLostFocus(self, arg1) -> "VOID":
    m_pImpl.m_bShowCaret = False
    CEventTimer.RemoveTimer(m_hTimer)

    if g_fnCallInputBoxFocus:
        (*g_fnCallInputBoxFocus)(False)

def OnKeyDown(self, pComp, pDevice, key) -> "VOID":
    if ENABLE_COMPONENT_STYLE(m_pImpl.m_dwStyle,IS_READONLY):
        return

    if key.m_dwVKey == VK_DELETE:
        m_pImpl.m_SigActivity()

    if key.m_dwVKey == VK_RETURN:
        m_pImpl.m_SigReturnPressed()

def OnKeyUp(self, pComp, pDevice, key) -> "VOID":
    if key.m_dwVKey == VK_ESCAPE:
        m_pImpl.m_SigEscKeyUp()

    if key.m_dwVKey == VK_SPACE:
        m_pImpl.m_SigSpaceUp()

def OnMove(self, nOldX, nOldY) -> "VOID":
    ResizeSurface()

def OnTimer(self, arg1) -> "VOID":
    m_pImpl.m_bCaretMode = not m_pImpl.m_bCaretMode

def OnWindowProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT":
    return m_pImpl.OnWindowProc(hWnd,uMsg,wParam,lParam)

#///////////////////////////////////////////////////////////////////////////
# Signals:

def SigCharChanged(self, arg1) -> "CSignal_v1<int>":
    return m_pImpl.m_SigCharChanged

def SigEscKeyUp(self, arg1) -> "CSignal_v0":
    return m_pImpl.m_SigEscKeyUp


END_GUI
