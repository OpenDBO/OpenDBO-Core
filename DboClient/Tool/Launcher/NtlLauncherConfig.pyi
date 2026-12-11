# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlLauncherConfig.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/NtlLauncherConfig.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

LAUNCHER_NAME_XML_NODE = "Config/LauncherName"
LAUNCHER_CAPTION_NAME_ATTRIBUTE = "CaptionName"

LAUNCHER_PATCH_SERVER_XML_NODE = "Config/PatchServer"
LAUNCHER_SERVER_NAME_ATTRIBUTE = "ServerName"
LAUNCHER_SERVER_FILE_PATH_ATTRIBUTE = "FilePath"
LAUNCHER_HTML_INFO_XML_NODE = "Config/HtmlInfo"
LAUNCHER_HTML_FULLPATH_FILE_NAME_ATTRIBUTE = "FullPathFileName"

class CNtlLauncherConfig:
    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __init__(self, rhs):
        pass

    # public:  (we are all consenting adults here)
    def __del__(self): ...

    self.s_pInstance: "CNtlLauncherConfig" = None

    self.m_strCaptionName: "CString" = None  #Launcher Name
    self.m_strPatchServerName: "CString" = None  #Server 주소
    self.m_strPatchServerFilePath: "CString" = None  #Server Directory
    self.m_strHtmlInfoFullPathFileName: "CString" = None  #Html 정보 받을 주소



    # public:  (we are all consenting adults here)
    def GetCaptionName(self) -> "char": ...
    def GetPatchServerName(self) -> "char": ...
    def GetPatchServerFilePath(self) -> "char": ...
    def GetHtmlInfoFullPathFileName(self) -> "char": ...

    def DestroyInstance(self) -> None:  #Instance의 삭제
        if s_pInstance != None:
            del s_pInstance
            s_pInstance = None

    def GetInstance(self) -> "CNtlLauncherConfig":
        if s_pInstance == None:
            s_pInstance = CNtlLauncherConfig

        ASSERT(s_pInstance != None)
        return s_pInstance

    def Create(self, pszFileName) -> "BOOL": ...
