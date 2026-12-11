# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptManager.cpp` (217 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ControlScriptManager import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Load(self, lpszScriptPath, eLoadFileType) -> "bool":
    if lpszScriptPath == None:
        print("script path is null.")
        return False

    strSearchSpec = lpszScriptPath
    strPath = lpszScriptPath

    strSearchSpec += "/"
    strPath += "/"

    if eLoadFileType == FILE_SCRIPT:
        strPath += m_strScriptFileExt.c_str()

        strSearchSpec += m_strScriptFileExt.c_str()  # example: path + ais = path/ais
        strSearchSpec += "/*."  # example: path + ais + *, = path/ais/*.
        strSearchSpec += m_strScriptFileExt.c_str()  # example: "path" + "ais" + "/*," + "ais" = path/ais/*.ais

    if LoadFile(strPath.c_str(), strSearchSpec.c_str(), None):
        return CheckScript()
    else:
        return False


def Unload(self) -> None:
    pass  # TODO(snake): port the rest of this



def Reload(self) -> "bool":
    return True


def AttachScript(self, pControlState, pFactory, dwScriptNumber) -> "bool":
    pScript = FindScript(dwScriptNumber)
    if not pScript:
        ERR_LOG(LOG_SCRIPT, "Could not find script %u", dwScriptNumber)
        return False

    return pScript.AttachScript(pControlState, pFactory)


def LoadScript(self, lpszScriptPath, lpszScriptFile, lpszSSEPath) -> "bool":
    strFullName = lpszScriptFile
    strFileName = strFullName.substr(0, strFullName.find_last_of("."))
    strExtName = strFullName.substr(strFullName.find_last_of(".")+1, 3)

    #if (strFileName != "999999")
    #	return true;

    #printf("load script: strFullName [%s] strFileName [%s] strExtName [%s]\n", strFullName.c_str(), strFileName.c_str(), strExtName.c_str());

    bResult = False

    if strExtName.compare("sps") == 0 or strExtName.compare("wps") == 0 or strExtName.compare("tqs") == 0 or strExtName.compare("ais") == 0:
        bResult = LoadScriptFile(lpszScriptPath, lpszScriptFile, lpszSSEPath)
    elif strExtName.compare("spe") == 0 or strExtName.compare("wpe") == 0 or strExtName.compare("tqe") == 0 or strExtName.compare("aie") == 0:
        bResult = LoadScriptPackFile(lpszScriptPath, strFileName.c_str())
    elif strExtName.compare("spc") == 0 or strExtName.compare("wpc") == 0 or strExtName.compare("tqc") == 0 or strExtName.compare("aic") == 0:
        bResult = LoadScriptEncryptFile(lpszScriptPath, strFileName.c_str())

    return bResult


def FindScript(self, dwScriptNumber) -> "CControlScript":
    it = m_scriptList.find(dwScriptNumber)
    if it == m_scriptList.end():
        return None

    return it.second



def LoadScriptFile(self, lpszScriptPath, lpszFileName, lpszSSEPath) -> "bool":
    strFullName = lpszScriptPath
    strFullName += "/"
    strFullName += lpszFileName

    strFileName = lpszFileName
    strFileName = strFileName.substr(0, strFileName.find_last_of("."))

    dwScriptNumber = std.stoul(strFileName)

    #printf("LoadScriptFile: dwScriptNumber [%u] strFullName[%s] strFileName[%s]\n", dwScriptNumber, strFullName.c_str(), strFileName.c_str());

    if m_scriptList.find(dwScriptNumber) != m_scriptList.end():
        print("LoadScriptFile: dwScriptNumber [%u] already loaded. Path [%s] \n", dwScriptNumber, lpszScriptPath)
        return False

    pControlScript = CreateControlScript(strFileName.c_str())
    if pControlScript:
        pControlScript.SetSSEPath(lpszSSEPath)

        if pControlScript.Load(strFullName.c_str()):
            m_scriptList.insert(std.make_pair(dwScriptNumber, pControlScript))
            return True

    del pControlScript

    return False


def CheckScript(self) -> "bool":
    for T in :iterator it = m_scriptList.begin(); it != m_scriptList.end(); it += 1:
        pScript = it.second

        if not pScript.CheckIntegrity():
            ERR_LOG(LOG_SCRIPT, "The contents of the script file [%s] is not correct.", pScript.GetFileName())
            return False

    return True


def LoadFile(self, lpszScriptPath, lpszSearchFileName, lpszSSEPath) -> "bool":
    hFind = INVALID_HANDLE_VALUE
    FindFileData: "WIN32_FIND_DATA" = None

    hFind = FindFirstFile(lpszSearchFileName, FindFileData)
    if INVALID_HANDLE_VALUE == hFind:
        print("Can not find the scripts to load. Info[%s]. \n", lpszSearchFileName)
        return False

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if FILE_ATTRIBUTE_DIRECTORY != (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and '.' != FindFileData.cFileName[0]:
            LoadScript(lpszScriptPath, FindFileData.cFileName, lpszSSEPath)
    if not (FindNextFile(hFind, FindFileData) != 0): break  # end of do-while

    FindClose(hFind)

    # scripts in sub folders (e.g. wps/dwc) are loaded with the same file pattern
    strSearchFileName = lpszSearchFileName
    strPattern = strSearchFileName.substr(strSearchFileName.find_last_of("/\\") + 1)
    strFolderSearch = lpszScriptPath
    strFolderSearch += "/*"

    hFind = FindFirstFile(strFolderSearch.c_str(), FindFileData)
    if INVALID_HANDLE_VALUE != hFind:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and '.' != FindFileData.cFileName[0]:
                strSubPath = lpszScriptPath
                strSubPath += "/"
                strSubPath += FindFileData.cFileName

                strSubSearch = strSubPath + "/" + strPattern

                SubFileData: "WIN32_FIND_DATA" = None
                hSubFind = FindFirstFile(strSubSearch.c_str(), SubFileData)
                if INVALID_HANDLE_VALUE != hSubFind:
                    FindClose(hSubFind)
                    LoadFile(strSubPath.c_str(), strSubSearch.c_str(), lpszSSEPath)
        if not (FindNextFile(hFind, FindFileData) != 0): break  # end of do-while

        FindClose(hFind)

    return True
