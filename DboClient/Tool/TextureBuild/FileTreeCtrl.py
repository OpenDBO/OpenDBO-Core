# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBuild/FileTreeCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/TextureBuild/FileTreeCtrl.cpp` (173 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Resource import *  # noqa: F403 (it is fine)
from FileTreeCtrl import *  # noqa: F403 (it is fine)

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    m_imgIcon.DeleteImageList()


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():

        def Init(self) -> None:
            m_imgIcon.Create(IDB_ICON, 10, 1, RGB(255,255,255))
            SetImageList(m_imgIcon, TVSIL_NORMAL)

def InsertDirectory(self, pcPath, hParent) -> "HTREEITEM":
    acTempPath = [None] * MAX_PATH  # was char[MAX_PATH]

    GetCurrentDirectory(MAX_PATH, acTempPath)
    if not SetCurrentDirectory(pcPath):
        return None

    findData: "WIN32_FIND_DATA" = None
    hfindFile: "HANDLE" = None

    acPattern = [None] * MAX_PATH  # was char[MAX_PATH]
    sprintf_s(acPattern, MAX_PATH, "*.*", pcPath)

    hDirectory = InsertItem(pcPath, 0, 0, hParent, TVI_FIRST)
    SetItemData(hDirectory, FTD_FLAG_DIRECTROY)
    #SetItemImage(hCurrent, 2, 2);

    hfindFile = .FindFirstFile(acPattern, findData)
    if hfindFile != INVALID_HANDLE_VALUE:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if findData.cFileName[0] != '.':
                if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                    InsertDirectory(findData.cFileName, hDirectory)
                else:
                    hFile = InsertItem(findData.cFileName, hDirectory)
        if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

        .FindClose(hfindFile)

    SetCurrentDirectory(acTempPath)
    return hDirectory

def GetPathByItem(self, hItem) -> "CString":
    strTemp: "CString" = None
    strPath: "CString" = None

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        strTemp = GetItemText(hItem)
        strPath = strTemp + strPath

        hItem = GetParentItem(hItem)
        if hItem:
            strPath = "\\" + strPath
    if not (hItem): break  # end of do-while

    return strPath

def GetItemByPath(self, strPath) -> "HTREEITEM":
    iStart = 0
    iEnd = 0
    hItem = 0
    hTemp = 0


    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        iEnd = strPath.Find('\\', iStart)

        strTokken: "CString" = None
        if iEnd > 0:
            strTokken = strPath.Mid(iStart, iEnd - iStart)
            iStart = iEnd + 1
        else:
            strTokken = strPath.Mid(iStart)

        if strTokken.GetLength():
            hTemp = GetChildItem(hItem)
            while hTemp != None:
                if GetItemText(hTemp).MakeUpper() == strTokken.MakeUpper():
                    hItem = hTemp
                    break
                hTemp = GetNextSiblingItem(hTemp)
            if hItem != hTemp or (not hItem and not hTemp):
                return None

    if not (iEnd > 0): break  # end of do-while

    return hItem

def AllItems(self, hItem, void, pUserData) -> None:
    _CALLBACK(hItem, self, pUserData)
    hItem = GetChildItem(hItem)
    while hItem != None:
        _CALLBACK(hItem, self, pUserData)

        if ItemHasChildren(hItem):
            AllItems(hItem, _CALLBACK, pUserData)

        hItem = GetNextSiblingItem(hItem)

def GetItemLevel(self, hItem) -> "int":
    return (GetItemData(hItem))

def SetItemLevel(self, hItem, uiLevel) -> None:
    if GetChildItem(hItem):
        hItem = GetChildItem(hItem)
        while hItem != None:
            SetItemLevel(hItem, uiLevel)
            hItem = GetNextSiblingItem(hItem)
    elif GetItemData(hItem) != FTD_FLAG_DIRECTROY:
        SetItemData(hItem, uiLevel)
        SetItemImage(hItem, uiLevel, uiLevel)
