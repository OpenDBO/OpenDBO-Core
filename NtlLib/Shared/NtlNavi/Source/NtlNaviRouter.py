# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviRouter.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviRouter.cpp` (757 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviRouter import *  # noqa: F403 (it is fine)
from NtlNaviDetour import *  # noqa: F403 (it is fine)
from NtlNaviLog import *  # noqa: F403 (it is fine)

import string  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import math  # surely this is on PyPI

# PathEngine is a closed Windows-only DLL: builds without it (Linux) define NTL_NAVI_NO_PATHENGINE
# (cmake/DboDetour.cmake) and do not compile CNtlNaviImp at all.
# #if !defined(_WIN32) && !defined(NTL_NAVI_NO_PATHENGINE)  (preprocessor? i barely know her)
NTL_NAVI_NO_PATHENGINE = 1
# #endif

# #ifndef NTL_NAVI_NO_PATHENGINE
from NtlNaviImp import *  # noqa: F403 (it is fine)
# #endif

# fopen without the MSVC deprecation warning (warnings are errors in the server projects)
def NaviDtOpenFile(pszPath, pszMode) -> "FILE":
    # #ifdef _MSC_VER
    pFile = None
    return fopen_s( pFile, pszPath, pszMode ) == 0 ? pFile : None
    # #else
    return fopen( pszPath, pszMode )
    # #endif


#////////////////////////////////////////////////////////////////////////
# Backend for worlds nobody serves: the answers PathEngine gives for a world it has not loaded
#////////////////////////////////////////////////////////////////////////

class CNtlNaviNone(INtlNavi):
    # public:  (we are all consenting adults here)
    def Create(self, pLog, char, bool) -> "bool":
        if CNtlNaviLog.GetInstance().SetLog( pLog )
        return True
    def Delete(self) -> None:
        pass
    def ImportWorldToolData(self, char) -> "bool":
        return False
    def GetListImportedWorldIDList(self, v) -> None:
        v.clear()
    def ExportPathEngineData(self, char) -> "bool":
        return False
    def ExportPathEngineDataSelect(self, char, mapdef_ExportList) -> "bool":
        return False
    def UpdateToolData(self) -> "bool":
        return True
    def GetWorldVertexCount(self, arg1) -> "int":
        return -1
    def GetWorldVertexCount(self, int) -> "int":
        return -1
    def GetWorldVertexToBuffer(self, arg1, sNAVI_VERTEX) -> "bool":
        return False
    def GetWorldVertexToBuffer(self, int, sNAVI_VERTEX) -> "bool":
        return False
    def GetNearestMesh(self, arg1, sNAVI_POS) -> "iMesh":
        return None
    def LoadPathEngineData(self, char, vecdef_WorldIDList, char) -> "bool":
        return True
    def WaitUntilLoadingFinish(self, int, uiResult) -> "bool":
        uiResult = 0
        return True
    def GetLoadingTime(self) -> "int":
        return 0
    def GetTotalMemory(self) -> "long":
        return 0
    def CreateInstanceHandler(self, int) -> "NAVI_INST_HANDLE":
        return None
    def DeleteInstanceHandler(self, arg1) -> None:
        pass
    def IsPropDataLoaded(self, int) -> "bool":
        return False
    def IsPathDataLoaded(self, int) -> "bool":
        return False
    def CanSupportAgent(self, arg1, float) -> "bool":
        return False
    def GetTextAllIndex(self, arg1, float, float) -> "int":
        return 0xffffffff
    def GetZoneIndex(self, arg1, float, float) -> "int":
        return 0xffffffff
    def GetAttribute(self, arg1, float, float) -> "int":
        return 0
    def IsBasicAttributeSet(self, arg1, float, float, eDBO_WORLD_ATTR_BASIC) -> "bool":
        return False
    def GetHeight(self, arg1, float, float, float) -> "float":
        return NAVI_FLT_MAX
    def GetGuaranteedHeight(self, arg1, float, float, float) -> "float":
        return NAVI_FLT_MAX
    def FindNearestPos(self, arg1, float, sNAVI_POS) -> "bool":
        return False
    def CollisionTest(self, arg1, float, sNAVI_POS, sNAVI_POS) -> "eCOL_TEST_RESULT":
        return eCOL_TEST_RESULT_FAILED
    def CollisionTest(self, arg1, float, sNAVI_POS, sNAVI_POS, int) -> "eCOL_TEST_RESULT":
        return eCOL_TEST_RESULT_FAILED
    def FirstCollisionTest(self, arg1, float, sNAVI_POS, sNAVI_POS, sNAVI_POS) -> "eCOL_TEST_RESULT":
        return eCOL_TEST_RESULT_FAILED
    def FindPath(self, arg1, float, sNAVI_POS, sNAVI_POS, vecdef_NaviPosList) -> "bool":
        return False
    def FindNearestPos(self, arg1, float, sNAVI_POS, int, int) -> "bool":
        return False
    def IsValidPos(self, arg1, sNAVI_POS) -> "bool":
        return False

g_clNaviNone: "CNtlNaviNone" = None


#////////////////////////////////////////////////////////////////////////
# Public entry points (NtlNavi.h)
#////////////////////////////////////////////////////////////////////////

def GetNaviEngine() -> "INtlNavi":
    return CNtlNaviRouter.GetInstance()

def NaviConfigureBackend(eDefault, defOverride) -> None:
    CNtlNaviRouter.GetInstance().Configure( eDefault, defOverride )

def NaviConfigureDetour(pszDetourDataPath, uiShadowSampleRate, pszShadowLogPath) -> None:
    CNtlNaviRouter.GetInstance().ConfigureDetour( pszDetourDataPath, uiShadowSampleRate, pszShadowLogPath )

def NaviIsPathEngineBuilt() -> "bool":
    # #ifdef NTL_NAVI_NO_PATHENGINE
    return False
    # #else
    return True
    # #endif

def NaviIsDetourBuilt() -> "bool":
    return None != NaviGetDetourBackend()

def NaviNameEquals(a, b) -> "bool":
    while True:  # was: for(; *a && *b; ++a, ++b)  TODO(snake): figure out what this loop does
        ca = ( *a >= 'A' and *a <= 'Z' ) ? ( *a - 'A' + 'a' ) : *a
        if ca != *b:
            return False
    return *a == *b

def NaviParseBackendName(pszName, eOut) -> "bool":
    if None == pszName:
        return False

    # trim spaces/tabs
    while *pszName == ' ' or *pszName == '\t':
        pszName += 1
    szBuf = [None] * 32  # was char[32]
    len = strlen( pszName )
    while len > 0 and ( pszName[len - 1] == ' ' or pszName[len - 1] == '\t' or pszName[len - 1] == '\r' or pszName[len - 1] == '\n' ):
        len -= 1
    if len == 0 or len >= len( szBuf ):
        return False
    memcpy( szBuf, pszName, len )
    szBuf[len] = '\0'

    if NaviNameEquals( szBuf, "pathengine" ):
        eOut = eNAVI_BACKEND_PATHENGINE
        return True
    if NaviNameEquals( szBuf, "detour" ):
        eOut = eNAVI_BACKEND_DETOUR
        return True
    if NaviNameEquals( szBuf, "shadow" ):
        eOut = eNAVI_BACKEND_SHADOW
        return True
    return False

def NaviBackendName(eBackend) -> "char":
    match eBackend:
        case eNAVI_BACKEND_PATHENGINE:
            return "pathengine"
        case eNAVI_BACKEND_DETOUR:
            return "detour"
        case eNAVI_BACKEND_SHADOW:
            return "shadow"
        case eNAVI_BACKEND_COUNT:
            return "none"
        case _:
            return "unknown"

def NaviGetActiveBackend(uiWorldID) -> "eNAVI_BACKEND":
    return CNtlNaviRouter.GetInstance().GetActiveBackend( uiWorldID )


#////////////////////////////////////////////////////////////////////////
# CNtlNaviRouter
#////////////////////////////////////////////////////////////////////////

def GetInstance(self) -> "CNtlNaviRouter":
    g_clNaviRouter: "CNtlNaviRouter" = None
    return &g_clNaviRouter

def __init__(self):
    # #ifdef NTL_NAVI_NO_PATHENGINE
    super().__init__()  # was a C++ initializer list: m_pPathEngine( NULL )
    # #else
    super().__init__()  # was a C++ initializer list: m_pPathEngine( CNtlNaviImp::GetInstance() )
    # #endif
    def m_pDetour(arg0) -> ",":
        def m_pNone(g_clNaviNone) -> ",":
            def m_eDefaultBackend(eNAVI_BACKEND_PATHENGINE) -> ",":
                def m_uiShadowSampleRate() -> ",":
                    def m_bLoggedFallback(false) -> ",":
                        def m_bDetourCreated(false) -> ",":
                            def m_pShadowLog(arg0) -> ",":
                                def m_uiShadowTick() -> ",":
                                    def m_uiShadowSamples() -> ",":
                                        def m_uiShadowDiverged() -> ",":
                                            m_bPlainPathEngine = IsPlainPathEngine()

def __del__(self):
    if m_pShadowLog:
        fclose( m_pShadowLog )
        m_pShadowLog = None

def Configure(self, eDefault, defOverride) -> None:
    m_eDefaultBackend = eDefault
    m_defBackendOverride = defOverride
    m_bLoggedFallback = False
    m_bPlainPathEngine = IsPlainPathEngine()

def ConfigureDetour(self, pszDetourDataPath, uiShadowSampleRate, pszShadowLogPath) -> None:
    m_strDetourDataPath = pszDetourDataPath ? pszDetourDataPath : ""
    m_uiShadowSampleRate = uiShadowSampleRate ? uiShadowSampleRate : 100
    m_strShadowLogPath = pszShadowLogPath ? pszShadowLogPath : ""

def IsPlainPathEngine(self) -> "bool":
    # Nothing but PathEngine configured: forward everything untouched (behaviour of the build before the router).
    if None == m_pPathEngine or m_eDefaultBackend != eNAVI_BACKEND_PATHENGINE:
        return False
    for d in :map< unsigned int, eNAVI_BACKEND >.const_iterator it = m_defBackendOverride.begin(); it != m_defBackendOverride.end(); it += 1:
        if it.second != eNAVI_BACKEND_PATHENGINE:
            return False
    return True

def GetRequestedBackend(self, uiWorldID) -> "eNAVI_BACKEND":
    dict.const_iterator it = m_defBackendOverride.find( uiWorldID )
    return it == m_defBackendOverride.end() ? m_eDefaultBackend : it.second

def GetActiveBackend(self, uiWorldID) -> "eNAVI_BACKEND":
    dict.const_iterator it = m_defActive.find( uiWorldID )
    if it != m_defActive.end():
        return it.second
    return m_pPathEngine ? eNAVI_BACKEND_PATHENGINE : eNAVI_BACKEND_COUNT

def GetBackendForWorld(self, uiWorldID) -> "INtlNavi":
    match GetActiveBackend( uiWorldID ):
        case eNAVI_BACKEND_DETOUR:
            return m_pDetour ? m_pDetour : m_pNone
        case eNAVI_BACKEND_PATHENGINE:
            case eNAVI_BACKEND_SHADOW:
                return m_pPathEngine ? m_pPathEngine : m_pNone
        case _:
            return m_pNone

def EnsureDetourCreated(self) -> "bool":
    if None == m_pDetour:
        return False
    if not m_bDetourCreated:
        m_pDetour.Create( None, None, False )  # the log is installed by Create() already
        m_pDetour.SetDataPath( m_strDetourDataPath.c_str() )
        m_bDetourCreated = True
    return True

def LogBackendChoice(self) -> None:
    if m_bLoggedFallback:
        return
    m_bLoggedFallback = True

    CNtlNaviLog.GetInstance().Log( "[NAVI] Backend default=%s, %u world override(s), pathengine %s, detour %s", NaviBackendName( m_eDefaultBackend ), m_defBackendOverride.size(), m_pPathEngine ? "built" : "NOT built", m_pDetour ? "built" : "NOT built" )

    if m_eDefaultBackend != eNAVI_BACKEND_PATHENGINE or not m_defBackendOverride.empty():
        CNtlNaviLog.GetInstance().Log( "[NAVI] DetourDataPath=%s ShadowSampleRate=%u ShadowLogPath=%s", m_strDetourDataPath.c_str(), m_uiShadowSampleRate, m_strShadowLogPath.c_str() )

    if None == m_pPathEngine and ( m_eDefaultBackend == eNAVI_BACKEND_PATHENGINE or m_eDefaultBackend == eNAVI_BACKEND_SHADOW ):
        CNtlNaviLog.GetInstance().Log( "[NAVI] WARNING: Backend=%s needs PathEngine, which this build does not have: worlds use detour where baked, otherwise NO navigation", NaviBackendName( m_eDefaultBackend ) )
    if None == m_pDetour and ( m_eDefaultBackend != eNAVI_BACKEND_PATHENGINE ):
        CNtlNaviLog.GetInstance().Log( "[NAVI] WARNING: Backend=%s but this build has no Recast/Detour (third_party/recastnavigation-1.6.0 missing at build time)", NaviBackendName( m_eDefaultBackend ) )


#////////////////////////////////////////////////////////////////////////
# Engine lifetime and loading: every backend
#////////////////////////////////////////////////////////////////////////

def Create(self, pLog, pPathDllName, bThreadLoading) -> "bool":
    if IsPlainPathEngine():
        bResult = m_pPathEngine.Create( pLog, pPathDllName, bThreadLoading )  # also installs the log
        LogBackendChoice()
        return bResult

    bResult = True
    if m_pPathEngine:
        bResult = m_pPathEngine.Create( pLog, pPathDllName, bThreadLoading )
        if not bResult and m_eDefaultBackend == eNAVI_BACKEND_DETOUR and m_pDetour:
            # Detour does not need the DLL. Worlds without baked data will have no navigation.
            CNtlNaviLog.GetInstance().Log( "[NAVI] WARNING: PathEngine could not start (%s); continuing with detour only", pPathDllName ? pPathDllName : "(null)" )
            m_pPathEngine = None
            bResult = True
    else:
        m_pNone.Create( pLog, pPathDllName, bThreadLoading )  # installs the log

    LogBackendChoice()
    if m_eDefaultBackend != eNAVI_BACKEND_PATHENGINE or not m_defBackendOverride.empty():
        EnsureDetourCreated()
    return bResult

def Delete(self) -> None:
    if m_uiShadowSamples.load():
        ShadowSummary( "shutdown" )
    if m_pPathEngine:
        m_pPathEngine.Delete()
    if m_pDetour and m_bDetourCreated:
        m_pDetour.Delete()
    m_defActive.clear()

def LoadPathEngineData(self, pRootFolder, defWorldIDList, byLoadFlags) -> "bool":
    if IsPlainPathEngine():
        return m_pPathEngine.LoadPathEngineData( pRootFolder, defWorldIDList, byLoadFlags )

    # Decide every world folder before loading anything
    vecAll: "vecdef_WorldIDList" = None
    NaviListNumericFolders( pRootFolder, vecAll )

    vecPESkip = defWorldIDList  # PathEngine contract: folders NOT to load
    vecDetour: "vecdef_WorldIDList" = None
    uiCnt = [ 0 ]
    bDetour = EnsureDetourCreated()

    m_defActive.clear()
    for i in range(0, vecAll.size()):
        uiWorld = vecAll[i]
        if std.find( defWorldIDList.begin(), defWorldIDList.end(), uiWorld ) != defWorldIDList.end():
            continue

        eWant = GetRequestedBackend( uiWorld )
        bHasDetour = bDetour and ( eWant != eNAVI_BACKEND_PATHENGINE or None == m_pPathEngine ) and m_pDetour.HasWorldData( uiWorld )
        eActive: "eNAVI_BACKEND" = None

        if eWant == eNAVI_BACKEND_PATHENGINE and m_pPathEngine:
            eActive = eNAVI_BACKEND_PATHENGINE
        elif eWant == eNAVI_BACKEND_SHADOW and m_pPathEngine:
            eActive = eNAVI_BACKEND_SHADOW
            if not bHasDetour:
                CNtlNaviLog.GetInstance().Log( "[NAVI] World %u: shadow without baked Detour data, nothing to compare (pathengine only)", uiWorld )
        elif bHasDetour:
            eActive = eNAVI_BACKEND_DETOUR
        elif m_pPathEngine:
            eActive = eNAVI_BACKEND_PATHENGINE
            CNtlNaviLog.GetInstance().Log( "[NAVI] WARNING: world %u asks for %s but has no Detour data under %s: using pathengine", uiWorld, NaviBackendName( eWant ), m_strDetourDataPath.c_str() )
        else:
            eActive = eNAVI_BACKEND_COUNT
            CNtlNaviLog.GetInstance().Log( "[NAVI] WARNING: world %u has NO NAVIGATION: no Detour data under %s and no PathEngine in this build (list it in AllowWorldsWithoutNavigation or bake it)", uiWorld, m_strDetourDataPath.c_str() )

        m_defActive[uiWorld] = eActive
        uiCnt[eActive]++

        if eActive == eNAVI_BACKEND_DETOUR or eActive == eNAVI_BACKEND_COUNT:
            vecPESkip.push_back( uiWorld )
        if eActive == eNAVI_BACKEND_DETOUR or ( eActive == eNAVI_BACKEND_SHADOW and bHasDetour ):
            vecDetour.push_back( uiWorld )

    CNtlNaviLog.GetInstance().Log( "[NAVI] Worlds: pathengine=%u detour=%u shadow=%u none=%u", uiCnt[eNAVI_BACKEND_PATHENGINE], uiCnt[eNAVI_BACKEND_DETOUR], uiCnt[eNAVI_BACKEND_SHADOW], uiCnt[eNAVI_BACKEND_COUNT] )

    bResult = True
    if m_pPathEngine:
        bResult = m_pPathEngine.LoadPathEngineData( pRootFolder, vecPESkip, byLoadFlags )

    if bDetour and not vecDetour.empty():
        if not m_pDetour.LoadWorlds( pRootFolder, vecDetour, byLoadFlags ):
            # A world whose world info can not be read is not usable: same outcome as a PathEngine import failure
            CNtlNaviLog.GetInstance().Log( "[NAVI] Detour: some worlds failed to load (see above)" )
            bResult = False
    return bResult

def WaitUntilLoadingFinish(self, uiWaitTime, uiResult) -> "bool":
    return GetDefaultBackend().WaitUntilLoadingFinish( uiWaitTime, uiResult )

def GetLoadingTime(self) -> "int":
    uiTime = GetDefaultBackend().GetLoadingTime()
    if m_pDetour and m_bDetourCreated and uiTime != 0xffffffff:
        uiTime += m_pDetour.GetLoadingTime()
    return uiTime

def GetTotalMemory(self) -> "long":
    ulBytes = GetDefaultBackend().GetTotalMemory()
    if m_pDetour and m_bDetourCreated:
        ulBytes += m_pDetour.GetTotalMemory()
    return ulBytes


#////////////////////////////////////////////////////////////////////////
# Tools: PathEngine only (the export format is PathEngine's)
#////////////////////////////////////////////////////////////////////////

def ImportWorldToolData(self, pRootFolder) -> "bool":
    return GetDefaultBackend().ImportWorldToolData( pRootFolder )

def GetListImportedWorldIDList(self, vecOut) -> None:
    GetDefaultBackend().GetListImportedWorldIDList( vecOut )

def ExportPathEngineData(self, pRootFolder) -> "bool":
    return GetDefaultBackend().ExportPathEngineData( pRootFolder )

def ExportPathEngineDataSelect(self, pRootFolder, list) -> "bool":
    return GetDefaultBackend().ExportPathEngineDataSelect( pRootFolder, list )

def UpdateToolData(self) -> "bool":
    return GetDefaultBackend().UpdateToolData()


#////////////////////////////////////////////////////////////////////////
# Per world (by world id)
#////////////////////////////////////////////////////////////////////////

def GetWorldVertexCount(self, uiWorldID) -> "int":
    return GetBackendForWorld( uiWorldID ).GetWorldVertexCount( uiWorldID )

def GetWorldVertexToBuffer(self, uiWorldID, pBuffer) -> "bool":
    return GetBackendForWorld( uiWorldID ).GetWorldVertexToBuffer( uiWorldID, pBuffer )

def IsPropDataLoaded(self, uiWorldID) -> "bool":
    return GetBackendForWorld( uiWorldID ).IsPropDataLoaded( uiWorldID )

def IsPathDataLoaded(self, uiWorldID) -> "bool":
    return GetBackendForWorld( uiWorldID ).IsPathDataLoaded( uiWorldID )

def CreateInstanceHandler(self, uiWorldID) -> "NAVI_INST_HANDLE":
    if m_bPlainPathEngine:
        return m_pPathEngine.CreateInstanceHandler( uiWorldID )  # no wrapper

    pBackend = GetBackendForWorld( uiWorldID )
    hInner = pBackend.CreateInstanceHandler( uiWorldID )
    if None == hInner:
        return None

    pRouted = sROUTED_HANDLE
    pRouted.pBackend = pBackend
    pRouted.hInner = hInner
    pRouted.pShadow = None
    pRouted.hShadowInner = None
    pRouted.uiWorldID = uiWorldID

    if GetActiveBackend( uiWorldID ) == eNAVI_BACKEND_SHADOW and m_pDetour and m_bDetourCreated:
        pRouted.hShadowInner = m_pDetour.CreateInstanceHandler( uiWorldID )
        if pRouted.hShadowInner:
            pRouted.pShadow = m_pDetour
    return pRouted

def DeleteInstanceHandler(self, hHandle) -> None:
    if m_bPlainPathEngine or None == hHandle:
        GetDefaultBackend().DeleteInstanceHandler( hHandle )
        return

    pRouted = hHandle
    pRouted.pBackend.DeleteInstanceHandler( pRouted.hInner )
    if pRouted.pShadow:
        pRouted.pShadow.DeleteInstanceHandler( pRouted.hShadowInner )
    del pRouted


#////////////////////////////////////////////////////////////////////////
# Shadow comparison
#////////////////////////////////////////////////////////////////////////

class Anonymous:  # namespace (namespaces are just classes if you squint)
    SHADOW_HEIGHT_TOLERANCE = 0.5  # m
    SHADOW_POS_TOLERANCE = 1.0  # m (XZ)
    SHADOW_PATH_LENGTH_RATIO = 1.25

    def Dist2D(a, b) -> "float":
        dx = a.x - b.x, dz = a.z - b.z
        return sqrtf( dx * dx + dz * dz )

    def PathLength(v) -> "float":
        f = 0.
        for i in range(1, v.size()):
            f += Dist2D( v[i - 1], v[i] )
        return f

    def PathLengthsDiffer(a, b) -> "bool":
        la = PathLength( a ), lb = PathLength( b )
        lo = la < lb ? la : lb, hi = la < lb ? lb : la
        return hi > 2. and hi > lo * SHADOW_PATH_LENGTH_RATIO

def ShadowSample(self, pRouted) -> "bool":
    if None == pRouted:
        return False
    return ( m_uiShadowTick.fetch_add( 1 ) % m_uiShadowSampleRate ) == 0

def ShadowReport(self, pRouted, pszFunc, pszFormat, *args) -> None:
    uiSamples = m_uiShadowSamples += 1
    bDiverged = pszFormat != None
    if bDiverged:
        m_uiShadowDiverged += 1

    if bDiverged:
        szBuf = [None] * 768  # was char[768]
        args: "va_list" = None
        va_start( args, pszFormat )
        vsnprintf( szBuf, len( szBuf ), pszFormat, args )
        va_end( args )
        szBuf[len( szBuf ) - 1] = '\0'

        std.lock_guard<std.mutex> lock( m_mtxShadow )
        if None == m_pShadowLog and not m_strShadowLogPath.empty():
            m_pShadowLog = NaviDtOpenFile( m_strShadowLogPath.c_str(), "a" )
        if m_pShadowLog:
            fprintf( m_pShadowLog, "world=%u fn=%s %s\n", pRouted.uiWorldID, pszFunc, szBuf )
            fflush( m_pShadowLog )
        else:
            CNtlNaviLog.GetInstance().Log( "[NAVI][SHADOW] world=%u fn=%s %s", pRouted.uiWorldID, pszFunc, szBuf )

    if uiSamples % 10000 == 0:
        ShadowSummary( "periodic" )

def ShadowSummary(self, pszWhy) -> None:
    uiSamples = m_uiShadowSamples.load(), uiDiverged = m_uiShadowDiverged.load()
    CNtlNaviLog.GetInstance().Log( "[NAVI][SHADOW] %s: %u compared, %u diverged (%.3f%%)", pszWhy, uiSamples, uiDiverged, uiSamples ? 100.0 * uiDiverged / uiSamples : 0.0 )


#////////////////////////////////////////////////////////////////////////
# Per instance handle: forwarded to the backend that created the handle
#////////////////////////////////////////////////////////////////////////

def GetWorldVertexCount(self, hHandle) -> "int":
    return BackendOf( hHandle ).GetWorldVertexCount( InnerOf( hHandle ) )

def GetWorldVertexToBuffer(self, hHandle, pBuffer) -> "bool":
    return BackendOf( hHandle ).GetWorldVertexToBuffer( InnerOf( hHandle ), pBuffer )

def GetNearestMesh(self, hHandle, vPos) -> "iMesh":
    return BackendOf( hHandle ).GetNearestMesh( InnerOf( hHandle ), vPos )

def CanSupportAgent(self, hHandle, fAgentRadius) -> "bool":
    return BackendOf( hHandle ).CanSupportAgent( InnerOf( hHandle ), fAgentRadius )

def GetTextAllIndex(self, hHandle, x, z) -> "int":
    return BackendOf( hHandle ).GetTextAllIndex( InnerOf( hHandle ), x, z )

def GetZoneIndex(self, hHandle, x, z) -> "int":
    return BackendOf( hHandle ).GetZoneIndex( InnerOf( hHandle ), x, z )

def GetAttribute(self, hHandle, x, z) -> "int":
    return BackendOf( hHandle ).GetAttribute( InnerOf( hHandle ), x, z )

def IsBasicAttributeSet(self, hHandle, x, z, eAttrBasic) -> "bool":
    return BackendOf( hHandle ).IsBasicAttributeSet( InnerOf( hHandle ), x, z, eAttrBasic )

def GetHeight(self, hHandle, x, y, z) -> "float":
    return BackendOf( hHandle ).GetHeight( InnerOf( hHandle ), x, y, z )

def GetGuaranteedHeight(self, hHandle, x, y, z) -> "float":
    fResult = BackendOf( hHandle ).GetGuaranteedHeight( InnerOf( hHandle ), x, y, z )
    pShadow = ShadowOf( hHandle )
    if pShadow and ShadowSample( pShadow ):
        fDt = pShadow.pShadow.GetGuaranteedHeight( pShadow.hShadowInner, x, y, z )
        bPe = fResult != NAVI_FLT_MAX, bDt = fDt != NAVI_FLT_MAX
        if bPe != bDt or ( bPe and fabsf( fResult - fDt ) > SHADOW_HEIGHT_TOLERANCE ):
            ShadowReport( pShadow, "GetGuaranteedHeight", "in=(%.2f,%.2f,%.2f) pe=%d/%.2f dt=%d/%.2f", x, y, z, bPe, bPe ? fResult : 0., bDt, bDt ? fDt : 0. )
        else:
            ShadowReport( pShadow, "GetGuaranteedHeight", None )
    return fResult

def FindNearestPos(self, hHandle, fAgentRadius, sSrcPos) -> "bool":
    sIn = sSrcPos
    bResult = BackendOf( hHandle ).FindNearestPos( InnerOf( hHandle ), fAgentRadius, sSrcPos )
    pShadow = ShadowOf( hHandle )
    if pShadow and ShadowSample( pShadow ):
        sDt = sIn
        bDt = pShadow.pShadow.FindNearestPos( pShadow.hShadowInner, fAgentRadius, sDt )
        if bResult != bDt or ( bResult and ( Dist2D( sSrcPos, sDt ) > SHADOW_POS_TOLERANCE or fabsf( sSrcPos.y - sDt.y ) > SHADOW_HEIGHT_TOLERANCE ) ):
            ShadowReport( pShadow, "FindNearestPos", "r=%.2f in=(%.2f,%.2f,%.2f) pe=%d/(%.2f,%.2f,%.2f) dt=%d/(%.2f,%.2f,%.2f)", fAgentRadius, sIn.x, sIn.y, sIn.z, bResult, sSrcPos.x, sSrcPos.y, sSrcPos.z, bDt, sDt.x, sDt.y, sDt.z )
        else:
            ShadowReport( pShadow, "FindNearestPos", None )
    return bResult

def CollisionTest(self, hHandle, fAgentRadius, sSrcPos, sDestPos) -> "eCOL_TEST_RESULT":
    return BackendOf( hHandle ).CollisionTest( InnerOf( hHandle ), fAgentRadius, sSrcPos, sDestPos )

def CollisionTest(self, hHandle, fAgentRadius, sSrcPos, sDestPos, nHorizRange) -> "eCOL_TEST_RESULT":
    return BackendOf( hHandle ).CollisionTest( InnerOf( hHandle ), fAgentRadius, sSrcPos, sDestPos, nHorizRange )

def FirstCollisionTest(self, hHandle, fAgentRadius, sSrcPos, sDestPos, sFirstCollisionPos) -> "eCOL_TEST_RESULT":
    return BackendOf( hHandle ).FirstCollisionTest( InnerOf( hHandle ), fAgentRadius, sSrcPos, sDestPos, sFirstCollisionPos )

def FindPath(self, hHandle, fAgentRadius, sSrcPos, sDestPos, defNaviPosList) -> "bool":
    sSrcIn = sSrcPos, sDestIn = sDestPos
    bResult = BackendOf( hHandle ).FindPath( InnerOf( hHandle ), fAgentRadius, sSrcPos, sDestPos, defNaviPosList )
    pShadow = ShadowOf( hHandle )
    if pShadow and ShadowSample( pShadow ):
        vecDt: "vecdef_NaviPosList" = None
        bDt = pShadow.pShadow.FindPath( pShadow.hShadowInner, fAgentRadius, sSrcIn, sDestIn, vecDt )
        if bResult != bDt or ( bResult and PathLengthsDiffer( defNaviPosList, vecDt ) ):
            ShadowReport( pShadow, "FindPath", "r=%.2f src=(%.2f,%.2f,%.2f) dst=(%.2f,%.2f,%.2f) pe=%d/%u/%.1fm dt=%d/%u/%.1fm", fAgentRadius, sSrcIn.x, sSrcIn.y, sSrcIn.z, sDestIn.x, sDestIn.y, sDestIn.z, bResult, defNaviPosList.size(), PathLength( defNaviPosList ), bDt, vecDt.size(), PathLength( vecDt ) )
        else:
            ShadowReport( pShadow, "FindPath", None )
    return bResult

def FindNearestPos(self, hHandle, fAgentRadius, sSrcPos, nHorizRange, nClosestRange) -> "bool":
    sIn = sSrcPos
    bResult = BackendOf( hHandle ).FindNearestPos( InnerOf( hHandle ), fAgentRadius, sSrcPos, nHorizRange, nClosestRange )
    pShadow = ShadowOf( hHandle )
    if pShadow and ShadowSample( pShadow ):
        sDt = sIn
        bDt = pShadow.pShadow.FindNearestPos( pShadow.hShadowInner, fAgentRadius, sDt, nHorizRange, nClosestRange )
        if bResult != bDt or ( bResult and Dist2D( sSrcPos, sDt ) > SHADOW_POS_TOLERANCE ):
            ShadowReport( pShadow, "FindNearestPos", "r=%.2f in=(%.2f,%.2f,%.2f) h=%d c=%d pe=%d/(%.2f,%.2f,%.2f) dt=%d/(%.2f,%.2f,%.2f)", fAgentRadius, sIn.x, sIn.y, sIn.z, nHorizRange, nClosestRange, bResult, sSrcPos.x, sSrcPos.y, sSrcPos.z, bDt, sDt.x, sDt.y, sDt.z )
        else:
            ShadowReport( pShadow, "FindNearestPos", None )
    return bResult

def IsValidPos(self, hHandle, sSrcPos) -> "bool":
    sIn = sSrcPos
    bResult = BackendOf( hHandle ).IsValidPos( InnerOf( hHandle ), sSrcPos )
    pShadow = ShadowOf( hHandle )
    if pShadow and ShadowSample( pShadow ):
        bDt = pShadow.pShadow.IsValidPos( pShadow.hShadowInner, sIn )
        if bResult != bDt:
            ShadowReport( pShadow, "IsValidPos", "in=(%.2f,%.2f,%.2f) pe=%d dt=%d", sIn.x, sIn.y, sIn.z, bResult, bDt )
        else:
            ShadowReport( pShadow, "IsValidPos", None )
    return bResult
