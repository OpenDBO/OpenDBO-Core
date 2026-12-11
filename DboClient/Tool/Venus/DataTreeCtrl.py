# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/DataTreeCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/DataTreeCtrl.cpp` (198 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DataTreeCtrl.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from DataTreeCtrl import *  # noqa: F403 (it is fine)
from ..datatreectrl import *  # noqa: F403 (it is fine)

import map  # surely this is on PyPI

# CDataTreeCtrl

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    m_ImageList.Detach()


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():



        # CDataTreeCtrl 메시지 처리기입니다.

        def InitTreeCtrl(self) -> "BOOL":
            shFinfo: "SHFILEINFO" = None
            hImgList = None
            hImgList = SHGetFileInfo( "C:\\", 0, shFinfo, len( shFinfo ), SHGFI_SYSICONINDEX | SHGFI_SMALLICON )

            m_ImageList.m_hImageList = hImgList
            SetImageList( m_ImageList, TVSIL_NORMAL )

            return True

def AddExt(self, strExt) -> None:
    m_svExt.push_back(strExt)

#------------------------------------------------------------------
#	FuncName	: SerializeList
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SerializeList(self, strPath) -> None:
    DeleteAllItems()

    strCurrentDir = [None] * MAX_PATH  # was char[MAX_PATH]
    GetCurrentDirectory(MAX_PATH, strCurrentDir)

    if not SetCurrentDirectory(strPath):
        return

    SerializeList(None)

    SetCurrentDirectory(strCurrentDir)

def SerializeList(self, hParentItem) -> None:
    hItem: "HTREEITEM" = None
    int iIcon, iIconSel
    strCurPath = [None] * MAX_PATH  # was char[MAX_PATH]
    GetCurrentDirectory(MAX_PATH, strCurPath)

    strFullFileName: "str" = None

    FindFileData: "WIN32_FIND_DATA" = None
    hFile = FindFirstFile("*.*", FindFileData)
    if hFile == INVALID_HANDLE_VALUE:
        return

    smdef_File = dict
    smList: "smdef_File" = None

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        strFullFileName = strCurPath
        strFullFileName += "\\"
        strFullFileName += FindFileData.cFileName

        if FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
            #  디렉토리이면
            if FindFileData.cFileName[0] == '.':
                pass  # TODO(snake): port the rest of this
                #  Dot 디렉토리는 스킵한다.
            else:
                ret = SetCurrentDirectory(strFullFileName.c_str())
                hItem = InsertItem(FindFileData.cFileName, hParentItem)

                GetIconIndex(iIcon, iIconSel, strFullFileName.c_str())

                SetItemImage(hItem, iIcon, iIconSel)
                SerializeList(hItem)
        else:
            if IsExt(FindFileData.cFileName):
                smList.insert(smdef_File.value_type(FindFileData.cFileName, strFullFileName.c_str()))
    if not (FindNextFile(hFile, FindFileData)): break  # end of do-while

    # 리스트에 담아 놓은 파일 리스트를 순서대로 출력한다.
    it: "smdef_File.iterator" = None
    for it in range(smList.begin(), smList.end()):
        strFile = (*it).first.c_str()
        hItem = InsertItem(strFile.c_str(), hParentItem)

        GetIconIndex(iIcon, iIconSel, (*it).second.c_str())
        SetItemImage(hItem, iIcon, iIconSel)

    FindClose(hFile)

def GetIconIndex(self, iIcon, iIconSel, strPath) -> "BOOL":
    # Adding the Item to the TreeCtrl with the current Icons
    shFinfo: "SHFILEINFO" = None
    strTemp = strPath

    if strTemp.Right(1) != '\\':
        strTemp += "\\"
    if not SHGetFileInfo( strTemp, 0, shFinfo, len( shFinfo ), SHGFI_ICON | SHGFI_SMALLICON ):
        return False

    iIcon = shFinfo.iIcon
    DestroyIcon( shFinfo.hIcon )


    if not SHGetFileInfo( strTemp, 0, shFinfo, len( shFinfo ), SHGFI_ICON | SHGFI_OPENICON | SHGFI_SMALLICON ):
        return False

    iIconSel = shFinfo.iIcon
    DestroyIcon( shFinfo.hIcon )
    return True

def IsExt(self, strFileName) -> "BOOL":
    if m_svExt.empty():
        return True

    char strExt[MAX_PATH], strName[MAX_PATH]

    strcpy(strName, strFileName)
    strlwr(strName)

    it: "svdef_String.iterator" = None
    for it in range(m_svExt.begin(), m_svExt.end()):
        strcpy(strExt, (*it).c_str())
        strlwr(strExt)

        if strstr(strName, strExt) != None:
            return True
    return False
