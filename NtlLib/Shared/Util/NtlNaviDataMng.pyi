# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlNaviDataMng.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/NtlNaviDataMng.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_NAVI_DATA_MNG_H__  (preprocessor? i barely know her)
__NTL_NAVI_DATA_MNG_H__ = True


from NtlNaviData import *  # noqa: F403 (it is fine)


class CNtlNaviDataMng:
    # public:  (we are all consenting adults here)
    class CAutoCS:
        # protected:  (we are all consenting adults here)
        self.m_pCS: "CRITICAL_SECTION" = None

        # public:  (we are all consenting adults here)
        def __init__(self, pCS):
            m_pCS = pCS
            EnterCriticalSection( m_pCS )
        def __del__(self):
            LeaveCriticalSection( m_pCS )

    # public:  (we are all consenting adults here)
    listdef_NAVI_INFO_LIST = list

    # protected:  (we are all consenting adults here)
    self.m_cs: "CRITICAL_SECTION" = None

    self.m_strPathName: "str" = None

    # Export 용 변수
    self.m_pCreatedWorldInfo: "CNtlNaviInfo" = None
    self.m_defCreatedObjList: "listdef_NAVI_INFO_LIST" = None

    # Import 용 변수
    self.m_pLoadedWorldInfo: "CNtlNaviWorldInfo" = None
    self.m_defLoadedObjList: "listdef_NAVI_INFO_LIST" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self, pPathName) -> "bool": ...
    def Delete(self) -> None: ...

    #////////////////////////////////////////////////////////////////////////
    #
    #	Export
    #
    #////////////////////////////////////////////////////////////////////////

    # Info entity 생성
    def Create_WorldOutDoor(self) -> "CNtlNaviWorldOutDoorInfo": ...
    def Create_WorldInDoor(self) -> "CNtlNaviWorldInDoorInfo": ...
    def Create_GroupOutDoor(self) -> "CNtlNaviGroupOutDoorInfo": ...
    def Create_GroupInDoor(self) -> "CNtlNaviGroupInDoorInfo": ...
    def Create_PropOutDoor(self) -> "CNtlNaviPropOutDoorInfo": ...
    def Create_PropInDoor(self) -> "CNtlNaviPropInDoorInfo": ...

    # Info entity 제거
    def Delete_NaviInfo(self, pNaviInfo) -> None: ...
    def Delete_AllNaviInfoExceptWorldInfo(self) -> None: ...
    def Delete_AllNaviInfo(self) -> None: ...

    # 현재 생성된 모든 데이터를 파일에 저장한다
    def Flush(self) -> "bool": ...

    #////////////////////////////////////////////////////////////////////////
    #
    #	Import
    #
    #////////////////////////////////////////////////////////////////////////

    def GetLoadedWorld(self) -> "CNtlNaviWorldInfo": ...

    def Load_World(self) -> "CNtlNaviWorldInfo": ...
    def Load_WorldOutDoor(self) -> "CNtlNaviWorldOutDoorInfo": ...
    def Load_WorldInDoor(self) -> "CNtlNaviWorldInDoorInfo": ...
    def Load_GroupOutDoor(self, uiGroupID) -> "CNtlNaviGroupOutDoorInfo": ...
    def Load_GroupInDoor(self) -> "CNtlNaviGroupInDoorInfo": ...
    def Load_PropOutDoor(self, uiFieldID, pPath=None) -> "CNtlNaviPropOutDoorInfo": ...
    def Load_PropInDoor(self, uiBlockID, pPath=None) -> "CNtlNaviPropInDoorInfo": ...

    def Unload_NaviInfo(self, pNaviInfo) -> None: ...
    def Unload_AllNaviInfo(self) -> None: ...


def GetLoadedWorld(self) -> "CNtlNaviWorldInfo":
    return m_pLoadedWorldInfo


# #endif
