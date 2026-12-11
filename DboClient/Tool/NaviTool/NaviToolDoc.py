# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/NaviToolDoc.py

Python module, lovingly hand-ported from `DboClient/Tool/NaviTool/NaviToolDoc.cpp` (244 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# NaviToolDoc.cpp : CNaviToolDoc 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from NaviTool import *  # noqa: F403 (it is fine)

from NaviToolDoc import *  # noqa: F403 (it is fine)

from DirDialog import *  # noqa: F403 (it is fine)
from DlgPathExport import *  # noqa: F403 (it is fine)
from PathEngine import *  # noqa: F403 (it is fine)

from NaviTestBed import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CNaviToolDoc

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_COMMAND(arg0, OnLoadWorldData):
            def ON_COMMAND(arg0, OnSavePathData):
                def ON_COMMAND(arg0, OnLoadPathData):
                    def ON_COMMAND(arg0, OnProjectViewTotalMemory):
                        def END_MESSAGE_MAP():


                            # CNaviToolDoc 생성/소멸

                            # the path engine dll of the platform, copied next to the executable by the build
                            # #ifdef _WIN64
                            PATH_ENGINE_DLL = "PathEngine_x64"
                            # #else
                            PATH_ENGINE_DLL = "PathEngine"
                            # #endif

                            def __init__(self):
                                szBuff = [None] * 4096  # was char[4096]
                                GetCurrentDirectory( 4096, szBuff )

                                m_strPath = szBuff

                                if not CPathEngine.GetInstance().Create( PATH_ENGINE_DLL ):
                                    AfxMessageBox( "The path engine creation failed.\nCan not find " PATH_ENGINE_DLL ".dll" )

def __del__(self):
    CPathEngine.GetInstance().Delete()

def OnNewDocument(self) -> "BOOL":
    if not CDocument.OnNewDocument():
        return False

    # TODO: 여기에 재초기화 코드를 추가합니다.
    # SDI 문서는 이 문서를 다시 사용합니다.

    return True




# CNaviToolDoc serialization

def Serialize(self, ar) -> None:
    if ar.IsStoring():
        pass  # TODO(snake): port the rest of this
        # TODO: 여기에 저장 코드를 추가합니다.
    else:
        pass  # TODO(snake): port the rest of this
        # TODO: 여기에 로딩 코드를 추가합니다.


# CNaviToolDoc 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CDocument.AssertValid()

def Dump(self, dc) -> None:
    CDocument.Dump(dc)
# #endif //_DEBUG


# CNaviToolDoc 명령

def OnLoadWorldData(self) -> None:
    szBuff = [None] * 4096  # was char[4096]
    GetCurrentDirectory( 4096, szBuff )

    CDirDialog clDirDlg( m_strPath )

    clDirDlg.m_ofn.lpstrTitle = _T("Import world data")

    if IDOK != clDirDlg.DoModal():
        return

    m_strPath = clDirDlg.GetPath()

    SetCurrentDirectory( szBuff )

    if not CPathEngine.GetInstance().ImportWorldData( m_strPath ):
        AfxMessageBox( "The loading world data failed." )
        return

    AfxMessageBox("ImportWorldData Success")

def OnSavePathData(self) -> None:
    dlgExport: "CDlgPathExport" = None

    nResult = dlgExport.DoModal()

    if IDCANCEL == nResult:
        return
    elif ID_BTN_PATH_EXPORT_ALL == nResult:
        szBuff = [None] * 4096  # was char[4096]
        GetCurrentDirectory( 4096, szBuff )

        CDirDialog clDirDlg( m_strPath )

        clDirDlg.m_ofn.lpstrTitle = _T("Export path data")

        if IDOK != clDirDlg.DoModal():
            return

        m_strPath = clDirDlg.GetPath()

        SetCurrentDirectory( szBuff )

        if not CPathEngine.GetInstance().ExportPathData( m_strPath ):
            AfxMessageBox( "The exporting path data failed." )
    else:
        list: "mapdef_ExportList" = None
        dlgExport.GetExportList( list )

        szBuff = [None] * 4096  # was char[4096]
        GetCurrentDirectory( 4096, szBuff )

        CDirDialog clDirDlg( m_strPath )

        clDirDlg.m_ofn.lpstrTitle = _T("Export path data")

        if IDOK != clDirDlg.DoModal():
            return

        m_strPath = clDirDlg.GetPath()

        SetCurrentDirectory( szBuff )

        if not CPathEngine.GetInstance().ExportPathDataSelect( m_strPath, list ):
            AfxMessageBox( "The exporting path data failed." )

def OnLoadPathData(self) -> None:
    szBuff = [None] * 4096  # was char[4096]
    GetCurrentDirectory( 4096, szBuff )

    CDirDialog clDirDlg( m_strPath )

    clDirDlg.m_ofn.lpstrTitle = _T("Load path data")

    if IDOK != clDirDlg.DoModal():
        return

    m_strPath = clDirDlg.GetPath()

    SetCurrentDirectory( szBuff )

    if not CPathEngine.GetInstance().LoadPathData( m_strPath ):
        AfxMessageBox( "The loading path data failed." )

    #NAVI_INST_HANDLE hHandle = CPathEngine::GetInstance()->CreateInstanceHandler( 12 );
    #sNAVI_POS vPos( 300.f, 0.f, 300.f );
    #iMesh* pMesh = CPathEngine::GetInstance()->GetNearstMesh( hHandle, vPos );
    #GetNaviTestBed()->SetMesh( pMesh );
    #CPathEngine::GetInstance()->GetInstance()->DeleteInstanceHandler( hHandle );

    #// Count vertex count
    #int nVertexCount = CPathEngine::GetInstance()->GetWorldVertexCount( hHandle );
    #
    #// Create vertex buffer
    #sNAVI_VERTEX* pBuffer = new sNAVI_VERTEX[nVertexCount];
    #CPathEngine::GetInstance()->GetWorldVertexToBuffer( hHandle, pBuffer );

    #CRenderingFramework::GetInstance()->SetWorldVertex( pBuffer, nVertexCount );

    #CPathEngine::GetInstance()->GetInstance()->DeleteInstanceHandler( hHandle );

    #delete pBuffer;


def OnProjectViewTotalMemory(self) -> None:
    ulTotalMemory = CPathEngine.GetInstance().GetTotalMemory()

    strString: "CString" = None
    strString.Format( _T("Total memory is %u"), ulTotalMemory )

    AfxMessageBox( strString )
