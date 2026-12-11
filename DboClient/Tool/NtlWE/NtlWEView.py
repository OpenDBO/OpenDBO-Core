# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWEView.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWEView.cpp` (402 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# NtlWEView.cpp : CNtlWEView 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)
from NtlWEView import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from ntlplworldentity import *  # noqa: F403 (it is fine)
from PaletteTerrain import *  # noqa: F403 (it is fine)
from FieldUIManager import *  # noqa: F403 (it is fine)
from MergeUIManager import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)
from NtlWorldBrushTile import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldBrush import *  # noqa: F403 (it is fine)
from NtlWorldMouse import *  # noqa: F403 (it is fine)
from SpawnNestDlg import *  # noqa: F403 (it is fine)
from SpawnManager import *  # noqa: F403 (it is fine)
from SpawnPopupDlg import *  # noqa: F403 (it is fine)
from SpawnGroupBasedPropDlg import *  # noqa: F403 (it is fine)
from SpawnManager import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CNtlWEView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        # 표준 인쇄 명령입니다.
        #ON_COMMAND(ID_FILE_PRINT, CView::OnFilePrint)
        #ON_COMMAND(ID_FILE_PRINT_DIRECT, CView::OnFilePrint)
        #ON_COMMAND(ID_FILE_PRINT_PREVIEW, CView::OnFilePrintPreview)
        def ON_WM_SIZE():
            def ON_WM_LBUTTONDOWN():
                def ON_WM_LBUTTONUP():
                    def ON_WM_MOUSEMOVE():
                        def ON_WM_ERASEBKGND():
                            def ON_WM_KEYDOWN():
                                def ON_WM_MOUSEWHEEL():
                                    def ON_WM_RBUTTONDOWN():
                                        def ON_WM_CONTEXTMENU():
                                            def ON_WM_RBUTTONUP():
                                                def ON_WM_SETCURSOR():
                                                    def ON_WM_LBUTTONDBLCLK():
                                                        def END_MESSAGE_MAP():

                                                            # CNtlWEView 생성/소멸

                                                            def __init__(self):
                                                                pass  # TODO(snake): port the rest of this
                                                                # TODO: 여기에 생성 코드를 추가합니다.


def __del__(self):
    pass  # TODO(snake): port the rest of this

def PreCreateWindow(self, cs) -> "BOOL":
    # TODO: CREATESTRUCT cs를 수정하여 여기에서
    # Window 클래스 또는 스타일을 수정합니다.

    return CView.PreCreateWindow(cs)

# CNtlWEView 그리기

def OnDraw(self, pDC) -> None:
    pDoc = GetDocument()
    ASSERT_VALID(pDoc)
    if not pDoc:
        return

    # TODO: 여기에 원시 데이터에 대한 그리기 코드를 추가합니다.
    #dGETAPP().OnIdle();


# CNtlWEView 인쇄

def OnPreparePrinting(self, pInfo) -> "BOOL":
    # 기본적인 준비
    #return DoPreparePrinting(pInfo);
    return True

def OnBeginPrinting(self, pDC, pInfo) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 인쇄하기 전에 추가 초기화 작업을 추가합니다.

def OnEndPrinting(self, pDC, pInfo) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 인쇄 후 정리 작업을 추가합니다.


# CNtlWEView 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)

def GetDocument(self) -> "CNtlWEDoc":  # 디버그되지 않은 버전은 인라인으로 지정됩니다.
    ASSERT(m_pDocument.IsKindOf(RUNTIME_CLASS(CNtlWEDoc)))
    return m_pDocument
# #endif //_DEBUG


# CNtlWEView 메시지 처리기

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    rc: "RECT" = None
    GetClientRect(rc)
    CNtlWEApplication.GetInstance().Resize(rc.right-rc.left, rc.bottom - rc.top, True, False)

def OnLButtonDown(self, nFlags, point) -> None:
    SetCapture()
    dGET_MOUSE().SetBehavior(MB_LBDN, point.x, point.y, True)

    # update terrain palette modaless in app. level
    if dGET_CUR_PALETTE() == ePM_TERRAIN or dGET_CUR_PALETTE() == ePM_TEXTURE or dGET_CUR_PALETTE() == ePM_DIFFUSE:
        if dKEY(DIK_LCONTROL) and dGET_MOUSE().GetLBOnce():
            dGET_CUR_PALETTE() = ePM_TEXTURE

            pPTDlg = (((AfxGetApp())).m_pFrm.m_pTerrainPalette)
            pPTDlg.UpdateFieldTextureInfo()

    dGETAPP().GetNtlPLWorldEntity().OnBtnDN(point.x, point.y)

    CView.OnLButtonDown(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    ReleaseCapture()
    dGET_MOUSE().SetBehavior(MB_LBDN, point.x, point.y, False)

    dGETAPP().GetNtlPLWorldEntity().OnBtnUP(point.x, point.y)

    CView.OnLButtonUp(nFlags, point)

def OnMouseMove(self, nFlags, point) -> None:
    if dGETAPP().GetNtlPLWorldEntity():
        dGET_MOUSE().SetBehavior(MB_MOVE, point.x, point.y)

        dGETAPP().GetNtlPLWorldEntity().OnBtnMV(point.x, point.y)

    CView.OnMouseMove(nFlags, point)

def OnEraseBkgnd(self, pDC) -> "BOOL":
    #dGETAPP().OnIdle();

    return CView.OnEraseBkgnd(pDC)

def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    #
    # if(nChar == 't' || nChar == 'T')
    # {
    # ((CNtlWEFrm*)(::AfxGetMainWnd()))->OnPaletteTerrain();
    # }
    # else if(nChar == 'o' || nChar == 'O')
    # {
    # ((CNtlWEFrm*)(::AfxGetMainWnd()))->OnPaletteOrnament();
    # }

    CView.OnKeyDown(nChar, nRepCnt, nFlags)

def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    dGET_MOUSE().SetWheelMovement(zDelta)

    return CView.OnMouseWheel(nFlags, zDelta, pt)

def OnRButtonDown(self, nFlags, point) -> None:
    dGET_MOUSE().SetBehavior(MB_RBDN, point.x, point.y, True)

    CView.OnRButtonDown(nFlags, point)

def OnRButtonUp(self, nFlags, point) -> None:
    dGET_MOUSE().SetBehavior(MB_RBDN, point.x, point.y, False)

    CView.OnRButtonUp(nFlags, point)

def IsNMapPropEditingEnable(self) -> "RwBool":
    if dGET_CUR_PALETTE() != ePM_NM_PROP:
        return False

    if dGETHDL().m_pBrushSelector:
        pCurBrush = reinterpret_cast<CNtlWorldBrushTile<CNtlWorldFieldManager>*>(dGETHDL().m_pBrushSelector.GetController())
        if pCurBrush.GetTileNum():
            return True

    return False

def OnContextMenu(self, pWnd, point) -> None:
    if not dGETHDL():
        return

    pt: "POINT" = None
    GetCursorPos(pt)
    ScreenToClient(pt)

    if dGET_CUR_PALETTE() == ePM_SPAWN:
        if dKEY(DIK_LCONTROL) and (GetSpawnInstance().GetOneSpawnSelected() or GetSpawnInstance().GetSpawnSelectedAtLeastOnce()):
            Dlg: "CSpawnPopupDlg" = None
            Dlg.DoModal()
    elif dGET_CUR_PALETTE() == ePM_ORNAMENT:
        if dKEY(DIK_LCONTROL) and dGETHDL().GetCapturedDoodadsNum() > 0:
            CMenu Menu, *pSubMenu

            Menu.LoadMenu(IDR_MENU_OBJECT_POPUP)

            pSubMenu = Menu.GetSubMenu(0)

            for i in range(0, pSubMenu.GetMenuItemCount()):
                state: "CCmdUI" = None

                state.m_nIndexMax = pSubMenu.GetMenuItemCount()

                state.m_nIndex = i

                state.m_nID = pSubMenu.GetMenuItemID(i)

                state.m_pMenu = pSubMenu

                state.DoUpdate(self, True)

            dGETDOC().SetFieldPropMode(EFIELDPROP_MODE_OBJECT)
            pSubMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)

    if IsNMapPropEditingEnable() and dKEY(DIK_LCONTROL):
        CMenu Menu, *pSubMenu

        Menu.LoadMenu(IDR_PROP)

        pSubMenu = Menu.GetSubMenu(0)

        for i in range(0, pSubMenu.GetMenuItemCount()):
            state: "CCmdUI" = None

            state.m_nIndexMax = pSubMenu.GetMenuItemCount()

            state.m_nIndex = i

            state.m_nID = pSubMenu.GetMenuItemID(i)

            state.m_pMenu = pSubMenu

            state.DoUpdate(self, True)

        pSubMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)

    if not dGETHDL().m_pFieldUIManager and not dGETHDL().m_pMergeUIManager:
        return

    if dGET_CUR_PALETTE() != ePM_FIELDUI:
        return

    if dGETHDL().m_pFieldUIManager.IsWorking() and dGETHDL().m_pFieldUIManager.IsCollided(pt.x, pt.y):
        CMenu Menu, *pSubMenu

        Menu.LoadMenu(IDR_FIELD_POP)

        pSubMenu = Menu.GetSubMenu(0)

        for i in range(0, pSubMenu.GetMenuItemCount()):
            state: "CCmdUI" = None

            state.m_nIndexMax = pSubMenu.GetMenuItemCount()

            state.m_nIndex = i

            state.m_nID = pSubMenu.GetMenuItemID(i)

            state.m_pMenu = pSubMenu

            state.DoUpdate(self, True)

        dGETDOC().SetFieldPropMode(EFIELDPROP_MODE_OUTDOOR)
        pSubMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)
    elif dGETHDL().m_pMergeUIManager.IsWorking() and dGETHDL().m_pMergeUIManager.IsCollided(pt.x, pt.y):
        CMenu Menu, *pSubMenu

        Menu.LoadMenu(IDR_MERGE_POP)

        pSubMenu = Menu.GetSubMenu(0)

        for i in range(0, pSubMenu.GetMenuItemCount()):
            state: "CCmdUI" = None

            state.m_nIndexMax = pSubMenu.GetMenuItemCount()

            state.m_nIndex = i

            state.m_nID = pSubMenu.GetMenuItemID(i)

            state.m_pMenu = pSubMenu

            state.DoUpdate(self, True)

        pSubMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)

def OnSetCursor(self, pWnd, nHitTest, message) -> "BOOL":
    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PSTEX) and dGET_CUR_PALETTE() == ePM_SHADOW:
        SetCursor(None)
    else:
        SetCursor(LoadCursor(None, IDC_ARROW))

    return True
    #return CView::OnSetCursor(pWnd, nHitTest, message);

def OnLButtonDblClk(self, nFlags, point) -> None:
    dGET_MOUSE().SetBehavior(MB_LBDC, point.x, point.y, True)

    CView.OnLButtonDblClk(nFlags, point)
