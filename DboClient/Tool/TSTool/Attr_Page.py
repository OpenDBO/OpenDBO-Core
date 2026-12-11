# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_Page.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_Page.cpp` (188 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_Page.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_Page import *  # noqa: F403 (it is fine)


# CAttr_Page 대화 상자입니다.


def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, uiIDD):
        super().__init__()  # was a C++ initializer list: COptionPage(uiIDD)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetAttr(self, strName) -> "CString":
    strRet: "CString" = None

    nStart = m_strData.Find( strName )
    if nStart < 0 or nStart >= m_strData.GetLength():
        return CString()

    nStart = m_strData.Find( '#', nStart )
    if nStart < 0 or nStart >= m_strData.GetLength():
        return CString()

    strRet = m_strData.Tokenize( "#", nStart )
    strRet.Trim()

    return strRet

def AddAttr(self, strData) -> None:
    m_strData += strData

def AddAttr(self, strKey, strValue) -> None:
    m_strData += PakingPageData( strKey, strValue )

def AddAttr(self, strKey, nValue) -> None:
    m_strData += PakingPageData( strKey, nValue )

def ClearAttr(self) -> None:
    m_strData.Empty()

def PakingPageData(self, strResult, strKey, strValue) -> None:
    strData: "CString" = None
    strData.Format( _T("%s # %s # "), strKey, strValue )

    strResult += strData

def GetPageData(self) -> "CString":
    return CString()

def SetPageData(self, strData) -> None:
    class AnonymousEnum2721(IntEnum):
        eTOKEN_TYPE_KEY = auto()
        eTOKEN_TYPE_VALUE = auto()

    CString strKey, strValue

    strToken: "CString" = None
    nStart = 0
    bLoop = True

    nTokType = eTOKEN_TYPE_KEY

    while bLoop:
        strToken = strData.Tokenize( _T("#"), nStart )
        if nStart >= strData.GetLength():
            bLoop = False

        match nTokType:
            case eTOKEN_TYPE_KEY:
                strKey = strToken.Trim()
                strValue.Empty()

                nTokType = eTOKEN_TYPE_VALUE
            break

            case eTOKEN_TYPE_VALUE:
                strValue = strToken.Trim()

                UnPakingPageData( strKey, strValue )

                strKey.Empty()
                strValue.Empty()

                nTokType = eTOKEN_TYPE_KEY
            break

    UpdateData( False )

def PakingPageData(self, strKey, strValue) -> "CString":
    strData: "CString" = None
    strData.Format( _T("%s # %s # "), strKey, strValue )
    return strData

def PakingPageData(self, strKey, dwValue) -> "CString":
    strData: "CString" = None
    strData.Format( _T("%s # %d # "), strKey, dwValue )
    return strData

def PakingPageData(self, strKey, nValue) -> "CString":
    strData: "CString" = None
    strData.Format( _T("%s # %d # "), strKey, nValue )
    return strData

def PakingPageData(self, strKey, uiValue) -> "CString":
    strData: "CString" = None
    strData.Format( _T("%s # %d # "), strKey, uiValue )
    return strData

def PakingPageData(self, strKey, fValue) -> "CString":
    strData: "CString" = None
    strData.Format( _T("%s # %f # "), strKey, fValue )
    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    COptionPage.DoDataExchange(pDX)

def OnInitDialog(self) -> "BOOL":
    COptionPage.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CAttr_Page 메시지 처리기입니다.

        def OnOK(self) -> None:
            # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
            m_strData = GetPageData()

            COptionPage.OnOK()
