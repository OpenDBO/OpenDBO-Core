# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/TrueColorToolBar.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/control/TrueColorToolBar.cpp` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# =========================================================================
# ====                                                                     ====
# ====                          D C U t i l i t y                          ====
# ====                                                                     ====
# =============================================================================
# ====                                                                     ====
# ====    File name           :  TrueColorToolBar.cpp                      ====
# ====    Project name        :  Tester                                    ====
# ====    Project number      :  ---                                       ====
# ====    Creation date       :  13/1/2003                                 ====
# ====    Author(s)           :  Dany Cantin                               ====
# ====                                                                     ====
# ====                  Copyright ?DCUtility  2003                        ====
# ====                                                                     ====
# =============================================================================
# ===========================================================================

from stdafx import *  # noqa: F403 (it is fine)
from TrueColorToolBar import *  # noqa: F403 (it is fine)
from ..truecolortoolbar import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CTrueColorToolBar

def __init__(self):
    m_bDropDown = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY_REFLECT(arg0, arg1):
        def END_MESSAGE_MAP():

            #///////////////////////////////////////////////////////////////////////////
            # CTrueColorToolBar message handlers
            def LoadTrueColorToolBar(self, nBtnWidth, uToolBar, uToolBarHot, uToolBarDisabled) -> "BOOL":
                if not SetTrueColorToolBar(TB_SETIMAGELIST, uToolBar, nBtnWidth):
                    return False

                if uToolBarHot:
                    if not SetTrueColorToolBar(TB_SETHOTIMAGELIST, uToolBarHot, nBtnWidth):
                        return False

                if uToolBarDisabled:
                    if not SetTrueColorToolBar(TB_SETDISABLEDIMAGELIST, uToolBarDisabled, nBtnWidth):
                        return False

                return True


def SetTrueColorToolBar(self, uToolBarType, uToolBar, nBtnWidth) -> "BOOL":
    cImageList: "CImageList" = None
    cBitmap: "CBitmap" = None
    bmBitmap: "BITMAP" = None

    if not cBitmap.Attach(LoadImage(AfxGetResourceHandle(), MAKEINTRESOURCE(uToolBar), IMAGE_BITMAP, 0, 0, LR_DEFAULTSIZE|LR_CREATEDIBSECTION)) or not cBitmap.GetBitmap(bmBitmap):
        return False

    CSize cSize(bmBitmap.bmWidth, bmBitmap.bmHeight)
    nNbBtn = cSize.cx/nBtnWidth
    rgb = (bmBitmap.bmBits)
    rgbMask = RGB(rgb[0].rgbtRed, rgb[0].rgbtGreen, rgb[0].rgbtBlue)

    if not cImageList.Create(nBtnWidth, cSize.cy, ILC_COLOR24|ILC_MASK, nNbBtn, 0):
        return False

    if cImageList.Add(cBitmap, rgbMask) == -1:
        return False

    SendMessage(uToolBarType, 0, cImageList.m_hImageList)
    cImageList.Detach()
    cBitmap.Detach()

    return True

def AddDropDownButton(self, pParent, uButtonID, uMenuID) -> None:
    if not m_bDropDown:
        GetToolBarCtrl().SendMessage(TB_SETEXTENDEDSTYLE, 0, TBSTYLE_EX_DRAWDDARROWS)
        m_bDropDown = True

    SetButtonStyle(CommandToIndex(uButtonID), TBSTYLE_DROPDOWN)

    DropDownInfo: "stDropDownInfo" = None
    DropDownInfo.pParent = pParent
    DropDownInfo.uButtonID = uButtonID
    DropDownInfo.uMenuID = uMenuID
    m_lstDropDownButton.Add(DropDownInfo)

def OnTbnDropDown(self, pNMHDR, pResult) -> None:
    pNMTB = LPNMTOOLBAR(pNMHDR)
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    for i in range(0, m_lstDropDownButton.GetSize()):

        DropDownInfo = m_lstDropDownButton.GetAt(i)

        if DropDownInfo.uButtonID == UINT(pNMTB.iItem):

            menu: "CMenu" = None
            menu.LoadMenu(DropDownInfo.uMenuID)
            pPopup = menu.GetSubMenu(0)

            rc: "CRect" = None
            SendMessage(TB_GETRECT, pNMTB.iItem, (LPARAM)&rc)
            ClientToScreen(rc)

            pPopup.TrackPopupMenu(TPM_LEFTALIGN|TPM_LEFTBUTTON|TPM_VERTICAL, rc.left, rc.bottom, DropDownInfo.pParent, rc)
            break

    *pResult = 0
