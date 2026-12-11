# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/Bookmarker.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/Bookmarker.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


import vector  # surely this is on PyPI
using list


class CBookmark:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)
    self.m_Idx: "RwInt32" = None
    self.m_User: "CString" = None
    self.m_Pos: "RwV3d" = None
    self.m_Dir: "RwV3d" = None
    self.m_Right: "RwV3d" = None
    self.m_Up: "RwV3d" = None
    self.m_Date: "CString" = None
    self.m_Memo: "CString" = None
    self.m_Preview: "CString" = None

class CBookmarker:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    tVECTOR_BM = list
    tVECTOR_BM_ITER = list.iterator

    # protected:  (we are all consenting adults here)

    self.m_vecBookmark: "tVECTOR_BM" = None
    self.m_strEndUserName: "CString" = None
    self.m_strWorldProjName: "CString" = None
    self.m_strBookmarkName: "CString" = None
    self.m_strWorldProjNameOnly: "CString" = None

    # protected:  (we are all consenting adults here)

    def LoadAdditionalBookmark(self, _FileName) -> "VOID": ...

    # public:  (we are all consenting adults here)

    def Clear(self) -> "VOID":
        m_vecBookmark.clear()
    def AddMark(self, _Bookmark) -> "VOID": ...
    def RemoveMark(self, _Index) -> "VOID": ...
    def RegenerateIndices(self) -> "VOID": ...
    def Save(self) -> "RwBool": ...
    def GetEndUserName(self) -> "CString":
        return m_strEndUserName
    def GetBM(self, _idx) -> "CBookmark": ...
    def Create(self) -> "VOID": ...

    def GetBmBIter(self) -> "tVECTOR_BM_ITER":
        return m_vecBookmark.begin()
    def GetBmEIter(self) -> "tVECTOR_BM_ITER":
        return m_vecBookmark.end()


#
# if(dOKEY(DIK_NUMPADENTER))
# {
# if(m_pCamera)
# {
# CreateDirectory("./ScreenShot",NULL);
# SYSTEMTIME systemTime;
# GetSystemTime(&systemTime);
#
# RwChar szBuffer[256];
# RwInt32 nYear   = (RwInt32)systemTime.wYear;
# RwInt32 nMonth  = (RwInt32)systemTime.wMonth;
# RwInt32 nDay	= (RwInt32)systemTime.wDay;
# RwInt32 nHour	= (RwInt32)systemTime.wHour;
# RwInt32 nSecond = (RwInt32)systemTime.wSecond;
# RwInt32 nMinute = (RwInt32)systemTime.wMinute;
# RwReal fMilliseconds = (RwReal)systemTime.wMilliseconds/1000.f;
# sprintf_s(szBuffer, 256, "./ScreenShot/%d-%d-%d-%d-%d-%d-%4.2f.bmp", nYear, nMonth, nDay, nHour, nSecond, nMinute, fMilliseconds);
#
# RwCamera *pCamera = m_pCamera->GetCamera();
# if(pCamera && strlen(szBuffer) > 0)
# {
# RwRaster *pRaster = RwCameraGetRaster(pCamera);
#
# API_PL_RasterSaveImage(pRaster, szBuffer);
# }
# }
# }
