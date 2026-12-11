# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/Bookmarker.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/Bookmarker.cpp` (310 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)

from NtlWorldCommon import *  # noqa: F403 (it is fine)

from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)

from NtlSLApi import *  # noqa: F403 (it is fine)

from Bookmarker import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "VOID":
    vecWorldName: "list" = None
    pTable = CWorldTable(API_GetTableContainer().GetWorldTable())

    it = pTable.Begin()
    while it != pTable.End():
        uiIndex = it.first
        pTableData = sWORLD_TBLDAT(it.second)

        itWorldName = std.find(vecWorldName.begin(), vecWorldName.end(), pTableData.szName)
        if itWorldName == vecWorldName.end():
            vecWorldName.push_back(pTableData.szName)
        it += 1

    # end user name; computer name
    Size = 64
    ComputerName = [0,]

    GetComputerName(ComputerName, Size)
    m_strEndUserName = ComputerName

    # world project name only
    m_strWorldProjName = dGET_WORLD_PARAM().WorldProjectFolderName

    NameLength = m_strWorldProjName.GetLength()
    m_strWorldProjName.Delete(NameLength - 1, 1)

    # bookmark file name
    Tmp = "_"
    TmpExt = ".bm"
    m_strBookmarkName = m_strWorldProjName
    m_strBookmarkName.Delete(0, m_strWorldProjNameOnly.ReverseFind('\\') + 1)
    m_strBookmarkName = m_strBookmarkName + Tmp + m_strEndUserName + TmpExt

    # bookmark file name only
    m_strWorldProjNameOnly = m_strWorldProjName
    m_strWorldProjNameOnly.Delete(0, m_strWorldProjNameOnly.ReverseFind('\\') + 1)

    bIsIn = False
    for i in range(0, vecWorldName.size()):
        strSrc = m_strWorldProjNameOnly
        strCmp = vecWorldName.at(i).c_str()

        iLenSrc = strSrc.GetLength()
        iLenCmp = strCmp.GetLength()

        iPos = strSrc.Find(strCmp.GetBuffer())
        while iPos != -1 and iPos <= iLenSrc - iLenCmp:
            if strSrc.Mid(iPos, iLenCmp) == strCmp:
                bIsIn = True
                break
            iPos = strSrc.Find(strCmp.GetBuffer(), iPos)
        if bIsIn:
            m_strWorldProjNameOnly = strCmp
            break

    # load bookmark files
    m_vecBookmark.clear()

    # load files that have same world file name
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    _chdir("tool")
    _chdir("saber")
    _chdir("bookmark")

    FF: "CFileFind" = None
    Ext = "*.bm"

    bWorking = FF.FindFile(Ext.GetBuffer(0))
    while bWorking:
        bWorking = FF.FindNextFile()

        if FF.IsDots() or FF.IsDirectory():
            continue

        TempCompare = FF.GetFileTitle()
        TempCompare.Delete(TempCompare.ReverseFind('_'), TempCompare.GetLength() - TempCompare.ReverseFind('_') + 1)

        if not TempCompare.Compare(m_strWorldProjNameOnly.GetBuffer(0)):
            LoadAdditionalBookmark(FF.GetFileTitle())

    RegenerateIndices()

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def LoadAdditionalBookmark(self, _FileName) -> "VOID":
    strWithExt = ".bm"
    strWithExt = _FileName + strWithExt

    pFile = None
    if fopen_s(pFile, strWithExt.GetBuffer(0), "rb") != 0:
        DBO_TRACE(False, "file open failed. (" << strWithExt.GetBuffer(0) << ")")
        return

    Cnt = 0
    fread(Cnt, len(RwInt32), 1, pFile)

    CurBM: "CBookmark" = None
    StringLength: "RwInt32" = None
    CurString = [0,]

    for i in range(0, Cnt):
        fread(CurBM.m_Pos.x, len(RwReal), 1, pFile)
        fread(CurBM.m_Pos.y, len(RwReal), 1, pFile)
        fread(CurBM.m_Pos.z, len(RwReal), 1, pFile)

        fread(CurBM.m_Dir.x, len(RwReal), 1, pFile)
        fread(CurBM.m_Dir.y, len(RwReal), 1, pFile)
        fread(CurBM.m_Dir.z, len(RwReal), 1, pFile)

        fread(CurBM.m_Right.x, len(RwReal), 1, pFile)
        fread(CurBM.m_Right.y, len(RwReal), 1, pFile)
        fread(CurBM.m_Right.z, len(RwReal), 1, pFile)

        fread(CurBM.m_Up.x, len(RwReal), 1, pFile)
        fread(CurBM.m_Up.y, len(RwReal), 1, pFile)
        fread(CurBM.m_Up.z, len(RwReal), 1, pFile)

        ZeroMemory(CurString, 512)
        fread(StringLength, len(RwInt32), 1, pFile)
        fread(CurString, len(RwChar) * StringLength, 1, pFile)
        CurBM.m_Date = CurString

        ZeroMemory(CurString, 512)
        fread(StringLength, len(RwInt32), 1, pFile)
        fread(CurString, len(RwChar) * StringLength, 1, pFile)
        CurBM.m_Memo = CurString

        ZeroMemory(CurString, 512)
        fread(StringLength, len(RwInt32), 1, pFile)
        fread(CurString, len(RwChar) * StringLength, 1, pFile)
        CurBM.m_User = CurString

        ZeroMemory(CurString, 512)
        fread(StringLength, len(RwInt32), 1, pFile)
        fread(CurString, len(RwChar) * StringLength, 1, pFile)
        CurBM.m_Preview = CurString

        m_vecBookmark.push_back(CurBM)

    fclose(pFile)

def AddMark(self, _Bookmark) -> "VOID":
    m_vecBookmark.push_back(_Bookmark)

def RemoveMark(self, _Index) -> "VOID":
    TmpBm: "CBookmark" = None
    for i in range(0, m_vecBookmark.size()):
        TmpBm = m_vecBookmark[i]
        if TmpBm.m_Idx == _Index:
            m_vecBookmark.erase(m_vecBookmark.begin() + i)
            return

def RegenerateIndices(self) -> "VOID":
    CurBm: "CBookmark" = None
    for i in range(0, m_vecBookmark.size()):
        CurBm = m_vecBookmark[i]
        CurBm.m_Idx = i
        m_vecBookmark[i] = CurBm

def Save(self) -> "RwBool":
    if not m_vecBookmark.size():
        return True

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    _chdir("tool")
    _chdir("saber")
    _chdir("bookmark")

    NtlFileAttrReadOnlyRelease(m_strBookmarkName.GetBuffer(0))

    Tmp = "_"
    TmpExt = ".bm"
    CString SaveFileName(m_strWorldProjNameOnly + Tmp + m_strEndUserName + TmpExt)

    pFile = None
    if fopen_s(pFile, SaveFileName.GetBuffer(0), "wb") != 0:
        DBO_TRACE(False, "file open failed. (" << SaveFileName.GetBuffer(0) << ")")
        return False

    Cnt = m_vecBookmark.size()
    CurBM: "CBookmark" = None
    StringLength: "RwInt32" = None

    fwrite(Cnt, len(RwInt32), 1, pFile)

    for i in range(0, Cnt):
        CurBM = m_vecBookmark[i]
        if CurBM.m_User != m_strEndUserName:
            continue

        fwrite(CurBM.m_Pos.x, len(RwReal), 1, pFile)
        fwrite(CurBM.m_Pos.y, len(RwReal), 1, pFile)
        fwrite(CurBM.m_Pos.z, len(RwReal), 1, pFile)

        fwrite(CurBM.m_Dir.x, len(RwReal), 1, pFile)
        fwrite(CurBM.m_Dir.y, len(RwReal), 1, pFile)
        fwrite(CurBM.m_Dir.z, len(RwReal), 1, pFile)

        fwrite(CurBM.m_Right.x, len(RwReal), 1, pFile)
        fwrite(CurBM.m_Right.y, len(RwReal), 1, pFile)
        fwrite(CurBM.m_Right.z, len(RwReal), 1, pFile)

        fwrite(CurBM.m_Up.x, len(RwReal), 1, pFile)
        fwrite(CurBM.m_Up.y, len(RwReal), 1, pFile)
        fwrite(CurBM.m_Up.z, len(RwReal), 1, pFile)

        StringLength = CurBM.m_Date.GetLength()
        fwrite(StringLength, len(RwInt32), 1, pFile)
        fwrite(CurBM.m_Date.GetBuffer(0), len(RwChar) * StringLength, 1, pFile)

        StringLength = CurBM.m_Memo.GetLength()
        fwrite(StringLength, len(RwInt32), 1, pFile)
        fwrite(CurBM.m_Memo.GetBuffer(0), len(RwChar) * StringLength, 1, pFile)

        StringLength = CurBM.m_User.GetLength()
        fwrite(StringLength, len(RwInt32), 1, pFile)
        fwrite(CurBM.m_User.GetBuffer(0), len(RwChar) * StringLength, 1, pFile)

        StringLength = CurBM.m_Preview.GetLength()
        fwrite(StringLength, len(RwInt32), 1, pFile)
        fwrite(CurBM.m_Preview.GetBuffer(0), len(RwChar) * StringLength, 1, pFile)

    fclose(pFile)

    dwAttrs = .GetFileAttributes(m_strBookmarkName.GetBuffer(0))
    if not (dwAttrs & FILE_ATTRIBUTE_READONLY):
        dwAttrs |= FILE_ATTRIBUTE_READONLY
        .SetFileAttributes(m_strBookmarkName.GetBuffer(0), dwAttrs)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def GetBM(self, _idx) -> "CBookmark":
    TmpBm: "CBookmark" = None
    for i in range(0, m_vecBookmark.size()):
        TmpBm = m_vecBookmark[i]
        if TmpBm.m_Idx == _idx:
            return &m_vecBookmark[i]

    return None
