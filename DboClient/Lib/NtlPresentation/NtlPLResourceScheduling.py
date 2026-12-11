# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLResourceScheduling.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLResourceScheduling.cpp` (706 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLResourceScheduling import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)

# framework
from NtlTimer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)

# Performance Check ( Develop )
##define USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK

MAX_LOAD_CHARACTER_SCHEDULING_TIME = 4.0
MAX_LOAD_OBJECT_SCHEDULING_TIME = 3.0

MAX_DELETE_SCHEDULING_TIME = 0.1

# 이 시간을 넘기면 rest time 을 뻥튀기 한다.
MAX_LOAD_CHARACTER_OVER_WEIGHT = 0.07
MAX_LOAD_OBJECT_OVER_WEIGHT = 0.05

DEFAULT_LOAD_OBJECT_REST_TIME = 0.01
DEFAULT_LOAD_CHARACTER_REST_TIME = 0.02

g_bLoadSeamless = False
g_fLoadObjectTime = 0.08
g_fLoadObjectSeamlessTime = 0.05
g_fLoadCharacterSeamlessTime = 0.06

#
# \brief Construction
def __init__(self):
    m_byEntityType = 0

    m_fLoadCurrTime = 0.0
    m_fLoadSchedulingTime = g_fLoadObjectTime

#
# \brief Destruction
def __del__(self):
    # Delete Schedule占쏙옙 占쌍댐옙 clump 占쏙옙 占쏙옙占쏙옙占싼댐옙.
    pResource: "CNtlPLResource" = None
    itDelete: "ListScheduling.iterator" = None
    for itDelete in range(m_listClumpDeleteSchedule.begin(), m_listClumpDeleteSchedule.end()):
        pResource = (*itDelete)
        GetNtlResourceManager().UnLoad(pResource)
    m_listClumpDeleteSchedule.clear()

    # Load Schedule占쏙옙 占쌍댐옙 clump 占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙占싼댐옙.
    it: "MapScheduling.iterator" = None
    for it in range(m_mapClumpLoadSchedule.begin(), m_mapClumpLoadSchedule.end()):
        CNtlResourceScheduleManager.FreeListFree((*it).second)
    m_mapClumpLoadSchedule.clear()

#
# \brief Obejct ���� Clump���� �����층 �ε� ( ���� ���������� ���� ���߿� �ε��Ѵ�. )
# \param fElapsed	(RwReal) ���� ������Ʈ���� ��� �ð�
def UpdateObjectLoadScheduling(self, fElapsed) -> None:
    fSum = 0.0
    dwTime: "DWORD" = None

    pNode: "SResourceScheduleNode" = None
    pResource: "CNtlPLResource" = None
    pPLEntity: "CNtlPLEntity" = None

    it: "MapScheduling.iterator" = None

    # #ifdef USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK  (preprocessor? i barely know her)
    dwCount = 0
    # #endif

    # The map is rotated for a certain period of time and is loaded unconditionally. (Improving the loading speed of the data that was read.)
    while True:  # was: for(it = m_mapClumpLoadSchedule.begin(); it != m_mapClumpLoadSchedule.end();)  TODO(snake): figure out what this loop does
        dwTime = GetTickCount()

        pNode = (*it).second
        pPLEntity = (*it).first
        if pPLEntity:
            pPLEntity.CallPreSchedulingResource()

        pResource = GetNtlResourceManager().LoadClump(pNode.chFileName, pNode.chResourcePath)

        if pPLEntity:
            pPLEntity.CallSchedulingResource(pResource)
            pPLEntity.CallSchedulingResourceOnly()

        it = m_mapClumpLoadSchedule.erase(it)
        CNtlResourceScheduleManager.FreeListFree(pNode)

        # #ifdef USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK
        dwCount += 1
        # #endif

        fSum += (GetTickCount() - dwTime)/1000.0
        if fSum > g_fLoadObjectTime:
            break

    # #ifdef USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK
    fRealTime = fSum
    # #endif

    if fSum > MAX_LOAD_OBJECT_OVER_WEIGHT:
        fSum *= 5.0
        if fSum > MAX_LOAD_OBJECT_SCHEDULING_TIME:
            fSum = MAX_LOAD_OBJECT_SCHEDULING_TIME

    m_fLoadSchedulingTime = DEFAULT_LOAD_OBJECT_REST_TIME + fSum

    # #ifdef USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK
    NtlLogFilePrintArgs( "[OBJECT] : %d loading for one tick, time is %3.3f sec and after rest time %3.3f sec", dwCount, fRealTime, m_fLoadSchedulingTime)
    # #endif

#
# \brief Object 占쏙옙占쏙옙 clump占쏙옙占쏙옙 Seamless 占싸듸옙 ( 占쏙옙占쏙옙 占쏙옙占쏙옙 占심몌옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싸듸옙 )
# \param fElapsed	(RwReal) ���� ������Ʈ���� ����� �ð�
def UpdateObjectLoadSeamlessScheduling(self, fElapsed) -> None:
    fSum = 0.0
    dwTime: "DWORD" = None

    pNode: "SResourceScheduleNode" = None
    pResource: "CNtlPLResource" = None
    pPLEntity: "CNtlPLEntity" = None

    it: "MapScheduling.iterator" = None

    # #ifdef USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK
    dwCount = 0
    # #endif

    while True:  # was: for(it = m_mapClumpLoadSchedule.begin(); it != m_mapClumpLoadSchedule.end();)  TODO(snake): figure out what this loop does
        dwTime = GetTickCount()

        pNode = (*it).second
        pPLEntity = (*it).first
        if pPLEntity:
            pPLEntity.CallPreSchedulingResource()

        pResource = GetNtlResourceManager().LoadClump(pNode.chFileName, pNode.chResourcePath)

        if pPLEntity:
            pPLEntity.CallSchedulingResource(pResource)
            pPLEntity.CallSchedulingResourceOnly()

        it = m_mapClumpLoadSchedule.erase(it)
        CNtlResourceScheduleManager.FreeListFree(pNode)

        # #ifdef USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK
        dwCount += 1
        # #endif

        # 占십댐옙 20 frm
        fSum += (GetTickCount() - dwTime)/1000.0
        if fSum > g_fLoadObjectSeamlessTime:
            break

    # #ifdef USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK
    fRealtime = fSum
    # #endif

    if fSum > MAX_LOAD_OBJECT_OVER_WEIGHT:
        fSum *= 5.0
        if fSum > MAX_LOAD_OBJECT_SCHEDULING_TIME:
            fSum = MAX_LOAD_OBJECT_SCHEDULING_TIME

    m_fLoadSchedulingTime = DEFAULT_LOAD_OBJECT_REST_TIME + fSum

    # #ifdef USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK
    NtlLogFilePrintArgs( "[OBJECTSEAMLESS] : %d loading for one tick, time is %3.3f sec and after rest time %3.3f sec", dwCount, fRealtime, m_fLoadSchedulingTime)
    # #endif

#
# \brief �����층 ������Ʈ�� �ε��Ѵ�.
# \param fElapsed	(RwReal) ���� ������Ʈ���� ����� �ð�
def UpdateLoadScheduling(self, fElapsed) -> None:
    m_fLoadCurrTime += fElapsed
    if m_fLoadCurrTime <= m_fLoadSchedulingTime:
        return

    m_fLoadCurrTime -= m_fLoadSchedulingTime

    if m_mapClumpLoadSchedule.empty():
        return

    # 占쏙옙占쏙옙占쏙옙트 占쏙옙 占쏙옙占쏙옙占쏙옙트 占싼댐옙.
    UpdateObjectLoadScheduling(fElapsed)

#
# \brief �ɸ��� ������� �����췯�� ������Ʈ �Ѵ�.
def UpdateLoadSeamlessScheduling(self, fElapsed) -> None:
    if m_mapClumpLoadSchedule.empty():
        return

    UpdateObjectLoadSeamlessScheduling(fElapsed)

#
# \brief ������ ����� �����층�Ѵ�.
def UpdateDeleteScheduling(self, fElapsed) -> None:
    if m_listClumpDeleteSchedule.empty():
        return

    fSumTime = 0.0
    dwTime: "DWORD" = None
    fFps = ( 1.0 / CNtlTimer.GetFps() ) * 0.1
    if fFps > 0.1:
        fFps = 0.1

    pResource: "CNtlPLResource" = None
    it = m_listClumpDeleteSchedule.begin()

    dwTime = GetTickCount()

    while 1:

        pResource = (*it)
        GetNtlResourceManager().UnLoad(pResource)

        it = m_listClumpDeleteSchedule.erase(it)

        if m_listClumpDeleteSchedule.empty():
            break

        fSumTime = (GetTickCount() - dwTime)/1000.0

        if fSumTime > fFps:
            break

#
# \brief Unit�� �����층 �ε��� Entity�� Type�� ����
# \param byEntityType	(RwUInt8) 占쏙옙티티占쏙옙 타占쏙옙
def SetEntityType(self, byEntityType) -> None:
    m_byEntityType = byEntityType

#
# \brief
def Update(self, fElapsed) -> None:
    if g_bLoadSeamless:
        UpdateLoadSeamlessScheduling(fElapsed)
    else:
        UpdateLoadScheduling(fElapsed)

    UpdateDeleteScheduling(fElapsed)

def AddSchedulingNode(self, pPLEntity, pNode) -> None:
    m_mapClumpLoadSchedule[pPLEntity] = pNode

def UnLoadScheduling(self, pPLEntity, pResource) -> None:
    if pResource == None:
        it = m_mapClumpLoadSchedule.find(pPLEntity)
        if it != m_mapClumpLoadSchedule.end():
            CNtlResourceScheduleManager.FreeListFree((*it).second)
            m_mapClumpLoadSchedule.erase(it)
    else:
        m_listClumpDeleteSchedule.push_back(pResource)

def IsEmptyLoadScheduling(self) -> "RwBool":
    if m_mapClumpLoadSchedule.empty():
        return True

    return False

#////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief Construction
def __init__(self):
    pass  # TODO(snake): port the rest of this

#
# \brief Destruction
def __del__(self):
    it: "ListCharScheduling.iterator" = None
    for it in range(m_listCharClumpLoadSchedule.begin(), m_listCharClumpLoadSchedule.end()):
        CNtlResourceScheduleManager.FreeListFree((*it).pNode)
    m_listCharClumpLoadSchedule.clear()

#
# \brief Update
# \param fElapsed	(RwReal) 占쏙옙占쏙옙 占쏙옙占쏙옙占쌈울옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙트 Time
def Update(self, fElapsed) -> None:
    #UpdateCharacterLoadScheduling( fElapsed );
    UpdateCharacterLoadSeamlessScheduling( fElapsed )

    CNtlResourceScheduleUnit.UpdateDeleteScheduling( fElapsed )

#
# \brief �����층 �ε��� Node�� ����Ѵ�.
# \param pPLEntity	(CNtlPLEntity*) Entity占쏙옙 占쌍쇽옙
# \param pNode		(SResourceScheduleNode*) ResourceNode
def AddSchedulingNode(self, pPLEntity, pNode) -> None:
    # ����Ʈ�� ��ϵ� ����ü
    sCharUnit: "SResourceScheduleCharUnit" = None
    sCharUnit.pPLEntity = pPLEntity
    sCharUnit.pNode = pNode

    # 占쏙옙占쏙옙트占쏙옙 占쌩곤옙占싼댐옙.
    m_listCharClumpLoadSchedule.push_back( sCharUnit )

#
# \brief �����층 �ε����� Node�� �����Ѵ�.
# \param pPLEntity	(CNtlPLEntity*) 占쏙옙占쏙옙占쏙옙 Entity占쏙옙 占쏙옙占쏙옙占쏙옙
# \param pResource	(CNtlPLResource*) 占쏙옙占쏙옙占쏙옙 占쏙옙占쌀쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙
def UnLoadScheduling(self, pPLEntity, pResource) -> None:
    # pResource占쏙옙 NULL占쏙옙 占쏙옙占승다몌옙 占쏙옙占쏙옙트占쏙옙占쏙옙 占쏙옙占쏙옙占쌔억옙 占싼댐옙.
    # multimap으로 자료구조를 바꿔야함
    if pResource == None:
        it = m_listCharClumpLoadSchedule.begin()
        while it != m_listCharClumpLoadSchedule.end():
            # 占쏙옙占쏙옙트占쏙옙占쏙옙 占싯삼옙占싹울옙 占쏙옙占쏙옙
            if (*it).pPLEntity == pPLEntity:
                CNtlResourceScheduleManager.FreeListFree((*it).pNode)
                m_listCharClumpLoadSchedule.erase(it)
                return
            else:
                it += 1
    else:
        # 삭제할 리스트를 등록한다.
        m_listClumpDeleteSchedule.push_back(pResource)

#
# \brief �����층 �ε� �� ����Ʈ�� ����ִ°�?
# \returns 비어있는지 여부
def IsEmptyLoadScheduling(self) -> "RwBool":
    if m_listCharClumpLoadSchedule.empty():
        return True

    return False

#
# \brief ĳ������ �����층�� ��� �ִ� clump�� �ε��Ѵ�.
# \param fElapsed	(RwReal) ����ð�
def UpdateCharacterLoadScheduling(self, fElapsed) -> None:
    m_fLoadCurrTime += fElapsed

    # 占쏙옙占쏙옙占쏙옙 占심렸댐옙 占시곤옙占쏙옙큼 占쏙옙占쏙옙占쏙옙 占십았다몌옙 占쏙옙占쏙옙占싼댐옙.
    if m_fLoadCurrTime <= m_fLoadSchedulingTime:
        return

    m_fLoadCurrTime = 0.0

    # 占쏙옙占쌕몌옙 占쏙옙占쏙옙
    if IsEmptyLoadScheduling():
        return

    pNode = None
    pResource = None
    pPLEntity = None

    it = m_listCharClumpLoadSchedule.begin()

    dwTime = GetTickCount()

    pPLEntity = (*it).pPLEntity
    pNode = (*it).pNode

    # Entity占쏙옙占쏙옙 Resource占쏙옙 占싸듸옙占싹깍옙 占쏙옙占쏙옙 占싯뤄옙占쌔댐옙.
    if pPLEntity:
        pPLEntity.CallPreSchedulingResource()

    # 占쏙옙占쌀쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싶쇽옙
    pResource = GetNtlResourceManager().LoadClump(pNode.chFileName, pNode.chResourcePath)

    # 占쏙옙占쌀쏙옙占쏙옙 占싸듸옙
    if pPLEntity:
        pPLEntity.CallSchedulingResource(pResource)
        pPLEntity.CallSchedulingResourceOnly()

    m_listCharClumpLoadSchedule.erase(it)
    # 占쏙옙占쌀쏙옙占쏙옙 占싸듸옙占쏙옙占식울옙占쏙옙 占쌥븝옙占쌘몌옙 占쏙옙占쏙옙占쌔댐옙.
    CNtlResourceScheduleManager.FreeListFree(pNode)

    dwTime = GetTickCount() - dwTime

    m_fLoadSchedulingTime = g_fCharScheduleTime


#
# \brief Cash 占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占싸듸옙 占쌈듸옙占쏙옙 占쏙옙占쏙옙키占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙트 占쌉쇽옙
# \param fElapsed	(RwReal) ���� ������Ʈ���� ����� �ð�
def UpdateCharacterLoadSeamlessScheduling(self, fElapsed) -> None:
    m_fLoadCurrTime += fElapsed

    # 占쏙옙占쏙옙占쏙옙 占심렸댐옙 占시곤옙占쏙옙큼 占쏙옙占쏙옙占쏙옙 占십았다몌옙 占쏙옙占쏙옙占싼댐옙.
    if m_fLoadCurrTime <= m_fLoadSchedulingTime:
        return

    m_fLoadCurrTime = 0.0

    # 占쏙옙占쌕몌옙 占쏙옙占쏙옙
    if IsEmptyLoadScheduling():
        return

    dwTime = 0
    fSum = 0.0

    pNode = None
    pResource = None
    pPLEntity = None

    it: "ListCharScheduling.iterator" = None

    # #ifdef USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK
    dwCount = 0
    # #endif

    while True:  # was: for(it = m_listCharClumpLoadSchedule.begin(); it != m_listCharClumpLoadSchedule.end();)  TODO(snake): figure out what this loop does
        dwTime = GetTickCount()

        pPLEntity = (*it).pPLEntity
        pNode = (*it).pNode

        # Entity占쏙옙占쏙옙 Resource占쏙옙 占싸듸옙占싹깍옙 占쏙옙占쏙옙 占싯뤄옙占쌔댐옙.
        if pPLEntity:
            pPLEntity.CallPreSchedulingResource()

        # 占쏙옙占쌀쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싶쇽옙
        pResource = GetNtlResourceManager().LoadClump(pNode.chFileName, pNode.chResourcePath)

        # 占쏙옙占쌀쏙옙占쏙옙 占싸듸옙
        if pPLEntity:
            pPLEntity.CallSchedulingResource(pResource)
            pPLEntity.CallSchedulingResourceOnly()

        it = m_listCharClumpLoadSchedule.erase(it)
        CNtlResourceScheduleManager.FreeListFree(pNode)

        dwTime = GetTickCount() - dwTime

        # #ifdef USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK
        dwCount += 1
        # #endif

        fSum += (dwTime/1000.0)
        if fSum > g_fLoadCharacterSeamlessTime:
            break

    # #ifdef USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK
    fRealTime = fSum
    # #endif

    if fSum > MAX_LOAD_CHARACTER_OVER_WEIGHT:
        fSum *= 5.0
        if fSum > MAX_LOAD_CHARACTER_SCHEDULING_TIME:
            fSum = MAX_LOAD_CHARACTER_SCHEDULING_TIME

    m_fLoadSchedulingTime = g_fCharScheduleTime + fSum

    # #ifdef USE_RESOURCE_SCHEDULING_PERFORMANCE_CHECK
    NtlLogFilePrintArgs( "[CHARACTER] : %d loading for one tick, time is %3.3f sec and after rest time %3.3f sec", dwCount, fRealTime, m_fLoadSchedulingTime)
    # #endif
#////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////

RwFreeList* CNtlResourceScheduleManager.m_pScheduleNodeFreeList = None
/* scheduling node memory pool **/


def AllocFreeList(self) -> "RwBool":
    NTL_FUNCTION("CNtlReourceScheduleManager::AllocFreeList")

    iBlockSize = 500
    m_pScheduleNodeFreeList = RwFreeListCreate(len(SResourceScheduleNode), iBlockSize, 16, rwMEMHINTDUR_GLOBAL)
    RWS_ASSERT(m_pScheduleNodeFreeList, "CNtlReourceScheduleManager::AllocFreeList")

    NTL_RETURN(True)

def DeAllocFreeList(self) -> None:
    NTL_FUNCTION("CNtlReourceScheduleManager::DeAllocFreeList")

    if m_pScheduleNodeFreeList:
        RwFreeListDestroy(m_pScheduleNodeFreeList)
        m_pScheduleNodeFreeList = 0

    NTL_RETURNVOID()

def FreeListFree(self, pData) -> None:
    RwFreeListFree(m_pScheduleNodeFreeList, pData)

def __del__(self):
    pUnit: "CNtlResourceScheduleUnit" = None
    it: "MapScheduleUnit.iterator" = None

    for it in range(m_mapUnit.begin(), m_mapUnit.end()):
        pUnit = (*it).second
        NTL_DELETE(pUnit)

    m_mapUnit.clear()

def Update(self, fElapsed) -> None:
    # Kell
    bCz = False
    if bCz:
        return

    it: "MapScheduleUnit.iterator" = None
    for it in range(m_mapUnit.begin(), m_mapUnit.end()):
        (*it).second.Update(fElapsed)

def FindUnit(self, byEntityType) -> "CNtlResourceScheduleUnit":
    it = m_mapUnit.find(byEntityType)
    if it == m_mapUnit.end():
        return None

    return (*it).second

def AddSchedulingClump(self, pStrName, pResourcePath, pEntity) -> None:
    pNode = RwFreeListAlloc(m_pScheduleNodeFreeList, rwMEMHINTDUR_GLOBAL)
    pNode.uiResType = rwID_CLUMP
    strcpy_s(pNode.chResourcePath, pResourcePath)
    strcpy_s(pNode.chFileName, pStrName)

    byEntityType = pEntity.GetClassType()

    # 확占쏙옙 by Kell
    # ĳ���Ϳ� �������� �ٸ� ����� �����층 �ε��� ����Ѵ�.
    pUnit = FindUnit(byEntityType)
    if pUnit == None:
        if byEntityType == PLENTITY_CHARACTER or byEntityType == PLENTITY_ITEM:
            pUnit = NTL_NEW CNtlResourceScheduleCharUnit
        else:
            pUnit = NTL_NEW CNtlResourceScheduleUnit

        pUnit.SetEntityType(byEntityType)
        m_mapUnit[byEntityType] = pUnit

    pUnit.AddSchedulingNode(pEntity, pNode)

def UnLoadScheduling(self, pPLEntity, pResource) -> None:
    if pPLEntity == None:
        return

    pUnit = FindUnit(pPLEntity.GetClassType())

    if pUnit == None:
        return

    pUnit.UnLoadScheduling(pPLEntity, pResource)

def IsEmptyLoadScheduling(self, byEntityType) -> "RwBool":
    pUnit = FindUnit(byEntityType)
    if pUnit == None:
        return True

    return pUnit.IsEmptyLoadScheduling()

def GetLoadObjectSeamlessScheduling() -> "RwBool":
    return g_bLoadSeamless

def SetLoadObjectSeamlessScheduling(bEnable) -> None:
    g_bLoadSeamless = bEnable

def SetLoadObjectSchedulingOneTickTime(fTime) -> None:
    g_fLoadObjectTime = fTime

def SetLoadObjectSeamlessSchedulingOneTickTime(fTime) -> None:
    g_fLoadObjectSeamlessTime = fTime
