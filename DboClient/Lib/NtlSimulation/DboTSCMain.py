# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSCMain.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSCMain.cpp` (1412 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DboTSCMain import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from DboTSCQRecv import *  # noqa: F403 (it is fine)
from DboTSCTAgency import *  # noqa: F403 (it is fine)
from DboTSCTRecv import *  # noqa: F403 (it is fine)
from DboTSCObjAgency import *  # noqa: F403 (it is fine)
from DboTSFactory import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from SpawnTable import *  # noqa: F403 (it is fine)
from DboTSEntityFastFinder import *  # noqa: F403 (it is fine)
from NtlUnzip import *  # noqa: F403 (it is fine)
from NtlCipher import *  # noqa: F403 (it is fine)


class CClientTSLog(CNtlTSLog):
    # protected:  (we are all consenting adults here)
    def OnLogEvent(self, pLog) -> None:
        DBO_WARNING_MESSAGE(pLog )

#
# Client TS main


CDboTSCMain* CDboTSCMain.s_pInstance = None


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        NTL_ASSERT( None == s_pInstance, "CDboTSCMain::CDboTSCMain" )

        s_pInstance = self

        m_bCreated = False

        m_pEntityFastFinder = 0

        m_pQAgency = 0
        m_pTAgency = 0
        m_pObjAgency = 0

        m_bSchedulingLoad = False

        m_pclQuestZip = None
        m_pclTriggerZip = None
        m_pclObjectZip = None

        m_pQRecv = 0
        m_pTRecv = 0

def __del__(self):
    Delete()

    NTL_ASSERT( s_pInstance, "CDboTSCMain::~CDboTSCMain" )
    s_pInstance = None

def IsCreated(self) -> "bool":
    return m_bCreated

def Create(self) -> "bool":
    m_strQuestPath = ".\\ts\\quest.e"
    m_strTriggerPath = ".\\ts\\pctrigger.e"
    m_strObjectPath = ".\\ts\\objtrigger.e"

    if not HasEventMapperFromFile():
        m_bSchedulingLoad = False
    else:
        m_bSchedulingLoad = True

    m_pclQuestZip = NTL_NEW CNtlUnzip
    m_pclTriggerZip = NTL_NEW CNtlUnzip
    m_pclObjectZip = NTL_NEW CNtlUnzip

    m_pEntityFastFinder = NTL_NEW CDboTSEntityFastFinder

    if not m_pEntityFastFinder.Create():
        CNtlTSLog.Log( "Can not create CDboTSEntityFastFinder instance. [%s]", TS_CODE_TRACE() )

        NTL_DELETE( m_pEntityFastFinder )

    v3Pos: "RwV3d" = None
    pTSWorldMng = None
    pWorldTbl = API_GetTableContainer().GetWorldTable()
    for e in :TABLEIT itWorld = pWorldTbl.Begin(); itWorld != pWorldTbl.End(); itWorld += 1:
        pWorldTblData = itWorld.second

        if m_pEntityFastFinder:
            pTSWorldMng = m_pEntityFastFinder.CreateWorldMng( pWorldTblData )

        pNPCSpawnTbl = API_GetTableContainer().GetNpcSpawnTable( pWorldTblData.tblidx )
        for e in :TABLEIT itNPCSpawn = pNPCSpawnTbl.Begin(); itNPCSpawn != pNPCSpawnTbl.End(); itNPCSpawn += 1:
            pNPCSpwnTblData = itNPCSpawn.second

            pNPCTblData = API_GetTableContainer().GetNpcTable().FindData( pNPCSpwnTblData.mob_Tblidx )

            if pNPCTblData and pNPCTblData.dwFunc_Bit_Flag & NPC_FUNC_FLAG_QUEST_GRANTER:
                v3Pos.x = pNPCSpwnTblData.vSpawn_Loc.x
                v3Pos.y = pNPCSpwnTblData.vSpawn_Loc.y
                v3Pos.z = pNPCSpwnTblData.vSpawn_Loc.z

                RegisterNPCPosition( itWorld.first, pNPCSpwnTblData.mob_Tblidx, v3Pos )

                if m_pEntityFastFinder and pTSWorldMng:
                    pTSWorldMng.AddNPC( v3Pos.x, v3Pos.z, pNPCSpwnTblData.mob_Tblidx )

        if m_pEntityFastFinder and pTSWorldMng and pTSWorldMng.IsEmptyEntity():
            m_pEntityFastFinder.DeleteWorldMng( pTSWorldMng )
            pTSWorldMng = None

    bRet = CDboTSMain.Create()

    if bRet:
        m_bCreated = True

    return bRet

def Delete(self) -> None:
    ClearAllNPCPosition()

    if m_pEntityFastFinder:
        m_pEntityFastFinder.Delete()

        NTL_DELETE( m_pEntityFastFinder )

    DeleteAgency_Quest()
    DeleteAgency_Trigger()
    DeleteAgency_Object()

    CDboTSMain.Delete()

    NTL_DELETE( m_pclQuestZip )
    NTL_DELETE( m_pclTriggerZip )
    NTL_DELETE( m_pclObjectZip )

    m_bCreated = False

def CreateAgency_Quest(self) -> "CDboTSCQAgency":
    DeleteAgency_Quest()

    pObj = m_pUIFactory.CreateObj( "CDboTSCQAgency" )
    if 0 == pObj or not pObj.IsDerivedClass( "CDboTSCQAgency" ):
        CNtlTSLog.Log( "Can not type cast from CNtlTSUIObject to CDboTSCQAgency. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        if 0 != pObj:
            m_pUIFactory.DeleteObj( pObj )
        return 0

    m_pQAgency = pObj
    m_pQAgency.SetParent( self )
    m_pQAgency.SetRecv( GetQRecv() )

    return m_pQAgency

def DeleteAgency_Quest(self) -> None:
    if m_pQAgency:
        DeleteAgency( (CNtlTSAgency*&)m_pQAgency )

def CreateAgency_Trigger(self) -> "CDboTSCTAgency":
    DeleteAgency_Trigger()

    pObj = m_pUIFactory.CreateObj( "CDboTSCTAgency" )
    if 0 == pObj or not pObj.IsDerivedClass( "CDboTSCTAgency" ):
        CNtlTSLog.Log( "Can not type cast from CNtlTSUIObject to CDboTSCTAgency. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        if 0 != pObj:
            m_pUIFactory.DeleteObj( pObj )
        return 0

    m_pTAgency = pObj
    m_pTAgency.SetParent( self )
    m_pTAgency.SetRecv( GetTRecv() )

    return m_pTAgency

def DeleteAgency_Trigger(self) -> None:
    if m_pTAgency:
        DeleteAgency( (CNtlTSAgency*&)m_pTAgency )

def CreateAgency_Object(self) -> "CDboTSCObjAgency":
    DeleteAgency_Object()

    pObj = m_pUIFactory.CreateObj( "CDboTSCObjAgency" )
    if 0 == pObj or not pObj.IsDerivedClass( "CDboTSCObjAgency" ):
        CNtlTSLog.Log( "Can not type cast from CNtlTSUIObject to CDboTSCObjAgency. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        if 0 != pObj:
            m_pUIFactory.DeleteObj( pObj )
        return 0

    m_pObjAgency = pObj
    m_pObjAgency.SetParent( self )

    return m_pObjAgency

def DeleteAgency_Object(self) -> None:
    if m_pObjAgency:
        DeleteAgency( (CNtlTSAgency*&)m_pObjAgency )

def FindQuestFromTS(self, tId) -> "CNtlTSTrigger":
    it = m_defQuest.find( tId )
    if it == m_defQuest.end():
        if m_bSchedulingLoad:
            if not LoadTriggerObjectFromUnZip( tId, m_pclQuestZip, m_defQuest ):
                return 0
            else:
                it = m_defQuest.find( tId )

                if it == m_defQuest.end():
                    return 0

                return it.second

        return 0

    return it.second

def BeginQuestFromTS(self) -> "CNtlTSMain.mapdef_TLISTC_CIT":
    return m_defQuest.begin()

def EndQuestFromTS(self) -> "CNtlTSMain.mapdef_TLISTC_CIT":
    return m_defQuest.end()

def FindTriggerFromTS(self, tId) -> "CNtlTSTrigger":
    it = m_defTrigger.find( tId )
    if it == m_defTrigger.end():
        if m_bSchedulingLoad:
            if not LoadTriggerObjectFromUnZip( tId, m_pclTriggerZip, m_defTrigger ):
                return 0
            else:
                it = m_defTrigger.find( tId )

                if it == m_defTrigger.end():
                    return 0

                return it.second

        return 0

    return it.second

def BeginTriggerFromTS(self) -> "CNtlTSMain.mapdef_TLISTC_CIT":
    return m_defTrigger.begin()

def EndTriggerFromTS(self) -> "CNtlTSMain.mapdef_TLISTC_CIT":
    return m_defTrigger.end()

def FindObjectFromTS(self, tId) -> "CNtlTSTrigger":
    it = m_defObject.find( tId )
    if it == m_defObject.end():
        if m_bSchedulingLoad:
            if not LoadTriggerObjectFromUnZip( tId, m_pclObjectZip, m_defObject ):
                return 0
            else:
                it = m_defObject.find( tId )

                if it == m_defObject.end():
                    return 0

                return it.second

        return 0

    return it.second

def BeginObjectFromTS(self) -> "CNtlTSMain.mapdef_TLISTC_CIT":
    return m_defObject.begin()

def EndObjectFromTS(self) -> "CNtlTSMain.mapdef_TLISTC_CIT":
    return m_defObject.end()

def FindNPCPosition(self, WorldIdx, NPCIdx) -> "RwV3d":
    Key = ((WorldIdx << 32) | NPCIdx)

    it = m_defNPCPosList.find( Key )
    if it == m_defNPCPosList.end():
        return None

    return &it.second.Pos

def LoadLog(self) -> "bool":
    UnloadLog()

    m_pLog = NTL_NEW CClientTSLog
    CNtlTSLog.Register( m_pLog )

    return True

def UnloadLog(self) -> None:
    if m_pLog:
        CNtlTSLog.Unregister()

        NTL_DELETE( m_pLog )

def LoadFactories(self) -> "bool":
    UnloadFactories()

    # Entity factory 생성
    m_pEntityFactory = NTL_NEW CDboTSEntityFactory
    m_pEntityFactory.RegisterEntityType()

    # Control factory 생성
    m_pCtrlFactory = NTL_NEW CDboTSCCtrlFactory
    m_pCtrlFactory.RegisterCtrlType()

    # UI factory 생성
    m_pUIFactory = NTL_NEW CDboTSCUIFactory
    m_pUIFactory.RegisterUIType()

    return True

def UnloadFactories(self) -> None:
    NTL_DELETE( m_pUIFactory )
    NTL_DELETE( m_pCtrlFactory )
    NTL_DELETE( m_pEntityFactory )

def LoadScripts(self) -> "bool":
    UnloadAllScripts()

    if 'e' == m_strQuestPath[m_strQuestPath.size()-1]:
        if m_bSchedulingLoad:
            if not LoadTSCryptoData_UnZip( m_strQuestPath, m_pclQuestZip ):
                return False
        else:
            if not LoadTSCryptoData( m_strQuestPath, m_defQuest ):
                return False
    else:
        if not LoadTSZip( m_strQuestPath, m_defQuest ):
            char szPath[1024], szName[128]
            _splitpath_s( m_strQuestPath.c_str(), 0, 0, szPath, 1024, szName, 128, 0, 0 )
            strPath = szPath
            strPath += szName

            if not LoadTSPath( strPath.c_str(), m_defQuest ):
                return False

    if 'e' == m_strTriggerPath[m_strTriggerPath.size()-1]:
        if m_bSchedulingLoad:
            if not LoadTSCryptoData_UnZip( m_strTriggerPath, m_pclTriggerZip ):
                return False
        else:
            if not LoadTSCryptoData( m_strTriggerPath, m_defTrigger ):
                return False
    else:
        if not LoadTSZip( m_strTriggerPath, m_defTrigger ):
            char szPath[1024], szName[128]
            _splitpath_s( m_strTriggerPath.c_str(), 0, 0, szPath, 1024, szName, 128, 0, 0 )
            strPath = szPath
            strPath += szName

            if not LoadTSPath( strPath.c_str(), m_defTrigger ):
                return False

    if 'e' == m_strObjectPath[m_strObjectPath.size()-1]:
        if m_bSchedulingLoad:
            if not LoadTSCryptoData_UnZip( m_strObjectPath, m_pclObjectZip ):
                return False
        else:
            if not LoadTSCryptoData( m_strObjectPath, m_defObject ):
                return False
    else:
        if not LoadTSZip( m_strObjectPath, m_defObject ):
            char szPath[1024], szName[128]
            _splitpath_s( m_strObjectPath.c_str(), 0, 0, szPath, 1024, szName, 128, 0, 0 )
            strPath = szPath
            strPath += szName

            if not LoadTSPath( strPath.c_str(), m_defObject ):
                return False

    return True

def UnloadAllScripts(self) -> None:
    it: "mapdef_TLIST.iterator" = None

    it = m_defQuest.begin()
    while True:  # was: for(; it != m_defQuest.end(); ++it)  TODO(snake): figure out what this loop does
        pTrig = it.second
        m_pEntityFactory.DeleteObj( (CNtlTSScrObject*&)pTrig )
    m_defQuest.clear()

    it = m_defTrigger.begin()
    while True:  # was: for(; it != m_defTrigger.end(); ++it)  TODO(snake): figure out what this loop does
        pTrig = it.second
        m_pEntityFactory.DeleteObj( (CNtlTSScrObject*&)pTrig )
    m_defTrigger.clear()

    it = m_defObject.begin()
    while True:  # was: for(; it != m_defObject.end(); ++it)  TODO(snake): figure out what this loop does
        pTrig = it.second
        m_pEntityFactory.DeleteObj( (CNtlTSScrObject*&)pTrig )
    m_defObject.clear()

def LoadEventMappers(self) -> "bool":
    if not LoadEventMapperFromFile():
        return LoadEventMapperFromRunTime()

    # ts\evt.e was generated before the side icon event existed. Build that mapper from the loaded triggers
    # so quests started by clicking a side icon (e.g. the world boss quests) can be found.
    if None == FindEventMapper( "CDboTSEMSideIcon" ):
        return BuildSideIconEventMapper()

    return True

def BuildSideIconEventMapper(self) -> "bool":
    pObj = m_pCtrlFactory.CreateObj("CDboTSEMSideIcon")
    if None == pObj or not pObj.IsDerivedClass("CNtlTSEvtMapper") or not pObj.IsDerivedClass("CDboTSEMSideIcon"):
        CNtlTSLog.Log("Can not do type cast from CNtlTSControlObject to CDboTSEMSideIcon. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE())
        if pObj:
            m_pCtrlFactory.DeleteObj(pObj)
        return False

    pMapper = pObj
    m_defEvtMapper[pMapper.GetClassName()] = pMapper

    if not pMapper.AddBuildData("quest", m_defQuest, None, None):
        CNtlTSLog.Log("Building side icon event mapper (quest) is failed. [%s].", TS_CODE_TRACE())
        return False

    if not pMapper.AddBuildData("pctrigger", m_defTrigger, None, None):
        CNtlTSLog.Log("Building side icon event mapper (pctrigger) is failed. [%s].", TS_CODE_TRACE())
        return False

    return True

def UnloadEventMappers(self) -> None:
    it = m_defEvtMapper.begin()
    while True:  # was: for(; it != m_defEvtMapper.end(); ++it)  TODO(snake): figure out what this loop does
        m_pCtrlFactory.DeleteObj( (CNtlTSControlObject *&)it.second )
    m_defEvtMapper.clear()

def LoadRecv(self) -> "bool":
    UnloadRecv()

    pObj: "CNtlTSUIObject" = None

    pObj = m_pUIFactory.CreateObj( "CDboTSCQRecv" )
    if 0 == pObj or not pObj.IsDerivedClass( "CDboTSCQRecv" ):
        CNtlTSLog.Log( "Can not type cast from CNtlTSUIObject to CDboTSCQRecv. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False
    m_pQRecv = pObj

    pObj = m_pUIFactory.CreateObj( "CDboTSCTRecv" )
    if 0 == pObj or not pObj.IsDerivedClass( "CDboTSCTRecv" ):
        CNtlTSLog.Log( "Can not type cast from CNtlTSUIObject to CDboTSCTRecv. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False
    m_pTRecv = pObj

    return True

def UnloadRecv(self) -> None:
    if m_pTRecv:
        m_pUIFactory.DeleteObj( (CNtlTSUIObject*&)m_pTRecv )

    if m_pQRecv:
        m_pUIFactory.DeleteObj( (CNtlTSUIObject*&)m_pQRecv )

def RegisterNPCPosition(self, WorldIdx, NPCIdx, v3Pos) -> None:
    Key = ((WorldIdx << 32) | NPCIdx)

    sPosInfo: "sNPC_POS_INFO" = None
    sPosInfo.Pos = v3Pos

    m_defNPCPosList[Key] = sPosInfo

def ClearAllNPCPosition(self) -> None:
    m_defNPCPosList.clear()

def LoadEventMapper(self, pFileInfo, pBuf) -> None:
    strName = pFileInfo.szFileName

    pos = strName.find( ".evt" )
    if str.npos != pos:
        strName = strName.substr( 0, pos )

    strTypeName = strName

    pos = strName.find( "_" )
    if str.npos != pos:
        strTypeName = strName.substr( 0, pos )

    pEvtMapper = m_pCtrlFactory.CreateObj( strTypeName )
    if pEvtMapper:
        if pEvtMapper.Load(pBuf, pFileInfo.dwUncompressedSize):
            m_defEvtMapper[strName.c_str()] = pEvtMapper
        else:
            CNtlTSLog.Log("Loading event mapper failed. Info[%s]. [%s]", strName.c_str(), TS_CODE_TRACE())

            m_pCtrlFactory.DeleteObj((CNtlTSControlObject*&)pEvtMapper)

def HasEventMapperFromFile(self) -> "bool":
    strEvtPath = ".\\ts\\evt.e"

    pFile: "FILE" = None
    fopen_s( pFile, strEvtPath.c_str(), "rb" )
    if None == pFile:
        return False

    fclose( pFile )

    return True

def LoadEventMapperFromFile(self) -> "bool":
    strEvtPath = ".\\ts\\evt.e"

    pReadBuf = None
    pDecryptBuf = None
    pBuf = None

    # 파일 로딩
    pFile: "FILE" = None
    fopen_s( pFile, strEvtPath.c_str(), "rb" )
    if None == pFile:
        return False

    fseek( pFile, 0, SEEK_END )
    nReadSize = ftell( pFile ) - 4
    fseek( pFile, 0, SEEK_SET )
    pReadBuf = NTL_NEW char[nReadSize]
    nOriginSize: "int" = None
    fread( nOriginSize, len(int), 1, pFile )
    fread( pReadBuf, 1, nReadSize, pFile )
    fclose( pFile )

    # 암호화를 푼다
    strKey = "dnfldbofmftkfkdgowntpdy"
    Cipher: "CNtlCipher" = None
    Cipher.SetKey( DES_CIPHER, strKey.c_str(), strKey.size() )
    pDecryptBuf = NTL_NEW char[nReadSize+512]
    ZeroMemory( pDecryptBuf, nReadSize+512 )
    Cipher.Decrypt( pReadBuf, nReadSize, pDecryptBuf, nReadSize+512 )

    clZip: "CNtlUnzip" = None
    if not clZip.OpenZip( strEvtPath.c_str(), pDecryptBuf, nOriginSize ):
        CNtlTSLog.Log( "Zip file open failed. Info[%s]. [%s]", strEvtPath.c_str(), TS_CODE_TRACE() )

        NTL_ARRAY_DELETE( pReadBuf )
        NTL_ARRAY_DELETE( pDecryptBuf )

        return False

    if not clZip.GotoFirstFile():
        CNtlTSLog.Log( "Zip GotoFirstFile failed. Info[%s]. [%s]", strEvtPath.c_str(), TS_CODE_TRACE() )

        NTL_ARRAY_DELETE( pReadBuf )
        NTL_ARRAY_DELETE( pDecryptBuf )

        return False

    MAX_BUFFER_SIZE = 1024000
    pBuf = NTL_NEW char[MAX_BUFFER_SIZE]

    sInfo: "sUZ_FILEINFO" = None

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        clZip.GetFileInfo( sInfo )

        if sInfo.bFolder:
            continue

        nNameLength = strlen( sInfo.szFileName )

        if nNameLength <= 2:
            continue

        if '.' != sInfo.szFileName[nNameLength-4] or 'e' != sInfo.szFileName[nNameLength-3] or 'v' != sInfo.szFileName[nNameLength-2] or 't' != sInfo.szFileName[nNameLength-1]:
            continue

        if MAX_BUFFER_SIZE < sInfo.dwUncompressedSize:
            MAX_BUFFER_SIZE = sInfo.dwUncompressedSize + 1

            NTL_ARRAY_DELETE( pBuf )

            pBuf = NTL_NEW char[MAX_BUFFER_SIZE]

        if not clZip.ReadFileData( pBuf, sInfo.dwUncompressedSize ):
            CNtlTSLog.Log( "Load TS compressed file. Info[%s]. [%s]", sInfo.szFileName, TS_CODE_TRACE() )
        else:
            LoadEventMapper( sInfo, pBuf )
    while clZip.GotoNextFile():

        NTL_ARRAY_DELETE( pBuf )
    NTL_ARRAY_DELETE( pReadBuf )
    NTL_ARRAY_DELETE( pDecryptBuf )

    return True

def LoadEventMapperFromRunTime(self) -> "bool":
    pObj: "CNtlTSControlObject" = None

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMNPC" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMNPC" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, API_GetTableContainer().GetNpcTable(), None ):
            CNtlTSLog.Log( "Building the npc in the npc event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, API_GetTableContainer().GetNpcTable(), None ):
            CNtlTSLog.Log( "Building the npc in the npc event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMNPC. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    it = API_GetTableContainer().BeginObjectTable()
    itEnd = API_GetTableContainer().EndObjectTable()

    while True:  # was: for(; it != itEnd; ++it)  TODO(snake): figure out what this loop does
        pObj = m_pCtrlFactory.CreateObj( "CDboTSEMObject" )
        if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMObject" ):
            uiWorldTblIdx = it.first

            sprintf_s( g_NtlTSString, "CDboTSEMObject_%d", uiWorldTblIdx )

            m_defEvtMapper[g_NtlTSString] = pObj

            if not (pObj).AddBuildData( "quest", m_defQuest, it.second, uiWorldTblIdx ):
                CNtlTSLog.Log( "Building the npc in the object event mapper is failed. [%s].", TS_CODE_TRACE() )
                return False

            if not (pObj).AddBuildData( "pctrigger", m_defTrigger, it.second, uiWorldTblIdx ):
                CNtlTSLog.Log( "Building the npc in the object event mapper is failed. [%s].", TS_CODE_TRACE() )
                return False
        else:
            CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMObject. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
            return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMItem" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMItem" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, API_GetTableContainer().GetItemTable(), None ):
            CNtlTSLog.Log( "Building the item in the item event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, API_GetTableContainer().GetItemTable(), None ):
            CNtlTSLog.Log( "Building the item in the item event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMItem. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMSvrEvt" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMSvrEvt" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building server event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building server event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMSvrEvt. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMSkill" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMSkill" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building skill event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building skill event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMSkill. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMColRgn" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMColRgn" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building collision region event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building collision region mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMColRgn. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMRB" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMRB" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building rank-battle event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building rank-battle mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMRB. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMMob" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMMob" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, API_GetTableContainer().GetMobTable(), None ):
            CNtlTSLog.Log( "Building the mob in the mob event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, API_GetTableContainer().GetMobTable(), None ):
            CNtlTSLog.Log( "Building the mob in the mob event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMMob. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMBindStone" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMBindStone" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building bind stone event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building bind stone event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMBindStone. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMSearchQuest" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMSearchQuest" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building quest search event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building quest search event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMSearchQuest. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMItemUpgrade" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMItemUpgrade" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building item upgrade event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building item upgrade event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMItemUpgrade. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMTeleport" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMTeleport" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building teleport event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building teleport event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMTeleport. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMBudokai" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMBudokai" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building budokai mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building budokai event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMBudokai. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMSlotMachine" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMSlotMachine" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building SlotMachine event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building SlotMachine event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMSlotMachine. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMHoipoiMix" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMHoipoiMix" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building HoipoiMix event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building HoipoiMix event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMHoipoiMix. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMPrivateShop" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMPrivateShop" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building PrivateShop event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building PrivateShop event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMPrivateShop. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMFreeBattle" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMFreeBattle" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building FreeBattle event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building FreeBattle event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMFreeBattle. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMItemIdentity" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMItemIdentity" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building item identity event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building item identity event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMItemIdentity. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMUseMail" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMUseMail" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building use mail event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building use mail event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMUseMail. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    pObj = m_pCtrlFactory.CreateObj( "CDboTSEMParty" )
    if pObj and pObj.IsDerivedClass( "CNtlTSEvtMapper" ) and pObj.IsDerivedClass( "CDboTSEMParty" ):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData( "quest", m_defQuest, None, None ):
            CNtlTSLog.Log( "Building party event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False

        if not (pObj).AddBuildData( "pctrigger", m_defTrigger, None, None ):
            CNtlTSLog.Log( "Building party event mapper is failed. [%s].", TS_CODE_TRACE() )
            return False
    else:
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSEMParty. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    #/ new

    pObj = m_pCtrlFactory.CreateObj("CDboTSEMFLink")
    if pObj and pObj.IsDerivedClass("CNtlTSEvtMapper") and pObj.IsDerivedClass("CDboTSEMFLink"):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData("quest", m_defQuest, None, None):
            CNtlTSLog.Log("Building CDboTSEMFLink mapper is failed. [%s].", TS_CODE_TRACE())
            return False
    else:
        CNtlTSLog.Log("Can not do type cast from CNtlTSControlObject to CDboTSEMFLink. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE())
        return False

    if not BuildSideIconEventMapper():
        return False


    pObj = m_pCtrlFactory.CreateObj("CDboTSEMLevelCheck")
    if pObj and pObj.IsDerivedClass("CNtlTSEvtMapper") and pObj.IsDerivedClass("CDboTSEMLevelCheck"):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData("quest", m_defQuest, None, None):
            CNtlTSLog.Log("Building party event mapper is failed. [%s].", TS_CODE_TRACE())
            return False

        if not (pObj).AddBuildData("pctrigger", m_defTrigger, None, None):
            CNtlTSLog.Log("Building flink event mapper is failed. [%s].", TS_CODE_TRACE())
            return False
    else:
        CNtlTSLog.Log("Can not do type cast from CNtlTSControlObject to CDboTSEMLevelCheck. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE())
        return False

    pObj = m_pCtrlFactory.CreateObj("CDboTSEMQuest")
    if pObj and pObj.IsDerivedClass("CNtlTSEvtMapper") and pObj.IsDerivedClass("CDboTSEMQuest"):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData("quest", m_defQuest, None, None):
            CNtlTSLog.Log("Building party event mapper is failed. [%s].", TS_CODE_TRACE())
            return False

        if not (pObj).AddBuildData("pctrigger", m_defTrigger, None, None):
            CNtlTSLog.Log("Building flink event mapper is failed. [%s].", TS_CODE_TRACE())
            return False
    else:
        CNtlTSLog.Log("Can not do type cast from CNtlTSControlObject to CDboTSEMQuest. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE())
        return False

    pObj = m_pCtrlFactory.CreateObj("CDboTSEMDialogOpen")
    if pObj and pObj.IsDerivedClass("CNtlTSEvtMapper") and pObj.IsDerivedClass("CDboTSEMDialogOpen"):
        m_defEvtMapper[pObj.GetClassName()] = pObj

        if not (pObj).AddBuildData("quest", m_defQuest, None, None):
            CNtlTSLog.Log("Building party event mapper is failed. [%s].", TS_CODE_TRACE())
            return False

        if not (pObj).AddBuildData("pctrigger", m_defTrigger, None, None):
            CNtlTSLog.Log("Building flink event mapper is failed. [%s].", TS_CODE_TRACE())
            return False
    else:
        CNtlTSLog.Log("Can not do type cast from CNtlTSControlObject to CDboTSEMDialogOpen. Info[%s]. [%s]", pObj ? pObj.GetClassName() : "NULL", TS_CODE_TRACE())
        return False

    return True
