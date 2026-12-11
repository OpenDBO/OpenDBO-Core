# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLPatchServerConfig.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLPatchServerConfig.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLPatchServerConfig.h
* Author : agebreak
* Copyright : (주)NTL
* Date : 2007. 10. 4.
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc : Patch Server에 존재하는 PatchServerConfig.XML 파일의 내용을
* 읽어서 분석하는 클래스
*
*****************************************************************************/


# pragma once: Python only imports a module once, so this is now a feature


#////////////////////////////////////////////////////////////////////////
#
# CDLPatchServerConfig
#
#////////////////////////////////////////////////////////////////////////


class CDLPatchServerConfig:
    # protected:  (we are all consenting adults here)
    # Caption name
    self.m_strCaptionName: "CString" = None

    # 런처에서 웹페이지에 패치 정보를 출력하기 위해 사용되는 정보
    self.m_strWebPatchHistoryPath: "CString" = None

    # 런처에서 출력되는 문자열을 관리하기 위한 정보
    self.m_strLanguageSvrIP: "CString" = None
    self.m_strLanguageSvrPath: "CString" = None
    self.m_strLanguageSvrFileName: "CString" = None

    # 패치 관련 정보
    self.m_bPatchMasterMode: "bool" = None
    self.m_bPatchSvrEnable: "bool" = None
    self.m_strPatchSvrIP: "CString" = None
    self.m_strPatchSvrPath: "CString" = None
    self.m_strPatchSvrFileName: "CString" = None

    # 무결성 관련 정보
    self.m_bIntegritySvrEnable: "bool" = None
    self.m_strIntegritySvrIP: "CString" = None
    self.m_strIntegritySvrPath: "CString" = None
    self.m_strIntegritySvrFileName: "CString" = None

    # Patch server sorting ("1;2;3")
    list m_vecServerSorting

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def LoadServerConfigFile(self, strPath) -> "bool": ...  # XML 파일을 로딩한다.

    def GetCaptionName(self) -> "CString":
        return m_strCaptionName

    def GetWebPatchHistoryPath(self) -> "CString":  # Web Patch History 파일이 존재하는 패스 반환한다.
        return m_strWebPatchHistoryPath

    def GetLanguageSvrIP(self) -> "CString":
        return m_strLanguageSvrIP
    def GetLanguageSvrPath(self) -> "CString":
        return m_strLanguageSvrPath
    def GetLanguageSvrFileName(self) -> "CString":
        return m_strLanguageSvrFileName

    def GetPatchSvrMasterMode(self) -> "bool":
        return m_bPatchMasterMode
    def GetPatchSvrEnable(self) -> "bool":
        return m_bPatchSvrEnable
    def GetPatchSvrIP(self) -> "CString":
        return m_strPatchSvrIP
    def GetPatchSvrPath(self) -> "CString":
        return m_strPatchSvrPath
    def GetPatchSvrFileName(self) -> "CString":
        return m_strPatchSvrFileName

    def GetIntegritySvrEnable(self) -> "bool":
        return m_bIntegritySvrEnable
    def GetIntegritySvrIP(self) -> "CString":
        return m_strIntegritySvrIP
    def GetIntegritySvrPath(self) -> "CString":
        return m_strIntegritySvrPath
    def GetIntegritySvrFileName(self) -> "CString":
        return m_strIntegritySvrFileName

    def GetServerSorting(self) -> "list":
        return m_vecServerSorting

    # protected:  (we are all consenting adults here)
    def ParseServerSorting(self, strSorting) -> "bool": ...


g_clDLPatchServerConfig: "CDLPatchServerConfig" = None
