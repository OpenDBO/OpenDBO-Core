# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/GUIResourceView.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/GUIResourceView.cpp` (418 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# GUIResourceView.cpp : CGUIResourceView 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from GUIEditor import *  # noqa: F403 (it is fine)

from GUIEditorDoc import *  # noqa: F403 (it is fine)
from GUIResourceView import *  # noqa: F403 (it is fine)
from GUIDebugView import *  # noqa: F403 (it is fine)
from GUIFileView import *  # noqa: F403 (it is fine)
from ..guiresourceview import *  # noqa: F403 (it is fine)

from LayerMisc import *  # noqa: F403 (it is fine)
from RectInfoDlg import *  # noqa: F403 (it is fine)
from SurfaceAttributeDlg import *  # noqa: F403 (it is fine)
from ResourceAttributeDlg import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif

g_pResourceView = None

# CGUIResourceView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_LBUTTONDOWN():
            def ON_WM_SIZE():
                def ON_WM_MOUSEMOVE():
                    def ON_WM_LBUTTONUP():
                        def ON_WM_CREATE():
                            def ON_WM_MOUSEWHEEL():
                                def ON_WM_TIMER():
                                    def ON_WM_RBUTTONUP():
                                        def ON_WM_RBUTTONDOWN():
                                            def ON_WM_DESTROY():
                                                def ON_WM_KEYDOWN():
                                                    def END_MESSAGE_MAP():

                                                        # CGUIResourceView 생성/소멸

                                                        def __init__(self):
                                                            # TODO: 여기에 생성 코드를 추가합니다.
                                                            m_ptRBtnDown = CPoint( 0, 0 )
                                                            m_bInitialized = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def PreCreateWindow(self, cs) -> "BOOL":
    # TODO: CREATESTRUCT cs를 수정하여 여기에서
    # Window 클래스 또는 스타일을 수정합니다.

    return CScrollView.PreCreateWindow(cs)

# CGUIResourceView 그리기

def OnDraw(self, pDC) -> None:
    pDoc = GetDocument()
    ASSERT_VALID(pDoc)
    if not pDoc:
        return

    # TODO: 여기에 원시 데이터에 대한 그리기 코드를 추가합니다.
    g_DevILImage.DrawMemDC( m_dcBuffer.GetMDC(), 0, 0 )
    m_selectBox.Erase()

    CRect src,dest
    src = m_CoordMgr.GetSrcRect()
    dest = m_CoordMgr.GetDestRect()

    .StretchBlt( pDC.GetSafeHdc(), dest.left, dest.top, dest.right, dest.bottom, m_dcBuffer.GetHDC(), src.left, src.top, src.right, src.bottom, SRCCOPY )

    pView = CLayerMisc.GetInstance().GetLayer( CLayerMisc.SURFACE_LAYER )
    pDlg = pView ? pView.GetRollupDlg( CSurfaceLayer.RECTINFODLG ) : None
    #pDlg->SetSrcRect( src );
    #pDlg->SetOffset( m_CoordMgr.GetOffset() );
    if pDlg:  # the layer bar is filled after the first paint
        pDlg.SetSelectedRect( CRect( m_selectBox.GetCurRect() ) )

    m_dcBuffer.FillColor()  # 버퍼 지우기.

def OnInitialUpdate(self) -> None:
    CScrollView.OnInitialUpdate()
    sizeTotal: "CSize" = None
    # TODO: 이 뷰의 전체 크기를 계산합니다.
    sizeTotal.cx = sizeTotal.cy = 100
    SetScrollSizes(MM_TEXT, sizeTotal)

    m_bInitialized = True


# CGUIResourceView 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CScrollView.AssertValid()

def Dump(self, dc) -> None:
    CScrollView.Dump(dc)

def GetDocument(self) -> "CGUIEditorDoc":  # 디버그되지 않은 버전은 인라인으로 지정됩니다.
    ASSERT(m_pDocument.IsKindOf(RUNTIME_CLASS(CGUIEditorDoc)))
    return m_pDocument
# #endif //_DEBUG


# CGUIResourceView 메시지 처리기


def OnLButtonDown(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if nFlags & MK_RBUTTON:

        return

    fixpoint: "CPoint" = None
    fixpoint = m_CoordMgr.FixMousePt( point )

    m_selectBox.BoxBegin( fixpoint )
    m_selectBox.Draw( fixpoint )

    # 여백 공간위치시 이동
    SetTimer( 0, 40, None )

    Invalidate( False )

    CScrollView.OnLButtonDown(nFlags, point)

def OnSize(self, nType, cx, cy) -> None:
    CScrollView.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if m_dcBuffer.GetMDC():
        m_dcBuffer.Delete()

    m_CoordMgr.SetClientRect( cx, cy )
    ResizeBuffer()

    #if( m_bInitialized )
    #{
    #	CSurfaceLayer* pView = (CSurfaceLayer*)CLayerMisc::GetInstance().GetLayer( CLayerMisc::SURFACE_LAYER );
    #	CRectInfoDlg* pDlg = (CRectInfoDlg*)pView->GetRollupDlg( CSurfaceLayer::RECTINFODLG );
    #	pDlg->SetClientRect( CRect( 0, 0, cx, cy ) );
    #}

def OnMouseMove(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if nFlags == MK_LBUTTON:
        fixpoint: "CPoint" = None
        fixpoint = m_CoordMgr.FixMousePt( point )

        if fixpoint.x > m_selectBox.GetCurRect().left:
            fixpoint.x += 1
        if fixpoint.y > m_selectBox.GetCurRect().top:
            fixpoint.y += 1
        m_selectBox.Draw( fixpoint )

        Invalidate( False )
    elif nFlags == MK_RBUTTON and m_CoordMgr.IsScrollNeed():
        CPoint ptDiff( 0, 0 )
        ptDiff.x = ( ( m_ptRBtnDown.x - point.x ) / m_CoordMgr.GetFixXScaleFactor() * 2 )
        ptDiff.y = ( ( m_ptRBtnDown.y - point.y ) / m_CoordMgr.GetFixYScaleFactor() * 2 )

        m_ptRBtnDown = point

        m_CoordMgr.MoveOffset( ptDiff )

        Invalidate( False )

    pView = CLayerMisc.GetInstance().GetLayer( CLayerMisc.SURFACE_LAYER )
    pDlg = pView.GetRollupDlg( CSurfaceLayer.RECTINFODLG )
    pDlg.SetMousePoint( m_CoordMgr.FixMousePt( point ) )
    #pDlg->SetOriMousePoint( point );

    CScrollView.OnMouseMove(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    m_selectBox.BoxEnd()
    KillTimer( 0 )

    # 속성창에 선택박스 정보 출력.
    UpdateRectInfo()

    # Debug View에 선택영역 설정
    #ShowSelected();

    # 이름 비우기.
    pLayer = CLayerMisc.GetInstance().GetLayer( CLayerMisc.SURFACE_LAYER )
    pDlg = pLayer.GetRollupDlg( CSurfaceLayer.SURFACEATTRIBUTEDLG )
    pDlg.SetName( CString( "" ) )

    CLayerMisc.GetInstance().SetLayer( CLayerMisc.SURFACE_LAYER )

    CScrollView.OnLButtonUp(nFlags, point)

def OnCreate(self, lpCreateStruct) -> "int":
    if CScrollView.OnCreate(lpCreateStruct) == -1:
        return -1

    m_selectBox.Create( GetSafeHwnd(), False )
    m_CoordMgr.Create( self, 20 )

    return 0

def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    m_CoordMgr.SetMouseDelta( -zDelta )
    Invalidate( True )

    m_CoordMgr.SetPtToCenter( pt )

    return CScrollView.OnMouseWheel(nFlags, zDelta, pt)

def LoadImage(self, strFullPath, strFileName) -> "BOOL":
    bResult = True

    if not g_DevILImage.Load( self, strFullPath ):
        bResult = False

    m_selectBox.ClearRects()
    #m_CoordMgr.Reset();
    m_CoordMgr.SetImageRect( CRect( 0, 0, g_DevILImage.GetWidth(), g_DevILImage.GetHeight() ) )

    #속성창에 파일이름 출력.
    pLayer = CLayerMisc.GetInstance().GetLayer( CLayerMisc.RESOURCE_LAYER )
    pDlg = pLayer.GetRollupDlg( CResourceLayer.RESOURCEATTRIBUTEDLG )
    pDlg.SetBlank()

    if bResult:
        pDlg.SetFileName( strFileName )

    UpdateRsrInfo( strFileName )

    ResizeBuffer()

    Invalidate( False )

    return bResult

def OnTimer(self, nIDEvent) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if nIDEvent == 0:
        point: "CPoint" = None
        GetCursorPos(point)
        ScreenToClient( point )
        eRect = m_CoordMgr.PtInMargin( point )
        m_CoordMgr.MarginMove( eRect )
        if eRect != CCoordManager.CENTER:
            Invalidate( False )

    CScrollView.OnTimer(nIDEvent)

def OnRButtonUp(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    ReleaseCapture()
    m_ptRBtnDown = CPoint( 0, 0 )

    CScrollView.OnRButtonUp(nFlags, point)

def OnRButtonDown(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if nFlags & MK_LBUTTON:
        return

    SetCapture()
    m_ptRBtnDown = point

    CScrollView.OnRButtonDown(nFlags, point)

def OnDestroy(self) -> None:
    CScrollView.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

def ResizeBuffer(self) -> None:
    if m_dcBuffer.GetMDC():
        m_dcBuffer.Delete()

    INT cx, cy

    if g_DevILImage.GetWidth() > m_CoordMgr.GetViewRect().Width():
        cx = g_DevILImage.GetWidth()
    else:
        cx = m_CoordMgr.GetViewRect().Width()

    if g_DevILImage.GetHeight() > m_CoordMgr.GetViewRect().Height():
        cy = g_DevILImage.GetHeight()
    else:
        cy = m_CoordMgr.GetViewRect().Height()

    m_dcBuffer.Create( self, cx, cy )

    # 선택박스 영역도 조정.
    m_selectBox.SetDC( m_dcBuffer.GetMDC() )
    m_selectBox.UpdateClientSize( g_DevILImage.GetWidth(), g_DevILImage.GetHeight() )

def SetSelectBox(self, rcRect) -> None:
    pt: "CPoint" = None

    pt.x = rcRect.left
    pt.y = rcRect.top

    m_selectBox.BoxBegin( pt )

    pt.x = rcRect.right
    pt.y = rcRect.bottom

    m_selectBox.Draw( pt )
    m_selectBox.BoxEnd()

    UpdateRectInfo()

def UpdateRectInfo(self) -> None:
    pLayer = CLayerMisc.GetInstance().GetLayer( CLayerMisc.SURFACE_LAYER )
    pDlg = pLayer.GetRollupDlg( CSurfaceLayer.SURFACEATTRIBUTEDLG )

    CRect rcBox( m_selectBox.GetCurRect() )
    pDlg.SetRect( rcBox )
    pDlg.SetUV( rcBox )

    Invalidate( False )

def ShowSelected(self) -> None:
    rcSelect = m_selectBox.GetCurRect()
    sizeRect: "CSize" = None

    sizeRect.cx = rcSelect.Width()
    sizeRect.cy = rcSelect.Height()

    g_pDebugView.SetScrollSizes( MM_TEXT, sizeRect )
    g_pDebugView.Invalidate( True )

def UpdateRsrInfo(self, strFilename) -> None:
    pData = g_pDocument.GetDataManager().GetResourceDataFromFilename( strFilename )

    pLayer = CLayerMisc.GetInstance().GetLayer( CLayerMisc.SURFACE_LAYER )
    pDlg = pLayer.GetRollupDlg( CSurfaceLayer.SURFACEATTRIBUTEDLG )

    if not pData:
        pDlg.SetResourceInfo( CString( "" ), CString( "" ) )
        return

    pDlg.SetResourceInfo( pData._strName, g_pDocument.GetDataManager().GetRsrFileName() )
def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    # TODO: Add your message handler code here and/or call default
    if nChar == '1':
        g_DevILImage.SetShowAlpha( not g_DevILImage.GetShowAlpha() )
        Invalidate( False )

    CScrollView.OnKeyDown(nChar, nRepCnt, nFlags)
