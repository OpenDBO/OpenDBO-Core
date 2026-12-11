# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/OptionSheet.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/OptionSheet.cpp` (1424 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# OptionSheet.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
import afxpriv  # surely this is on PyPI
from OptionSheet import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif



DEFAULT_DLG_STYLE = (WS_POPUPWINDOW |
WS_VISIBLE | \
WS_CLIPSIBLINGS | \
WS_DLGFRAME | \
WS_OVERLAPPED | \
DS_MODALFRAME)

DEFAULT_DLG_EXSTYLE = (WS_EX_LEFT |
WS_EX_LTRREADING | \
WS_EX_RIGHTSCROLLBAR | \
WS_EX_DLGMODALFRAME | \
WS_EX_WINDOWEDGE | \
WS_EX_CONTROLPARENT)

DEFAULT_STYLE = (WS_CHILDWINDOW |
WS_OVERLAPPED | \
DS_3DLOOK | \
DS_SETFONT | \
DS_CONTROL)

DEFAULT_EXSTYLE = (WS_EX_LEFT |
WS_EX_LTRREADING | \
WS_EX_RIGHTSCROLLBAR | \
WS_EX_WINDOWEDGE | \
WS_EX_CONTROLPARENT)

# DLGTEMPLATEEX taken from afximpl.h
# #pragma pack(push, 1)
# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    dlgVer: "WORD" = None
    signature: "WORD" = None
    helpID: "DWORD" = None
    exStyle: "DWORD" = None
    style: "DWORD" = None
    cDlgItems: "WORD" = None
    x: "short" = None
    y: "short" = None
    cx: "short" = None
    cy: "short" = None
# #pragma pack(pop)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def NotifyParentOfSelChange(self) -> "BOOL":
    # TODO: Add your control notification handler code here
    wnd: "CWnd" = None
    hdr: "NMHDR" = None

    # Get the control window
    wnd = GetControlWnd()
    ASSERT_KINDOF(CWnd, wnd)

    # Set up the notification message object
    hdr.code = OSN_SELCHANGE
    hdr.idFrom = .GetWindowLong(wnd.GetSafeHwnd(), GWL_ID)
    hdr.hwndFrom = wnd.GetSafeHwnd()

    # Get the parent
    wnd = wnd.GetParent()
    ASSERT_KINDOF(CWnd, wnd)

    # Send the message
    return wnd.SendMessage(WM_NOTIFY, hdr.idFrom, (DWORD)&hdr)


def NotifyParentOfSelChanging(self) -> "BOOL":
    # TODO: Add your control notification handler code here
    wnd: "CWnd" = None
    hdr: "NMHDR" = None

    # Get the control window
    wnd = GetControlWnd()
    ASSERT_KINDOF(CWnd, wnd)

    # Set up the notification message object
    hdr.code = OSN_SELCHANGING
    hdr.idFrom = .GetWindowLong(wnd.GetSafeHwnd(), GWL_ID)
    hdr.hwndFrom = wnd.GetSafeHwnd()

    # Get the parent
    wnd = wnd.GetParent()
    ASSERT_KINDOF(CWnd, wnd)

    # Send the message
    return wnd.SendMessage(WM_NOTIFY, hdr.idFrom, (DWORD)&hdr)


# Taken from afximpl.h (AfxHelpEnabled)
def IsHelpEnabled() -> "BOOL AFXAPI":
    if AfxGetApp() == None:
        return False

    # help is enabled if the app has a handler for ID_HELP
    info: "AFX_CMDHANDLERINFO" = None

    # check main window first
    pWnd = AfxGetMainWnd()
    if pWnd != None and pWnd.OnCmdMsg(ID_HELP, CN_COMMAND, None, info):
        return True

    # check app last
    return AfxGetApp().OnCmdMsg(ID_HELP, CN_COMMAND, None, info)




def IMPLEMENT_DYNAMIC(arg0, arg1): ...

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(COptionSheet)
    def ON_WM_PAINT():
        def ON_WM_SIZE():
            #}}AFX_MSG_MAP
            def ON_NOTIFY(arg0, arg1, arg2):
                def ON_NOTIFY(arg0, arg1, arg2):
                    def ON_COMMAND(arg0, arg1):
                        def ON_COMMAND(arg0, arg1):
                            def ON_COMMAND(arg0, arg1):
                                def ON_COMMAND(arg0, arg1):
                                    def ON_COMMAND(arg0, arg1):
                                        def ON_COMMAND(arg0, arg1):
                                            def END_MESSAGE_MAP():

                                                #///////////////////////////////////////////////////////////////////////////
                                                # COptionSheet
                                                def CommonConstruct(self, pParentWnd, iSelectPage) -> None:
                                                    ASSERT(iSelectPage >= 0)

                                                    memset(m_psh, 0, len(m_psh))

                                                    m_ListWindow = None
                                                    m_StartPageIndex = iSelectPage
                                                    m_psh.dwFlags = OSH_PROPSHEETPAGE
                                                    m_ButtonYLocOffset = 0
                                                    m_ButtonWidth = 0
                                                    m_AllButtonsWidth = 0
                                                    m_YBorder = 0
                                                    m_XBorder = 0
                                                    m_ButtonSpacing = 0
                                                    m_ButtonHeight = 0
                                                    m_CurrentPage = None
                                                    m_DlgTemplate = None
                                                    m_ListWidth = 200

                                                    if False != IsHelpEnabled():
                                                        m_psh.dwFlags |= OSH_HASHELP


def __init__(self, arg1):
    m_strCaption = _T("")
    CommonConstruct(None, 0)

def __init__(self, pszCaption, pParentWnd, iSelectPage):
    super().__init__()  # was a C++ initializer list: CDialog()
    ASSERT(None != pszCaption)

    m_strCaption = pszCaption
    CommonConstruct(pParentWnd, iSelectPage)

def __init__(self, nIDCaption, pParentWnd, iSelectPage):
    super().__init__()  # was a C++ initializer list: CDialog()
    ASSERT(nIDCaption >= 0)

    VERIFY(m_strCaption.LoadString(nIDCaption))
    CommonConstruct(pParentWnd, iSelectPage)


def Construct(self, nIDCaption, pParentWnd, iSelectPage) -> None:
    ASSERT(0 != nIDCaption)

    m_StartPageIndex = iSelectPage
    m_pParentWnd = pParentWnd
    m_strCaption.LoadString(nIDCaption)


def Construct(self, pszCaption, pParentWnd, iSelectPage) -> None:
    ASSERT(None != pszCaption)

    m_StartPageIndex = iSelectPage
    m_pParentWnd = pParentWnd
    m_strCaption = pszCaption


def __del__(self):
    # FIXME Remove option item containers
    if None != m_DlgTemplate:
        free(m_DlgTemplate)
        m_DlgTemplate = None

    # Get rid of the font
    if None != m_Font.GetSafeHandle():
        m_Font.DeleteObject()

    # Remove buttons
    while False == m_Buttons.IsEmpty():
        del m_Buttons.RemoveHead()

    # Remove all pages
    i: "int" = None
    for i in range(0, m_Pages.GetSize()):
        del m_Pages[i]
        m_Pages[i] = None




#////////////////////////////////////////////////////////////////////////////
#
#	Internal helper methods
#
#////////////////////////////////////////////////////////////////////////////
def CreateDlgTemplate(self, dwStyle, dwExStyle) -> "DLGTEMPLATE":
    size = len(DLGTEMPLATE) + 6
    tmpl = malloc(size)

    memset(tmpl, 0, size)

    # Check the default style
    if dwStyle == (DWORD)-1:
        tmpl.style = DEFAULT_DLG_STYLE
    else:
        tmpl.style = dwStyle

    if dwExStyle == 0:
        tmpl.dwExtendedStyle = DEFAULT_DLG_EXSTYLE
    else:
        tmpl.dwExtendedStyle = dwExStyle

    # Check for using context help
    if m_psh.dwFlags & OSH_WIZARDCONTEXTHELP:
        tmpl.dwExtendedStyle |= WS_EX_CONTEXTHELP

    # Set up default params
    tmpl.cdit = 0
    tmpl.x = 0
    tmpl.y = 0
    tmpl.cx = 100
    tmpl.cy = 100

    return tmpl


def IsWizardMode(self) -> "BOOL":
    return (m_psh.dwFlags & OSH_WIZARD ? True : False)


def ClearFlags(self, flags) -> None:
    # Clear the specified flags
    m_psh.dwFlags &= flags

def SetFlags(self, flags) -> None:
    # Set the specified flags
    m_psh.dwFlags |= flags


def SetModified(self, bModified) -> None:
    ASSERT(True == bModified or False == bModified)

    # Set the pages are modified and update the buttons
    m_Modified = bModified

    UpdateAllButtonsState()



def IsModified(self) -> "BOOL":
    return m_Modified



#////////////////////////////////////////////////////////////////////////////
#
#	Options and settings methods
#
#////////////////////////////////////////////////////////////////////////////
def SetListControl(self, listCtrl) -> None:
    m_ListWindow = listCtrl

def GetListControlWnd(self) -> "CWnd":
    # Get the child list control window
    ASSERT(None != m_ListWindow)
    wnd = m_ListWindow.GetControlWnd()
    ASSERT_KINDOF(CWnd, wnd)
    return wnd



def SetListWidth(self, nWidth) -> None:
    ASSERT(nWidth >= 0)
    m_ListWidth = nWidth


def GetActiveIndex(self) -> "int":
    if None == m_CurrentPage:
        return -1

    return GetPageIndex(m_CurrentPage)


def GetPageIndex(self, page) -> "int":
    ASSERT(None != page)

    for i in range(0, m_Pages.GetSize()):
        if GetPage(i) == page:
            return i

    return - 1


def GetPageCount(self) -> "int":
    return m_Pages.GetSize()



def GetPage(self, nPage) -> "COptionPage":
    ASSERT(nPage >= 0 and nPage < m_Pages.GetSize())
    return m_Pages[nPage].m_Page


def GetPageGroup(self, nPage) -> "COptionPage":
    ASSERT(nPage >= 0 and nPage < m_Pages.GetSize())
    return m_Pages[nPage].m_GroupPage


def GetActivePage(self) -> "COptionPage":
    return m_CurrentPage


#FIXME - must check to not set a new active page!
def SetActivePage(self, newPage) -> "BOOL":
    ASSERT(None != newPage)
    ASSERT_KINDOF(COptionPage, newPage)

    result: "BOOL" = None
    oldPage: "COptionPage" = None

    # Save the current item
    oldPage = m_CurrentPage

    # Destroy the old item
    if None != oldPage:
        result = oldPage.OnKillActive()  # Let it know it is gonna die
        if False == result:
            return False
        oldPage.OnOK()
        oldPage.DestroyWindow()

    # Create the new page and tell it it's active
    CreatePage(newPage)
    newPage.OnSetActive()
    newPage.ShowWindow(SW_SHOW)

    # Find the index
    for i in range(0, m_Pages.GetSize()):
        if newPage == GetPage(i):
            m_PageIndex = i
            break

    # Set the current page
    m_CurrentPage = newPage

    # Set the current selection
    if None != m_ListWindow:
        m_ListWindow.SetSelection(m_CurrentPage)

    # Update all button states
    UpdateAllButtonsState()

    return True


def SetActivePage(self, nPage) -> "BOOL":
    ASSERT(nPage < GetPageCount())

    newPage: "COptionPage" = None

    # Get the new page
    if nPage >= 0:
        newPage = GetPage(nPage)
    else:
        newPage = None

    return SetActivePage(newPage)


def SetTitle(self, lpszText, nStyle) -> None:
    ASSERT(None != lpszText)

    # Reset the internal title
    m_strCaption = _T("")

    if nStyle & OSH_OPTIONTITLE:
        m_strCaption = CString("Options for ")

    m_strCaption += lpszText

    if None != GetSafeHwnd():
        SetWindowText(m_strCaption)


def SetTitle(self, nID, nStyle) -> None:
    result: "BOOL" = None
    str: "CString" = None

    result = str.LoadString(nID)
    ASSERT(False != result)

    SetTitle(str, nStyle)


def SetFinishText(self, lpszText) -> None:
    ASSERT(None != lpszText)

    if True == IsWizardMode():
        wnd: "CWnd" = None

        wnd = GetDlgItem(ID_WIZFINISH)
        if None != wnd:
            wnd.SetWindowText(lpszText)
            wnd.ShowWindow(SW_SHOW)

        wnd = GetDlgItem(ID_WIZBACK)
        if None != wnd:
            wnd.ShowWindow(SW_HIDE)

        wnd = GetDlgItem(ID_WIZNEXT)
        if None != wnd:
            wnd.ShowWindow(SW_HIDE)



def SetWizardButtons(self, dwFlags) -> None:
    m_WizButFlags = dwFlags


def SetWizardMode(self, bFullPage) -> None:
    flags: "DWORD" = None

    flags = OSH_WIZARD
    if True == bFullPage:
        flags |= OSH_WIZARDFULL
    SetWizardButtons(OSWIZB_BACK | OSWIZB_NEXT | OSWIZB_FINISH)
    SetFlags(flags)








#////////////////////////////////////////////////////////////////////////////
#
#	Operations
#
#////////////////////////////////////////////////////////////////////////////
def DoModal(self) -> "INT_PTR":
    result: "INT_PTR" = None
    oldWidth: "int" = None

    # Save the old list control width;
    oldWidth = m_ListWidth
    if True == IsWizardMode():
        m_ListWidth = 0

    # Create the template
    m_DlgTemplate = CreateDlgTemplate(-1, 0)


    # Initialize the modal dialog template
    CDialog.InitModalIndirect(m_DlgTemplate, m_pParentWnd)

    # Enter the modal loop
    result = CDialog.DoModal()

    # Retore!
    m_hDialogTemplate = None
    m_pParentWnd = None

    # Restore the old list control width
    m_ListWidth = oldWidth

    return result



def Create(self, pParentWnd, dwStyle, dwExStyle) -> "BOOL":
    result: "BOOL" = None

    # We do not go into wizard mode here since we cannot statically save the
    # list control width
    ASSERT(True != IsWizardMode())

    # Make sure we are a popup
    dwStyle |= WS_POPUP

    m_DlgTemplate = CreateDlgTemplate(dwStyle, dwExStyle)

    result = CDialog.CreateIndirect(m_DlgTemplate, pParentWnd)

    m_hDialogTemplate = None
    m_pParentWnd = None

    return result


def AddPage(self, page, pGroupPage) -> None:
    ASSERT(None != page)
    ASSERT_KINDOF(COptionPage, page)
    if None != pGroupPage:
        ASSERT_KINDOF(COptionPage, pGroupPage)

    info: "PageInfo" = None

    info = PageInfo
    info.m_Page = page
    info.m_GroupPage = pGroupPage
    info.m_IsGroup = False

    m_Pages.Add(info)


def AddGroup(self, page) -> None:
    ASSERT(page != None)
    ASSERT_KINDOF(COptionPage, page)

    info: "PageInfo" = None

    info = PageInfo
    info.m_Page = page
    info.m_GroupPage = None
    info.m_IsGroup = True

    m_Pages.Add(info)


def RemovePage(self, pPage) -> None:
    # Not implemented yet
    ASSERT(0)


def RemovePage(self, nPage) -> None:
    # Not implemented yet
    ASSERT(0)


def PressButton(self, nButton) -> "BOOL":

    result = False

    match nButton:
        case OSBTN_BACK:
            if True == IsWizardMode():
                result = SendMessage(WM_COMMAND, ID_WIZBACK, 0)
        break

        case OSBTN_NEXT:
            if True == IsWizardMode():
                result = SendMessage(WM_COMMAND, ID_WIZNEXT, 0)
        break

        case OSBTN_FINISH:
            if True == IsWizardMode():
                result = SendMessage(WM_COMMAND, ID_WIZFINISH, 0)
        break

        case OSBTN_OK:
            result = SendMessage(WM_COMMAND, IDOK, 0)
        break

        case OSBTN_APPLYNOW:
            result = SendMessage(WM_COMMAND, ID_APPLY_NOW, 0)
        break

        case OSBTN_CANCEL:
            result = SendMessage(WM_COMMAND, IDCANCEL, 0)
        break

        case OSBTN_HELP:
            result = SendMessage(WM_COMMAND, IDHELP, 0)
        break

        case _:
            ASSERT(0)

    return result


#////////////////////////////////////////////////////////////////////////////
#
#	Initialization methods
#
#////////////////////////////////////////////////////////////////////////////

def CalcTreeRect(self, rect) -> None:
    GetClientRect(rect)
    rect.left = PAGE_SPACING
    rect.right = rect.left + m_ListWidth
    rect.top = PAGE_SPACING
    rect.bottom -= (PAGE_SPACING + m_ButtonSpacing)



def AddButton(self, txt, x, w, id, showButton) -> None:
    btn: "CButton" = None
    rect: "CRect" = None
    rcClient: "CRect" = None

    GetClientRect(rcClient)

    rect.left = x
    rect.right = x + w
    rect.top = rcClient.Height() - (PAGE_SPACING2 + m_ButtonHeight)
    rect.bottom = rect.top + m_ButtonHeight

    btn = CButton()

    style = WS_TABSTOP | BS_DEFPUSHBUTTON

    if True == showButton:
        style |= WS_VISIBLE

    btn.Create(txt, style, rect, self, id)
    btn.SetFont(m_Font)
    m_Buttons.AddTail(btn)

def GetButtonWidth(self, id) -> "int":
    retval = 0

    match id:
        case IDOK:
            case IDCANCEL:
                retval = m_ButtonWidth
        break
        case IDHELP:
            if m_psh.dwFlags & OSH_HASHELP:
                retval = m_ButtonWidth
        break
        case _:
            if True == IsWizardMode():
                match id:
                    case ID_WIZBACK:
                        case ID_WIZNEXT:
                            retval = m_ButtonWidth
                    case ID_WIZFINISH:
                        if m_psh.dwFlags & OSH_WIZARDHASFINISH:
                            retval = m_ButtonWidth
                    break
        else:
            ASSERT(0)
        break

    return 0

def AddButtons(self, addBut) -> "int":
    x: "int" = None
    rcClient: "CRect" = None

    # Add the standard buttons
    GetClientRect(rcClient)

    if True == addBut:
        x = rcClient.Width() - (PAGE_SPACING2 + m_AllButtonsWidth)
    else:
        x = 0

    if True == IsWizardMode():

        # Add the back button
        if True == addBut:
            AddButton("< Back", x, m_ButtonWidth, ID_WIZBACK)
        x += m_ButtonWidth

        # Add the next button
        if True == addBut:
            AddButton("Next >", x, m_ButtonWidth, ID_WIZNEXT)

        # Add in the finish button
        if m_psh.dwFlags & OSH_WIZARDHASFINISH:
            x += (m_ButtonWidth + BUTTON_SPACING)
            if True == addBut:
                AddButton("Finish", x, m_ButtonWidth, ID_WIZFINISH)
        else:
            if True == addBut:
                AddButton("Finish", x, m_ButtonWidth, ID_WIZFINISH, False)

        # Add the finish button
        x += m_ButtonWidth

    else:

        # Add the OK button
        if True == addBut:
            AddButton("OK", x, m_ButtonWidth, IDOK)
        x += m_ButtonWidth

        # Add the Apply button
        if not (m_psh.dwFlags & OSH_NOAPPLYNOW):
            if True == addBut:
                AddButton("Apply", x, m_ButtonWidth, ID_APPLY_NOW)
            x += m_ButtonWidth


    # Add the cancel button
    x += BUTTON_SPACING
    if True == addBut:
        AddButton("Cancel", x, m_ButtonWidth, IDCANCEL)
    x += m_ButtonWidth

    # Add the help button
    if m_psh.dwFlags & OSH_HASHELP:
        x += BUTTON_SPACING
        if True == addBut:
            AddButton("Help", x, m_ButtonWidth, IDHELP)
        x += m_ButtonWidth
    return x


def CalcSpacing(self, buttonFont) -> "BOOL":
    txtMetric: "TEXTMETRIC" = None
    rcClient: "CRect" = None
    rcWindow: "CRect" = None
    page: "COptionPage" = None
    rect: "CRect" = None

    GetClientRect(rcClient)
    GetWindowRect(rcWindow)

    # Get the client area used by the window
    m_XBorder = rcWindow.Width() - rcClient.Width()
    m_YBorder = rcWindow.Height() - rcClient.Height()

    # Get the rect metrics of the font used on the buttons
    dc = GetDC()
    dc.SelectObject(buttonFont)
    dc.GetTextMetrics(txtMetric)
    ReleaseDC(dc)

    # Calculate the height of the buttons and the button spacing
    m_ButtonHeight = (txtMetric.tmHeight + txtMetric.tmExternalLeading) + 10
    m_ButtonYLocOffset = PAGE_SPACING2 + m_ButtonHeight
    m_ButtonSpacing = m_ButtonHeight + PAGE_SPACING
    m_ButtonWidth = BUTTON_WIDTH

    # Adjust the button spacing if in full page wizard mode
    if m_psh.dwFlags & OSH_WIZARDFULL:
        m_ButtonSpacing += PAGE_SPACING

    # Calculate the space needed for the buttons
    m_AllButtonsWidth = 0

    m_AllButtonsWidth = AddButtons(False)

    # Calculate the sizes of the option pages
    m_MaxChildSize.cx = 0
    m_MaxChildSize.cy = 0

    for i in range(0, GetPageCount()):
        result: "BOOL" = None
        tmpl: "CDialogTemplate" = None
        size: "SIZE" = None

        page = GetPage(i)

        # FIXME
        if None != page.GetTemplateName():
            # Create the child dialog and get the rect
            result = tmpl.Load(page.GetTemplateName())
            ASSERT(True == result)

            tmpl.GetSizeInPixels(size)

            # Calc the size
            if size.cx > m_MaxChildSize.cx:
                m_MaxChildSize.cx = size.cx

            if size.cy > m_MaxChildSize.cy:
                m_MaxChildSize.cy = size.cy

    return True


def IsPageAGroup(self, nPage) -> "BOOL":
    ASSERT(nPage >= 0 and nPage < m_Pages.GetSize())
    return m_Pages[nPage].m_IsGroup


def BuildList(self) -> None:
    ASSERT(None != m_ListWindow)

    wnd: "CWnd" = None
    i: "int" = None

    # Get the list control window
    wnd = GetListControlWnd()

    # Create the list control
    m_ListWindow.Create(self, IDC_PAGELIST)

    # Set the controls font
    wnd.SetFont(m_Font)

    # Add the groups
    for i in range(0, GetPageCount()):
        if True == IsPageAGroup(i):
            m_ListWindow.AddGroup(GetPage(i))

    # Add the pages
    for i in range(0, GetPageCount()):
        if False == IsPageAGroup(i):
            m_ListWindow.AddPage(GetPage(i), GetPageGroup(i))

    wnd.ShowWindow(SW_SHOW)


def OnInitDialog(self) -> "BOOL":
    result: "BOOL" = None
    rcClient: "CRect" = None
    width: "int" = None
    height: "int" = None

    # Call the default behaviour
    CDialog.OnInitDialog()

    m_CurrentPage = None

    # Create out button font
    if None != m_Font.GetSafeHandle():
        m_Font.DeleteObject()

    m_Font.Attach(GetStockObject(DEFAULT_GUI_FONT))

    # Set the icon
    if m_psh.dwFlags & OSH_USEHICON and None != m_psh.hIcon:
        SetIcon(m_psh.hIcon, False)

    # Calculate spacing needed by all items
    result = CalcSpacing(m_Font)
    if False == result:
        ASSERT(0)
        DestroyWindow()
        return True

    # Adjust our X position to compensate for the biggest child dialog
    width = m_MaxChildSize.cx
    if m_psh.dwFlags & OSH_WIZARDFULL:
        width += (FULLPAGE_SPACING * 2)
    else:
        width += (PAGE_SPACING * 2)
    if 0 != m_ListWidth:
        width += m_ListWidth + PAGE_SPACING

    if width < m_AllButtonsWidth:
        width = m_AllButtonsWidth

    width += m_XBorder


    # Adjust our X position to compensate for the biggest child dialog
    height = m_YBorder + m_MaxChildSize.cy + m_ButtonSpacing
    if not (m_psh.dwFlags & OSH_WIZARDFULL):
        height += (PAGE_SPACING * 2)

    # Set the new window position
    SetWindowPos(wndTop, 0, 0, width, height, SWP_NOMOVE | SWP_NOZORDER)

    # Set the title
    if 0 != m_strCaption.GetLength():
        SetWindowText(m_strCaption)


    # Add the buttons
    AddButtons()

    # IF we are not in wizard mode, select the first root tree item
    # otherwise, display the first page in the list.
    if False == IsWizardMode():
        rect: "CRect" = None
        # Select the default item
        BuildList()
        CalcTreeRect(rect)
        GetListControlWnd().MoveWindow(rect)

    SetActivePage(m_StartPageIndex)

    SetModified(False)

    # We are done!
    return True  # return TRUE unless you set the focus to a control
    # EXCEPTION: OCX Property Pages should return FALSE



def OnPaint(self) -> None:
    CPaintDC dc(self)  # device context for painting

    clrDark: "COLORREF" = None
    clrLite: "COLORREF" = None

    # Create gfx items
    clrDark = GetSysColor(COLOR_3DSHADOW)
    clrLite = GetSysColor(COLOR_3DHILIGHT)

    if m_psh.dwFlags & OSH_WIZARDFULL:
        rect: "CRect" = None
        # Determine the X and Y position of the dialog in dialog units
        rect.top = FULLPAGE_SPACING
        rect.left = FULLPAGE_SPACING
        rect.right = rect.left + m_MaxChildSize.cx
        rect.bottom = rect.top + m_MaxChildSize.cy


        rect.InflateRect(1, 1, 1, 1)
        dc.Draw3dRect(rect, clrLite, clrDark)
        rect.InflateRect(1, 1, 1, 1)
        dc.Draw3dRect(rect, clrDark, clrLite)
    else:
        rcClient: "CRect" = None
        centerX: "int" = None
        penDark: "CPen" = None
        penLite: "CPen" = None

        penDark.CreatePen(PS_SOLID, 1, clrDark)
        penLite.CreatePen(PS_SOLID, 1, clrLite)

        # Get the client area and adjust to the area we will draw to
        GetClientRect(rcClient)

        centerX = rcClient.left + PAGE_SPACING + PAGE_SPACING2 + m_ListWidth

        rcClient.InflateRect(-PAGE_SPACING2, -PAGE_SPACING2, -PAGE_SPACING2, -(PAGE_SPACING2 + m_ButtonSpacing))

        if 0 != m_ListWidth:
            # Draw the center divider
            dc.SelectObject(penDark)
            dc.MoveTo(centerX, rcClient.top)
            dc.LineTo(centerX, rcClient.bottom)

            dc.SelectObject(penLite)
            dc.MoveTo(centerX + 1, rcClient.top)
            dc.LineTo(centerX + 1, rcClient.bottom)

        # Draw the group box around the child dialogs and the tree control
        dc.Draw3dRect(rcClient, clrDark, clrLite)
        rcClient.InflateRect(-1, -1, -1, -1)
        dc.Draw3dRect(rcClient, clrLite, clrDark)


def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # Adjust the tree control
    if None != m_ListWindow:
        rect: "CRect" = None
        wnd: "CWnd" = None

        CalcTreeRect(rect)

        wnd = GetListControlWnd()
        if False != .IsWindow(wnd.m_hWnd):
            ASSERT_KINDOF(CWnd, wnd)
            GetListControlWnd().MoveWindow(rect)


def CreatePage(self, page) -> None:
    ASSERT(None != page)

    result: "BOOL" = None
    rect: "CRect" = None

    # Determine the X and Y position of the dialog in dialog units
    if m_psh.dwFlags & OSH_WIZARDFULL:
        rect.top = FULLPAGE_SPACING
        rect.left = FULLPAGE_SPACING
    else:
        rect.top = PAGE_SPACING
        rect.left = PAGE_SPACING

    if 0 != m_ListWidth:
        rect.left += (m_ListWidth + PAGE_SPACING)
    rect.right = rect.left + m_MaxChildSize.cx
    rect.bottom = rect.top + m_MaxChildSize.cy

    # Create a modaless dialog
    result = page.Create(rect, self)
    ASSERT(False != result)




def UpdateAllButtonsState(self) -> None:
    # If in wizard mode, process the next/back buttons
    if True == IsWizardMode():
        wnd: "CWnd" = None

        bNextState: "BOOL" = None
        bBackState: "BOOL" = None

        if None == m_CurrentPage:
            bNextState = False
            bBackState = False
        elif 0 == m_PageIndex:
            bNextState = True
            bBackState = False
        elif m_PageIndex == (GetPageCount() - 1):
            bNextState = False
            bBackState = True
        else:
            bNextState = True
            bBackState = True

        # Update the "Next" button
        wnd = GetDlgItem(ID_WIZNEXT)
        if None != wnd:
            wnd.EnableWindow(bNextState)

        # Update the "Back" button
        wnd = GetDlgItem(ID_WIZBACK)
        if None != wnd:
            wnd.EnableWindow(bBackState)

        # Update the "Finish" button
        wnd = GetDlgItem(ID_WIZFINISH)
        if None != wnd:
            wnd.EnableWindow((0 == (m_WizButFlags & OSWIZB_DISABLEDFINISH)) ? True : False)

    if False == IsWizardMode():
        wnd = GetDlgItem(ID_APPLY_NOW)
        if None != wnd:
            wnd.EnableWindow(m_Modified)


def ListSelectionChanged(self, pNMHDR, pResult) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # COptionPage *page;
    #
    # page = m_ListWindow->GetSelection();
    # if(NULL != page) {
    # ASSERT_KINDOF(COptionPage, page);
    # }
    # pResult = SetActivePage(page);



def ListSelectionChanging(self, pNMHDR, pResult) -> None:
    page: "COptionPage" = None

    page = m_ListWindow.GetSelection()
    if None != page:
        ASSERT_KINDOF(COptionPage, page)
    *pResult = SetActivePage(page)






def OnOK(self) -> None:
    # lleo52
    # Active 페이지에 한해서 오케이 명령을 내려준다
    #	for(int i = 0; i < GetPageCount(); i++) {
    #		GetPage(i)->OnOK();
    #	}
    if GetActivePage():
        GetActivePage().OnOK()

    # Ok, time to end it
    EndDialog(IDOK)


def OnFinish(self) -> None:
    for i in range(0, GetPageCount()):
        result = GetPage(i).OnWizardFinish()
        if False == result:
            return

    # Ok, time to end it
    EndDialog(ID_WIZFINISH)


def OnApply(self) -> None:
    if True == IsModified():
        for i in range(0, GetPageCount()):
            result = GetPage(i).OnApply()
            if False == result:
                return
        SetModified(False)


def OnCancel(self) -> None:
    i: "int" = None

    for i in range(0, GetPageCount()):
        result = GetPage(i).OnQueryCancel()
        if False == result:
            return

    # Go reset and cancel everything
    for i in range(0, GetPageCount()):
        GetPage(i).OnReset()
        GetPage(i).OnCancel()

    # Ok, time to end it
    EndDialog(IDCANCEL)


def OnNext(self) -> None:
    result: "LRESULT" = None

    # Make sure there is a current item it has a page
    ASSERT(None != m_CurrentPage)

    # Make sure the Next button is enabled
    wnd = GetDlgItem(ID_WIZNEXT)
    if None == wnd:
        return

    if False == wnd.IsWindowEnabled():
        return

    # Check to see if we can move to the next page
    result = GetPage(m_PageIndex).OnWizardNext()

    match result:
        case -1:
            break
        case 0:
            SetActivePage(m_PageIndex += 1)
        break
        case _:
            if result > 0:
                SetActivePage(result)
        break

    return


def OnBack(self) -> None:
    result: "LRESULT" = None

    # Make sure there is a current item it has a page
    ASSERT(None != m_CurrentPage)

    # Make sure the Next button is enabled
    wnd = GetDlgItem(ID_WIZBACK)
    if None == wnd:
        return

    if False == wnd.IsWindowEnabled():
        return

    # Check to see if we can move to the next page
    result = GetPage(m_PageIndex).OnWizardNext()

    match result:
        case -1:
            break
        case 0:
            SetActivePage(m_PageIndex -= 1)
        break
        case _:
            if result > 0:
                SetActivePage(result)
        break

    return


def EndDialog(self, nEndID) -> None:
    CDialog.EndDialog(nEndID)
