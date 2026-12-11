# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPEDataImportMng.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPEDataImportMng.cpp` (280 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviPEDataImportMng import *  # noqa: F403 (it is fine)
from NtlNaviLog import *  # noqa: F403 (it is fine)
from NtlNaviUtility import *  # noqa: F403 (it is fine)
from NtlNaviPEWorld import *  # noqa: F403 (it is fine)
from NtlNaviLoadingQueue import *  # noqa: F403 (it is fine)


def __init__(self):
    m_bLoadingFailed = False

    m_uiLoadBeginTime = 0
    m_uiLoadEndTime = 0

def __del__(self):
    Delete()

def Create(self) -> "bool":
    return CNtlNaviLoadFinishCheckThread.Create()

def Delete(self) -> None:
    ClearWorld()

    CNtlNaviLoadFinishCheckThread.Delete()

def WaitUntilLoadingFinish(self, uiWaitTime, uiResult) -> "bool":
    hEvent = GetLoadingFinishEvent()

    if hEvent:
        uiResult = WaitForSingleObjectEx( hEvent, uiWaitTime, False )
    else:
        uiResult = 0xffffffff

    return not IsLoadingFailed()

def GetLoadingTime(self) -> "int":
    return m_uiLoadEndTime - m_uiLoadBeginTime

def CreateInstanceHandler(self, uiWorldID) -> "NAVI_INST_HANDLE":
    pPEWorld = FindNaviWorld( uiWorldID )

    if None == pPEWorld:
        return None

    return pPEWorld.CreateInstanceHandler( uiWorldID )

def DeleteInstanceHandler(self, hHandle) -> None:
    if None == hHandle:
        return

    pHandler = hHandle

    pPEWorld = FindNaviWorld( pHandler.uiWorldID )

    if None == pPEWorld:
        return

    return pPEWorld.DeleteInstanceHandler( hHandle )

def FindNaviWorld(self, hHandle) -> "CNtlNaviPEWorld":
    pHandler = hHandle

    if None == pHandler:
        return None

    return FindNaviWorld( pHandler.uiWorldID )

def FindNaviWorld(self, uiWorldID) -> "CNtlNaviPEWorld":
    it = m_defPEWorldList.find( uiWorldID )
    if it == m_defPEWorldList.end():
        return None
    return it.second

def ImportWorlds(self, pRootPath, defWorldIDList, byLoadFlags) -> "bool":
    m_uiLoadBeginTime = GetTickCount()

    strRootPath = pRootPath
    AttachBackSlash( strRootPath )

    FindFileData: "WIN32_FIND_DATA" = None
    hFind = INVALID_HANDLE_VALUE

    # 파일을 찾지 못했을 때,
    hFind = FindFirstFile( (strRootPath + "*.*").c_str(), FindFileData )
    if hFind == INVALID_HANDLE_VALUE:
        CNtlNaviLog.GetInstance().Log( "[IMPORT] Can not import world all. [%s]", pRootPath )

        return False

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and (FindFileData.cFileName[0] != '.'):
            strWorldPath = strRootPath
            strWorldPath += FindFileData.cFileName

            uiWorldID = atoi( FindFileData.cFileName )

            if defWorldIDList.end() != std.find( defWorldIDList.begin(), defWorldIDList.end(), uiWorldID ):
                continue

            if not ImportWorld( pRootPath, uiWorldID, byLoadFlags ):
                FindClose( hFind )

                return False
    while FindNextFile( hFind, FindFileData ) != 0:

        FindClose( hFind )

    m_uiLoadEndTime = GetTickCount()

    if CNtlLoadingQueue.GetInstance():
        if not Begin():
            CNtlNaviLog.GetInstance().Log( "[IMPORT] Can not import the worlds. Begin(). [%s, %d, %d]", pRootPath, defWorldIDList.size(), byLoadFlags )

            return False

    return True

def IsLoadingFailed(self) -> "bool":
    m_csLoadingFailed.Lock()
    bLoadingFailed = m_bLoadingFailed
    m_csLoadingFailed.Unlock()

    return bLoadingFailed

def SetLoadingFailed(self, bLoadingFailed) -> None:
    m_csLoadingFailed.Lock()
    m_bLoadingFailed = bLoadingFailed
    m_csLoadingFailed.Unlock()

def ImportWorld(self, pRootPath, uiWorldID, byLoadFlags) -> "bool":
    strRootPath = pRootPath
    AttachBackSlash( strRootPath )

    szWorldID = [None] * 128  # was char[128]
    sprintf_s( szWorldID, 128, "%d", uiWorldID )

    strWorldPath = strRootPath + szWorldID

    pPEWorld = CNtlNaviPEWorld

    if not pPEWorld.ImportPathData( strWorldPath.c_str(), byLoadFlags ):
        CNtlNaviLog.GetInstance().Log( "[IMPORT] Can not import the world. [%s, %s, %d]", pRootPath, strWorldPath.c_str(), byLoadFlags )

        del pPEWorld
        return False

    AttachWorld( uiWorldID, pPEWorld )

    return True

def AttachWorld(self, uiWorldID, pPEWorld) -> None:
    m_csPEWorldList.Lock()

    m_defPEWorldList[uiWorldID] = pPEWorld

    m_csPEWorldList.Unlock()

def ClearWorld(self) -> None:
    m_csPEWorldList.Lock()

    it = m_defPEWorldList.begin()
    while True:  # was: for(; it != m_defPEWorldList.end(); ++it)  TODO(snake): figure out what this loop does
        del it.second
    m_defPEWorldList.clear()

    m_csPEWorldList.Unlock()

def GetAttachedWorldCnt(self) -> "int":
    CNtlNaviAutoCS clAuto( m_csPEWorldList )

    return m_defPEWorldList.size()

def GetAttachedWorld(self, nIndex) -> "CNtlNaviPEWorld":
    CNtlNaviAutoCS clAuto( m_csPEWorldList )

    return m_defPEWorldList[nIndex]

def ThreadCallBackFunc(self) -> "int":
    uiCompleteCnt = 0

    uiWorldCnt = GetAttachedWorldCnt()

    while True:  # was: for(unsigned int i = 0; i < uiWorldCnt; ++i)  TODO(snake): figure out what this loop does
        pPEWorld = GetAttachedWorld( i )

        if not pPEWorld.CheckLoadComplete():
            SetLoadingFailed( True )

            End()

            CNtlNaviLog.GetInstance().Log( "[IMPORT] Can not import the world. [%s, %d]", pPEWorld.GetImportPath(), pPEWorld.GetLoadedFlags() )

            return 0

        if pPEWorld.GetCurState() == CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
            uiCompleteCnt += 1

    if uiCompleteCnt == uiWorldCnt:
        m_uiLoadEndTime = GetTickCount()

        End()

    return 0
