# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlNaviDataMng.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/NtlNaviDataMng.cpp` (370 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlNaviDataMng import *  # noqa: F403 (it is fine)
from UserDefinedAssert import *  # noqa: F403 (it is fine)


def __init__(self):
    InitializeCriticalSection( m_cs )

    m_pCreatedWorldInfo = None
    m_pLoadedWorldInfo = None

def __del__(self):
    Delete()

    DeleteCriticalSection( m_cs )

def Create(self, pPathName) -> "bool":
    Delete()

    CreateDirectory( pPathName, None )

    m_strPathName = pPathName

    return True

def Delete(self) -> None:
    Delete_AllNaviInfo()
    Unload_AllNaviInfo()

def Create_WorldOutDoor(self) -> "CNtlNaviWorldOutDoorInfo":
    CAutoCS clCS( m_cs )

    Assert( None == m_pCreatedWorldInfo )
    m_pCreatedWorldInfo = CNtlNaviWorldOutDoorInfo
    return m_pCreatedWorldInfo

def Create_WorldInDoor(self) -> "CNtlNaviWorldInDoorInfo":
    CAutoCS clCS( m_cs )

    Assert( None == m_pCreatedWorldInfo )
    m_pCreatedWorldInfo = CNtlNaviWorldInDoorInfo
    return m_pCreatedWorldInfo

def Create_GroupOutDoor(self) -> "CNtlNaviGroupOutDoorInfo":
    CAutoCS clCS( m_cs )

    pInfoObj = CNtlNaviGroupOutDoorInfo
    m_defCreatedObjList.push_back( pInfoObj )
    return pInfoObj

def Create_GroupInDoor(self) -> "CNtlNaviGroupInDoorInfo":
    CAutoCS clCS( m_cs )

    pInfoObj = CNtlNaviGroupInDoorInfo
    m_defCreatedObjList.push_back( pInfoObj )
    return pInfoObj

def Create_PropOutDoor(self) -> "CNtlNaviPropOutDoorInfo":
    CAutoCS clCS( m_cs )

    pInfoObj = CNtlNaviPropOutDoorInfo
    m_defCreatedObjList.push_back( pInfoObj )
    return pInfoObj

def Create_PropInDoor(self) -> "CNtlNaviPropInDoorInfo":
    CAutoCS clCS( m_cs )

    pInfoObj = CNtlNaviPropInDoorInfo
    m_defCreatedObjList.push_back( pInfoObj )
    return pInfoObj

def Delete_NaviInfo(self, pNaviInfo) -> None:
    CAutoCS clCS( m_cs )

    it = m_defCreatedObjList.begin()
    while True:  # was: for(; it != m_defCreatedObjList.end();)  TODO(snake): figure out what this loop does
        if *it == pNaviInfo:
            del *it
            it = m_defCreatedObjList.erase( it )
            pNaviInfo = None
        else:
            it += 1

def Delete_AllNaviInfoExceptWorldInfo(self) -> None:
    CAutoCS clCS( m_cs )

    it = m_defCreatedObjList.begin()
    while True:  # was: for(; it != m_defCreatedObjList.end(); ++it)  TODO(snake): figure out what this loop does
        del *it
    m_defCreatedObjList.clear()

def Delete_AllNaviInfo(self) -> None:
    Delete_AllNaviInfoExceptWorldInfo()

    EnterCriticalSection( m_cs )

    if m_pCreatedWorldInfo:
        del m_pCreatedWorldInfo
        m_pCreatedWorldInfo = None

    LeaveCriticalSection( m_cs )

def Flush(self) -> "bool":
    EnterCriticalSection( m_cs )

    if m_pCreatedWorldInfo and not m_pCreatedWorldInfo.Export( m_strPathName.c_str() ):
        return False

    it = m_defCreatedObjList.begin()
    while True:  # was: for(; it != m_defCreatedObjList.end(); ++it)  TODO(snake): figure out what this loop does
        pNaviInfo = *it

        if pNaviInfo and not pNaviInfo.Export( m_strPathName.c_str() ):
            return False

    LeaveCriticalSection( m_cs )

    Delete_AllNaviInfoExceptWorldInfo()

    return True

def Load_World(self) -> "CNtlNaviWorldInfo":
    CAutoCS clCS( m_cs )

    m_pLoadedWorldInfo = CNtlNaviWorldOutDoorInfo

    if m_pLoadedWorldInfo.Import( m_strPathName.c_str() ):
        return m_pLoadedWorldInfo

    del m_pLoadedWorldInfo

    m_pLoadedWorldInfo = CNtlNaviWorldInDoorInfo

    if m_pLoadedWorldInfo.Import( m_strPathName.c_str() ):
        return m_pLoadedWorldInfo

    del m_pLoadedWorldInfo

    m_pLoadedWorldInfo = None

    return m_pLoadedWorldInfo

def Load_WorldOutDoor(self) -> "CNtlNaviWorldOutDoorInfo":
    CAutoCS clCS( m_cs )

    m_pLoadedWorldInfo = CNtlNaviWorldOutDoorInfo

    if not m_pLoadedWorldInfo.Import( m_strPathName.c_str() ):
        del m_pLoadedWorldInfo
        m_pLoadedWorldInfo = None

    return m_pLoadedWorldInfo

def Load_WorldInDoor(self) -> "CNtlNaviWorldInDoorInfo":
    CAutoCS clCS( m_cs )

    m_pLoadedWorldInfo = CNtlNaviWorldInDoorInfo

    if not m_pLoadedWorldInfo.Import( m_strPathName.c_str() ):
        del m_pLoadedWorldInfo
        m_pLoadedWorldInfo = None

    return m_pLoadedWorldInfo

def Load_GroupOutDoor(self, uiGroupID) -> "CNtlNaviGroupOutDoorInfo":
    CAutoCS clCS( m_cs )

    pNaviObj = CNtlNaviGroupOutDoorInfo

    pNaviObj.SetGroupID( uiGroupID )

    if not pNaviObj.Import( m_strPathName.c_str() ):
        del pNaviObj
        return None

    m_defLoadedObjList.push_back( pNaviObj )

    return pNaviObj

def Load_GroupInDoor(self) -> "CNtlNaviGroupInDoorInfo":
    CAutoCS clCS( m_cs )

    pNaviObj = CNtlNaviGroupInDoorInfo

    if not pNaviObj.Import( m_strPathName.c_str() ):
        del pNaviObj
        return None

    m_defLoadedObjList.push_back( pNaviObj )

    return pNaviObj

def Load_PropOutDoor(self, uiFieldID, pPath=None*/) -> "CNtlNaviPropOutDoorInfo":
    CAutoCS clCS( m_cs )

    strPath: "str" = None

    if pPath:
        strPath = pPath
    else:
        strPath = m_strPathName

    pNaviObj = CNtlNaviPropOutDoorInfo

    pNaviObj.SetFieldID( uiFieldID )

    if not pNaviObj.Import( strPath.c_str() ):
        del pNaviObj
        return None

    m_defLoadedObjList.push_back( pNaviObj )

    return pNaviObj

def Load_PropInDoor(self, uiBlockID, pPath=None*/) -> "CNtlNaviPropInDoorInfo":
    CAutoCS clCS( m_cs )

    strPath: "str" = None

    if pPath:
        strPath = pPath
    else:
        strPath = m_strPathName

    pNaviObj = CNtlNaviPropInDoorInfo

    pNaviObj.SetBlockID( uiBlockID )

    if not pNaviObj.Import( strPath.c_str() ):
        del pNaviObj
        return None

    m_defLoadedObjList.push_back( pNaviObj )

    return pNaviObj

def Unload_NaviInfo(self, pNaviInfo) -> None:
    CAutoCS clCS( m_cs )

    if m_pLoadedWorldInfo == pNaviInfo:
        del m_pLoadedWorldInfo

        m_pLoadedWorldInfo = None

        pNaviInfo = None

        return

    it = m_defLoadedObjList.begin()
    while True:  # was: for(; it != m_defLoadedObjList.end();)  TODO(snake): figure out what this loop does
        if *it == pNaviInfo:
            del pNaviInfo

            it = m_defLoadedObjList.erase( it )

            pNaviInfo = None
        else:
            it += 1

def Unload_AllNaviInfo(self) -> None:
    CAutoCS clCS( m_cs )

    if m_pLoadedWorldInfo:
        del m_pLoadedWorldInfo
        m_pLoadedWorldInfo = None

    it = m_defLoadedObjList.begin()
    while True:  # was: for(; it != m_defLoadedObjList.end(); ++it)  TODO(snake): figure out what this loop does
        del *it
    m_defLoadedObjList.clear()
