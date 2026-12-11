# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureConverter/TextureConverter/TextureConverterDoc.py

Python module, lovingly hand-ported from `DboClient/Tool/TextureConverter/TextureConverter/TextureConverterDoc.cpp` (161 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TextureConverterDoc.cpp : CTextureConverterDoc 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from TextureConverter import *  # noqa: F403 (it is fine)

from TextureConverterDoc import *  # noqa: F403 (it is fine)
from ..textureconverterdoc import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CTextureConverterDoc

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def END_MESSAGE_MAP():


            # CTextureConverterDoc 생성/소멸

            def __init__(self):
                # TODO: 여기에 일회성 생성 코드를 추가합니다.

                m_sConverFlag.ReadFromIni( _T( "Convert.ini" ) )

                #	m_sConverFlag.nMipLevel = 1;
                #	m_sConverFlag.cFormat = _T( "D3DFMT_L8" );


def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnNewDocument(self) -> "BOOL":
    if not CDocument.OnNewDocument():
        return False

    # TODO: 여기에 다시 초기화 코드를 추가합니다.
    # SDI 문서는 이 문서를 다시 사용합니다.

    FileFinder: "CFileFind" = None

    if m_sConverFlag.cInputPath.GetLength():
        SetCurrentDirectory( m_sConverFlag.cInputPath.GetBuffer() )

    bWorking = FileFinder.FindFile( m_sConverFlag.cFilter.GetBuffer() )
    while bWorking:
        bWorking = FileFinder.FindNextFile()

        ConvertFile( FileFinder.GetFileName() )

    return True


# CTextureConverterDoc serialization

def Serialize(self, ar) -> None:
    if ar.IsStoring():
        pass  # TODO(snake): port the rest of this
        # TODO: 여기에 저장 코드를 추가합니다.
    else:
        pass  # TODO(snake): port the rest of this
        # TODO: 여기에 로딩 코드를 추가합니다.


# CTextureConverterDoc 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CDocument.AssertValid()

def Dump(self, dc) -> None:
    CDocument.Dump(dc)
# #endif //_DEBUG


# CTextureConverterDoc 명령

def ConvertFile(self, rcFileName) -> "BOOL":
    m_cFileNameList.AddTail( rcFileName )
    Command: "CString" = None

    if m_sConverFlag.cInputPath.GetLength() == 0:
        if m_sConverFlag.cOutputPath.GetLength() == 0:
            Command.Format( _T( "texconv %s %s" ), m_sConverFlag.cFlagString.GetBuffer(), rcFileName.GetBuffer() )
        else:
            Command.Format( _T( "texconv %s -o %s %s" ), m_sConverFlag.cFlagString.GetBuffer(), m_sConverFlag.cOutputPath.GetBuffer(), rcFileName.GetBuffer() )
    else:
        if m_sConverFlag.cOutputPath.GetLength() == 0:
            Command.Format( _T( "..\\texconv %s %s" ), m_sConverFlag.cFlagString.GetBuffer(), rcFileName.GetBuffer() )
        else:
            Command.Format( _T( "..\\texconv %s -o ..\\%s %s" ), m_sConverFlag.cFlagString.GetBuffer(), m_sConverFlag.cOutputPath.GetBuffer(), rcFileName.GetBuffer() )

    system( Command.GetBuffer() )

    # STARTUPINFO				StartupInfo;
    # PROCESS_INFORMATION		ProcessInfo;
    #
    # ZeroMemory( &StartupInfo, sizeof( STARTUPINFO ) );
    # StartupInfo.cb = sizeof( STARTUPINFO );
    #
    # ZeroMemory( &ProcessInfo, sizeof( PROCESS_INFORMATION ) );
    #
    # if( CreateProcess( NULL, Command.GetBuffer(), NULL, NULL, FALSE, NORMAL_PRIORITY_CLASS, NULL, NULL, &StartupInfo, &ProcessInfo ) == FALSE )
    # {
    # DWORD dwErr = GetLastError();
    # return FALSE;
    # }

    return True

def GetFileName(self, nFileIndex) -> "CString":
    if nFileIndex >= GetFileCount():
        return None

    return &(m_cFileNameList.GetAt( m_cFileNameList.FindIndex( nFileIndex ) ))

def GetFileCount(self) -> "int":
    return m_cFileNameList.GetCount()
