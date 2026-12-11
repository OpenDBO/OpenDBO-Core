# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureConverter/TextureConverter/TextureConverterDoc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureConverter/TextureConverter/TextureConverterDoc.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TextureConverterDoc.h : CTextureConverterDoc 클래스의 인터페이스
#


# pragma once: Python only imports a module once, so this is now a feature


@dataclass  # was a struct
class SConvertFlag:
    self.cInputPath: "CString" = None
    self.cOutputPath: "CString" = None
    self.cFilter: "CString" = None

    self.nMipLevel: "int" = None
    self.cFormat: "CString" = None

    self.cFlagString: "CString" = None

    def __init__(self):
        nMipLevel = 0
        cFlagString.Empty()

    def ReadFromIni(self, pFileName) -> None:
        szFileName = [None] * 256  # was TCHAR[256]
        szBuffer = [None] * 256  # was TCHAR[256]

        GetCurrentDirectory( 256, szFileName )
        _stprintf( szFileName, _T( "%s\\%s" ), szFileName, pFileName )

        GetPrivateProfileString( _T( "File" ), _T( "InputPath" ), _T( "Input" ), szBuffer, 256, szFileName )
        cInputPath = szBuffer

        GetPrivateProfileString( _T( "File" ), _T( "OuputPath" ), _T( "Output" ), szBuffer, 256, szFileName )
        cOutputPath = szBuffer

        GetPrivateProfileString( _T( "File" ), _T( "Filter" ), _T( "*.png" ), szBuffer, 256, szFileName )
        cFilter = szBuffer

        GetPrivateProfileString( _T( "Convert" ), _T( "Format" ), None, szBuffer, 256, szFileName )
        cFormat = szBuffer

        nMipLevel = GetPrivateProfileInt( _T( "Convert" ), _T( "MipLevel" ), 0, szFileName )

        cFlagString.Empty()
        Flag: "CString" = None

        if nMipLevel > 0:
            Flag.Format( _T( " -m %d" ), nMipLevel )

            cFlagString.Append( Flag )

        if cFormat.GetLength() > 0:
            Flag.Format( _T( " -f %s" ), cFormat.GetBuffer() )

            cFlagString.Append( Flag )


    def GetString(self) -> "CString":
        return &cFlagString


class CTextureConverterDoc(CDocument):
    # protected:  (we are all consenting adults here)  # serialization에서만 만들어집니다.
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # 특성
        # public:  (we are all consenting adults here)

    # 작업
    # public:  (we are all consenting adults here)

    # 재정의
    # public:  (we are all consenting adults here)
    def OnNewDocument(self) -> "BOOL": ...
    def Serialize(self, ar) -> None: ...

    # 구현
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)

    # 메시지 맵 함수를 생성했습니다.
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # private:  (we are all consenting adults here)
    self.m_sConverFlag: "SConvertFlag" = None
    CList <CString, CString&> m_cFileNameList
    # protected:  (we are all consenting adults here)
    def ConvertFile(self, rcFileName) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def GetFileName(self, nFileIndex) -> "CString": ...
    def GetFileCount(self) -> "int": ...
