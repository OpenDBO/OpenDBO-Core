# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSDoc.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/TSDoc.cpp` (640 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from TSView import *  # noqa: F403 (it is fine)
from TSProjectProperty import *  # noqa: F403 (it is fine)
from TSProjectMainMenuForm import *  # noqa: F403 (it is fine)
from Shape_Link import *  # noqa: F403 (it is fine)
from Shape_GEntityCont import *  # noqa: F403 (it is fine)
from Shape_Note import *  # noqa: F403 (it is fine)
from DirDialog import *  # noqa: F403 (it is fine)
from NtlCipher import *  # noqa: F403 (it is fine)
from ExportEventDlg import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


#////////////////////////////////////////////////////////////////////////
#
#	CTSDoc
#
#////////////////////////////////////////////////////////////////////////


def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def END_MESSAGE_MAP():


            CTSDoc* CTSDoc.s_pInstance = 0


def __init__(self):
    super().__init__()  # was a C++ initializer list: c_nExtentX( 4000 ),
    c_nExtentY( 3000 ),
m_eSelGroupType( eSEL_GROUP_TYPE_INVALID ),
m_pTSSelGroup( None )
    ASSERT( None == s_pInstance )
    s_pInstance = self

def __del__(self):
    m_TSProject.Delete()

def OnNewDocument(self) -> "BOOL":
    if not CDocument.OnNewDocument():
        return False

    return True

def OnOpenDocument(self, lpszPathName) -> "BOOL":
    if not CDocument.OnOpenDocument( lpszPathName ):
        return False

    return True

def Serialize(self, ar) -> None:
    if ar.IsStoring():
        m_TSProject.GetTrigger().Save( ar )
    else:
        m_TSProject.GetTrigger().Load( ar )

def DeleteContents(self) -> None:
    CDocument.DeleteContents()

    m_TSProject.GetTrigger().ClearAll()

    UnSelGroup()
    Unselect()
    OnShapeChange()

def IsProjectLoaded(self) -> "bool":
    return m_TSProject.IsCreated()

def GetProjectMode(self) -> "DWORD":
    return m_TSProject.GetProjectMode()

def GetSelGroupType(self) -> "eSEL_GROUP_TYPE":
    return m_eSelGroupType

def SelMainGroup(self) -> None:
    m_pTSSelGroup = m_TSProject.GetTrigger().GetMainGroup()
    m_eSelGroupType = eSEL_GROUP_TYPE_MAIN

    Unselect()
    UpdateAllViews( None )

def SelExceptGroup(self, tgID) -> None:
    nCnt = m_TSProject.GetTrigger().GetExceptionGroupCnt()
    for i in range(0, nCnt):
        pGroup = m_TSProject.GetTrigger().GetExceptionGroup( i )
        if pGroup.tgID == tgID:
            m_pTSSelGroup = pGroup
            m_eSelGroupType = eSEL_GROUP_TYPE_EXCEPTION

    Unselect()
    UpdateAllViews( None )

def UnSelGroup(self) -> None:
    m_pTSSelGroup = None
    m_eSelGroupType = eSEL_GROUP_TYPE_INVALID

    Unselect()
    UpdateAllViews( None )

def GetShapeAt(self, point) -> "CShape":
    if None == m_pTSSelGroup:
        return None

    Pos: "POSITION" = None

    while True:  # was: for(Pos = m_pTSSelGroup->NoteLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = m_pTSSelGroup.NoteLayer.GetPrev( Pos )

        if pShape.Intersects( point ):
            return pShape

    while True:  # was: for(Pos = m_pTSSelGroup->ContainerLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = m_pTSSelGroup.ContainerLayer.GetPrev( Pos )

        if pShape.Intersects( point ):
            return pShape

    while True:  # was: for(Pos = m_pTSSelGroup->LinkLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = DYNAMIC_DOWNCAST( CShape_Link, m_pTSSelGroup.LinkLayer.GetPrev( Pos ) )

        if pShape.IsCreated() and (pShape).Intersects( point ):
            return pShape

    return None

def GetShapesInRect(self, rect, ShapeList) -> None:
    if None == m_pTSSelGroup:
        return

    Pos: "POSITION" = None

    while True:  # was: for(Pos = m_pTSSelGroup->NoteLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = m_pTSSelGroup.NoteLayer.GetPrev( Pos )

        if pShape.Intersects( rect ) and None == ShapeList.Find( pShape ):
            ShapeList.AddTail( pShape )

    while True:  # was: for(Pos = m_pTSSelGroup->ContainerLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = m_pTSSelGroup.ContainerLayer.GetPrev( Pos )

        if pShape.Intersects( rect ) and None == ShapeList.Find( pShape ):
            ShapeList.AddTail( pShape )

    while True:  # was: for(Pos = m_pTSSelGroup->LinkLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = m_pTSSelGroup.LinkLayer.GetPrev( Pos )

        if pShape.Intersects( rect ) and None == ShapeList.Find( pShape ):
            ShapeList.AddTail( pShape )

def MakeShapesBounds(self, rect) -> None:
    rect.SetRectEmpty()

    if None == m_pTSSelGroup:
        return

    Pos: "POSITION" = None

    while True:  # was: for(Pos = m_pTSSelGroup->NoteLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = m_pTSSelGroup.NoteLayer.GetPrev( Pos )
        rect.UnionRect( rect, pShape.GetBoundBox() )

    while True:  # was: for(Pos = m_pTSSelGroup->ContainerLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = m_pTSSelGroup.ContainerLayer.GetPrev( Pos )
        rect.UnionRect( rect, pShape.GetBoundBox() )

    while True:  # was: for(Pos = m_pTSSelGroup->LinkLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = m_pTSSelGroup.LinkLayer.GetPrev( Pos )
        rect.UnionRect( rect, pShape.GetBoundBox() )

def AddShape(self, pShape) -> None:
    if pShape.IsKindOf( RUNTIME_CLASS(CShape_Link) ):
        AddLinkShape( pShape )
    elif pShape.IsKindOf( RUNTIME_CLASS(CShape_GEntityCont) ):
        AddContainerShape( pShape )
    elif pShape.IsKindOf( RUNTIME_CLASS(CShape_Note) ):
        AddNoteShape( pShape )

def AddLinkShape(self, pShape) -> None:
    if None == m_pTSSelGroup:
        return

    m_pTSSelGroup.LinkLayer.AddTail( pShape )
    OnShapeChange( pShape )

def AddContainerShape(self, pShape) -> None:
    if None == m_pTSSelGroup:
        return

    m_pTSSelGroup.ContainerLayer.AddTail( pShape )
    OnShapeChange( pShape )

def AddNoteShape(self, pShape) -> None:
    if None == m_pTSSelGroup:
        return

    m_pTSSelGroup.NoteLayer.AddTail( pShape )
    OnShapeChange( pShape )

def RemoveShape(self, pShape) -> None:
    if None == m_pTSSelGroup:
        return

    pShape.MakeZombie()
    UpdateConstraints( pShape )

    POSITION Pos, OldPos

    while True:  # was: for(Pos = m_pTSSelGroup->NoteLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        OldPos = Pos
        pShape = m_pTSSelGroup.NoteLayer.GetPrev( Pos )

        if pShape.IsZombie():
            Unselect( pShape )
            m_pTSSelGroup.NoteLayer.RemoveAt( OldPos )
            del pShape

    while True:  # was: for(Pos = m_pTSSelGroup->ContainerLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        OldPos = Pos
        pShape = m_pTSSelGroup.ContainerLayer.GetPrev( Pos )

        if pShape.IsZombie():
            Unselect( pShape )
            m_pTSSelGroup.ContainerLayer.RemoveAt( OldPos )
            del pShape

    while True:  # was: for(Pos = m_pTSSelGroup->LinkLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        OldPos = Pos
        pShape = m_pTSSelGroup.LinkLayer.GetPrev( Pos )

        if pShape.IsZombie():
            Unselect( pShape )
            m_pTSSelGroup.LinkLayer.RemoveAt( OldPos )
            del pShape

    OnShapeChange()

def Render(self, pDC) -> None:
    if None == m_pTSSelGroup:
        return

    Pos: "POSITION" = None

    while True:  # was: for(Pos = m_pTSSelGroup->LinkLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = m_pTSSelGroup.LinkLayer.GetPrev( Pos )
        pShape.Render( pDC )

    while True:  # was: for(Pos = m_pTSSelGroup->ContainerLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = m_pTSSelGroup.ContainerLayer.GetPrev( Pos )
        pShape.Render( pDC )

    while True:  # was: for(Pos = m_pTSSelGroup->NoteLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = m_pTSSelGroup.NoteLayer.GetPrev( Pos )
        pShape.Render( pDC )

def OnShapeChange(self, pShape=None*/) -> None:
    UpdateConstraints( pShape )

    SetModifiedFlag()
    UpdateAllViews( None )

def OnCreateProject(self) -> None:
    # 이전에 열려 있던 프로젝트를 저장한다
    if IsModified():
        nRet = AfxMessageBox( _T("The open project was modified.\nDo you want to save it?"), MB_OKCANCEL )
        if IDCANCEL == nRet:
            return

        DoFileSave()

    # Document를 초기화한다
    OnNewDocument()

    # Project를 생성한다
    clProjProperty: "CTSProjectProperty" = None
    if IDOK == clProjProperty.DoModal():
        OnCloseProject()

        m_TSProject.CreateOnInit( clProjProperty.m_strProjPath, clProjProperty.m_strProjName, clProjProperty.m_dwMode )

        UnSelGroup()
        Unselect()
        UpdateAllViews( None )

        # Main menu 초기화
        g_pProjMainMenuForm.m_ctrTriggerList.ClearAll()
        nSize = m_TSProject.GetTriggerList().GetSize()
        for i in range(0, nSize):
            g_pProjMainMenuForm.m_ctrTriggerList.AddList( m_TSProject.GetTriggerList()[i] )

def OnOpenProject(self) -> None:
    # 이전에 열려 있던 프로젝트를 저장한다
    if IsModified():
        nRet = AfxMessageBox( _T("The open project was modified.\nDo you want to save it?"), MB_OKCANCEL )
        if IDCANCEL == nRet:
            return

        DoFileSave()

    # Document를 초기화한다
    OnNewDocument()

    # 프로젝트를 연다
    CFileDialog clFile( True, None, None, OFN_HIDEREADONLY|OFN_OVERWRITEPROMPT, "TS Project files (*.pro)|*.pro||", None, 0 )
    if IDOK == clFile.DoModal():
        OnCloseProject()

        strPath = clFile.GetPathName()

        m_TSProject.Load( strPath )

        UnSelGroup()
        Unselect()
        UpdateAllViews( None )

        # Main menu 초기화
        g_pProjMainMenuForm.m_ctrTriggerList.ClearAll()
        nSize = m_TSProject.GetTriggerList().GetSize()
        for i in range(0, nSize):
            g_pProjMainMenuForm.m_ctrTriggerList.AddList( m_TSProject.GetTriggerList()[i] )

def OnSaveProject(self) -> None:
    DoFileSave()
    m_TSProject.Save( m_TSProject.GetProjectFullName() )

def OnCloseProject(self) -> None:
    m_TSProject.Delete()

    UnSelGroup()
    Unselect()
    UpdateAllViews( None )

    # Main menu 초기화
    g_pProjMainMenuForm.m_ctrMainMenu.ClearAll()
    g_pProjMainMenuForm.m_ctrTriggerList.ClearAll()

def OnExportTrigger(self) -> None:
    m_clTSMng.Create()

    pTrigger = m_clTSMng.CreateTrigger( m_TSProject.GetTrigger() )

    strPath: "CString" = None
    strPath.Format( _T("%s\\%d.t"), m_TSProject.GetProjectPath(), pTrigger.GetID() )

    list vecList
    vecList.push_back( pTrigger )

    CNtlTSScrSaver clSaver( m_clTSMng.GetEntityFactory() )
    clSaver.Save( strPath.GetString(), vecList )

    m_clTSMng.DeleteTrigger( pTrigger )

    m_clTSMng.Delete()

def OnExportTriggerAll(self) -> None:
    # 이전에 수정된 트리거 정보는 저장한다
    if IsModified():
        nRet = AfxMessageBox( _T("A trigger is being edited.\nDo you want to save it?"), MB_OKCANCEL )
        if IDCANCEL == nRet:
            return

        DoFileSave()

    CDirDialog clDir( m_TSProject.GetProjectPath(), None, None )
    clDir.m_ofn.lpstrTitle = _T("Trigger system export path")
    if IDOK != clDir.DoModal():
        return

    strExportPath = clDir.GetPath()

    strPath: "CString" = None
    CArray<CString, const CString&>& clArray = m_TSProject.GetTriggerList()
    nSize = clArray.GetCount()
    for i in range(0, nSize):
        # 툴의 TS 데이터를 읽어 들인다
        strPath.Format( _T("%s\\%s"), m_TSProject.GetProjectPath(), clArray[i] )

        CFile clFile( strPath.GetString(), CFile.modeRead|CFile.shareDenyWrite )
        CArchive ar( clFile, CArchive.load|CArchive.bNoFlushOnDelete )

        clTrigger: "CTSTrigger" = None
        clTrigger.Load( ar )

        # 데이터를 익스포트한다
        m_clTSMng.Create()

        pTrigger = m_clTSMng.CreateTrigger( clTrigger )

        strPath: "CString" = None
        strPath.Format( _T("%s\\%d.t"), strExportPath, pTrigger.GetID() )

        list vecList
        vecList.push_back( pTrigger )

        CNtlTSScrSaver clSaver( m_clTSMng.GetEntityFactory() )
        clSaver.Save( strPath.GetString(), vecList )

        m_clTSMng.DeleteTrigger( pTrigger )

        m_clTSMng.Delete()

def OnEncryptionTrigger(self) -> None:
    # 이전에 수정된 트리거 정보는 저장한다
    if IsModified():
        nRet = AfxMessageBox( _T("A trigger is being edited.\nDo you want to save it?"), MB_OKCANCEL )
        if IDCANCEL == nRet:
            return

        DoFileSave()

    CFileDialog clFile( True, None, None, OFN_HIDEREADONLY|OFN_OVERWRITEPROMPT, "TS Zip files (*.t)|*.t||", None, 0 )
    if IDOK == clFile.DoModal():
        strPath = clFile.GetPathName()

        # 파일 로딩
        pFile: "FILE" = None
        fopen_s( pFile, strPath, "rb" )
        fseek( pFile, 0, SEEK_END )
        nReadSize = ftell( pFile )
        fseek( pFile, 0, SEEK_SET )
        pReadBuf = char[nReadSize]
        fread( pReadBuf, 1, nReadSize, pFile )
        fclose( pFile )

        # 암호화
        strKey = "dnfldbofmftkfkdgowntpdy"
        Cipher: "CNtlCipher" = None
        Cipher.SetKey( DES_CIPHER, strKey, strKey.GetLength() )
        pEncryptBuf = char[nReadSize+256]
        ZeroMemory( pEncryptBuf, nReadSize+256 )
        nEncSize = Cipher.Encrypt( pReadBuf, nReadSize, pEncryptBuf, nReadSize+256 )

        # 파일에 기록
        szDir = [None] * 1024  # was char[1024]
        szPath = [None] * 1024  # was char[1024]
        szName = [None] * 1024  # was char[1024]
        _splitpath( strPath, szDir, szPath, szName, 0 )
        strOutputName = szDir
        strOutputName += szPath
        strOutputName += szName
        strOutputName += ".e"
        fopen_s( pFile, strOutputName, "wb" )
        fwrite( nReadSize, len(int), 1, pFile )
        fwrite( pEncryptBuf, 1, nEncSize, pFile )
        fclose( pFile )

        del pReadBuf
        del pEncryptBuf

def OnExportEventor(self) -> None:
    clDlg: "CExportEventDlg" = None

    clDlg.DoModal()

def OnListReload(self) -> None:
    OnNewDocument()

    m_TSProject.Reload()

    g_pProjMainMenuForm.m_ctrTriggerList.ClearAll()
    nSize = m_TSProject.GetTriggerList().GetSize()
    for i in range(0, nSize):
        g_pProjMainMenuForm.m_ctrTriggerList.AddList( m_TSProject.GetTriggerList()[i] )

def UpdateConstraints(self, pShape) -> None:
    if None == m_pTSSelGroup:
        return

    while True:  # was: for(POSITION pos = m_pTSSelGroup->LinkLayer.GetTailPosition(); pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = m_pTSSelGroup.LinkLayer.GetPrev( pos )
        pShape.Update()

def Unselect(self, pShape=None*/) -> None:
    if g_pTSView and not g_pTSView.GetSelectionList().IsEmpty():
        if pShape:
            g_pTSView.UnselectShape( pShape )
        else:
            g_pTSView.ClearSelections()

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CDocument.AssertValid()

def Dump(self, dc) -> None:
    CDocument.Dump(dc)
# #endif //_DEBUG
