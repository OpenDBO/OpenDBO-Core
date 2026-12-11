# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/ExportEventDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/ExportEventDlg.cpp` (242 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ExportEventDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from ExportEventDlg import *  # noqa: F403 (it is fine)
from DirDialog import *  # noqa: F403 (it is fine)
from TSUtil import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from ExportEvtTSMng import *  # noqa: F403 (it is fine)
from NtlZip import *  # noqa: F403 (it is fine)
from NtlCipher import *  # noqa: F403 (it is fine)


# CExportEventDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CExportEventDlg::IDD, pParent)
        def m_strTblPath(_T) -> ",":
            def m_strTSPath(_T) -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TABLE_PATH_EDIT, m_strTblPath)
    DDX_Text(pDX, IDC_TS_PATH_EDIT, m_strTSPath)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedTablePath):
        def ON_BN_CLICKED(arg0, OnBnClickedTsPath):
            def END_MESSAGE_MAP():


                # CExportEventDlg 메시지 처리기입니다.

                def OnBnClickedTablePath(self) -> None:
                    CDirDialog clDir( m_strCurPath, None, self )
                    clDir.m_ofn.lpstrTitle = _T("Table path")

                    if IDOK == clDir.DoModal():
                        m_strTblPath = clDir.GetPath()
                        m_strCurPath = m_strTblPath

                        UpdateData( False )

def OnBnClickedTsPath(self) -> None:
    CDirDialog clDir( m_strCurPath, None, self )
    clDir.m_ofn.lpstrTitle = _T("TS path")

    if IDOK == clDir.DoModal():
        m_strTSPath = clDir.GetPath()
        m_strCurPath = m_strTSPath

        UpdateData( False )

def OnOK(self) -> None:
    CDialog.OnOK()

    if m_strTblPath.IsEmpty():
        AfxMessageBox( _T("Table path name is invalid") )
        return

    if m_strTSPath.IsEmpty():
        AfxMessageBox( _T("TS path name is invalid") )
        return

    strExportFolder: "str" = None
    CDirDialog clDir( m_strCurPath, None, self )
    clDir.m_ofn.lpstrTitle = _T("Export table folder")

    if IDOK != clDir.DoModal():
        return

    strExportFolder = clDir.GetPath()

    #////////////////////////////////////////////////////////////////////////
    #
    #	Table
    #
    #////////////////////////////////////////////////////////////////////////

    pTblContainer = CreateTableContainer( m_strTblPath.GetBuffer(), CTable.LOADING_METHOD_BINARY )
    if None == pTblContainer:
        AfxMessageBox( _T("Building tables failed") )
        return

    #////////////////////////////////////////////////////////////////////////
    #
    #	TS eventor <-> Table connection
    #
    #////////////////////////////////////////////////////////////////////////

    clTSMng: "CExportEvtTSMng" = None
    if not clTSMng.Create( m_strTSPath.GetBuffer(), pTblContainer ):
        AfxMessageBox( _T("Building TS Eventor failed") )
        DeleteTableContainer( pTblContainer )
        return

    #////////////////////////////////////////////////////////////////////////
    #
    #	Save eventor
    #
    #////////////////////////////////////////////////////////////////////////

    defList = clTSMng.GetEventMapper()
    it = defList.begin()
    while True:  # was: for(; it != defList.end(); ++it)  TODO(snake): figure out what this loop does
        strName = it.first
        pEvtMapper = it.second

        strPath = strExportFolder
        strPath += strName
        strPath += ".evt"

        if not pEvtMapper.Save( strPath ):
            strMsg: "CString" = None
            strMsg.Format( _T("[%s] build failed"), strPath.c_str() )

            AfxMessageBox( strMsg )

            continue

    DeleteTableContainer( pTblContainer )

    #////////////////////////////////////////////////////////////////////////
    #
    #	Zip
    #
    #////////////////////////////////////////////////////////////////////////

    strZipName = strExportFolder + "temp.zip"

        clZip: "CNtlZip" = None
        if not clZip.OpenZip( strZipName.c_str() ):
            AfxMessageBox( _T("Opening zip failed") )
            return

        FindFileData: "WIN32_FIND_DATA" = None
        hFind = INVALID_HANDLE_VALUE
        str strSearchSpec( strExportFolder + "*" )

        hFind = FindFirstFile( strSearchSpec.c_str(), FindFileData )
        if INVALID_HANDLE_VALUE == hFind:
            AfxMessageBox( _T("Zipping failed") )
            return

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if FILE_ATTRIBUTE_DIRECTORY != (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and '.' != FindFileData.cFileName[0]:
                strFindFileName = FindFileData.cFileName

                if str.npos != strFindFileName.find( ".evt" ):
                    clZip.AddFileToZip( FindFileData.cFileName, True )
        while FindNextFile( hFind, FindFileData ) != 0:

            FindClose( hFind )

    #////////////////////////////////////////////////////////////////////////
    #
    #	Encryption
    #
    #////////////////////////////////////////////////////////////////////////

    strOutputName = strExportFolder + "evt.e"

        # 파일 로딩
        pFile: "FILE" = None
        fopen_s( pFile, strZipName.c_str(), "rb" )
        fseek( pFile, 0, SEEK_END )
        nReadSize = ftell( pFile )
        fseek( pFile, 0, SEEK_SET )
        pReadBuf = char[nReadSize]
        fread( pReadBuf, 1, nReadSize, pFile )
        fclose( pFile )

        # 암호화
        strKey = "dnfldbofmftkfkdgowntpdy"
        Cipher: "CNtlCipher" = None
        Cipher.SetKey( DES_CIPHER, strKey.c_str(), strKey.size() )
        pEncryptBuf = char[nReadSize+256]
        ZeroMemory( pEncryptBuf, nReadSize+256 )
        nEncSize = Cipher.Encrypt( pReadBuf, nReadSize, pEncryptBuf, nReadSize+256 )

        # 파일에 기록
        fopen_s( pFile, strOutputName.c_str(), "wb" )
        fwrite( nReadSize, len(int), 1, pFile )
        fwrite( pEncryptBuf, 1, nEncSize, pFile )
        fclose( pFile )

        del pReadBuf
        del pEncryptBuf
