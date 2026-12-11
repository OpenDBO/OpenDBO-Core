# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/ResourceLayer.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/ResourceLayer.cpp` (102 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ResourceLayer.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from GUIEditor import *  # noqa: F403 (it is fine)
from ..resourcelayer import *  # noqa: F403 (it is fine)
from ..LayerMisc import *  # noqa: F403 (it is fine)

from FileViewDlg import *  # noqa: F403 (it is fine)
from ResourceListDlg import *  # noqa: F403 (it is fine)
from ResourceAttributeDlg import *  # noqa: F403 (it is fine)


# CResourceLayer

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        m_bInitialized = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        #	ON_WM_SETCURSOR()
        def ON_WM_SETFOCUS():
            def END_MESSAGE_MAP():


                # CResourceLayer 그리기입니다.

                def OnDraw(self, pDC) -> None:
                    pDoc = GetDocument()
                    # TODO: 여기에 그리기 코드를 추가합니다.


# CResourceLayer 진단입니다.

# #ifdef _DEBUG  (preprocessor? i barely know her)
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)
# #endif //_DEBUG


# CResourceLayer 메시지 처리기입니다.

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if m_bInitialized:
        m_RollUpCtrl.MoveWindow( 0, 0, cx, cy )

def OnSetFocus(self, pOldWnd) -> None:
    CView.OnSetFocus(pOldWnd)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    #CLayerMisc::GetInstance().SetLayer( CLayerMisc::RESOURCE_LAYER );

def OnInitialUpdate(self) -> None:
    CView.OnInitialUpdate()

    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    m_RollUpCtrl.Create( WS_VISIBLE|WS_CHILD, CRect(0,1,190,400), self, IDD_ROLLUPPAGEID )

    #m_RollUpCtrl.InsertPage( "File View", IDD_FILEVIEWDLG, RUNTIME_CLASS( CFileViewDlg ) );
    m_RollUpCtrl.InsertPage( "Resource List", IDD_RESOURCELISTDLG, RUNTIME_CLASS( CResourceListDlg ) )
    m_RollUpCtrl.InsertPage( "Resource Attribute", IDD_RESOURCEATTRIBUTEDLG, RUNTIME_CLASS( CResourceAttributeDlg ) )

    m_RollUpCtrl.ExpandAllPages()

    m_bInitialized = True

def GetRollupDlg(self, eID) -> "CDialog":
    pDialog = None
    pginfo = m_RollUpCtrl.GetPageInfo( eID )
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate

    return pDialog
