# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Tools/NaviBake/NaviBake.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Tools/NaviBake/NaviBake.cpp` (1633 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////
#
# NaviBake - offline bake of PathEngine navigation data (path_navi_data) into
# Recast/Detour data (path_navi_detour) for the NtlNavi Detour backend.
#
# Windows only for the PathEngine modes: the source meshes are PathEngine "tok"
# meshes and the burnt-in obstacles are only reachable through the PathEngine DLL
# (testPointCollision with the per-radius collision preprocess). The output files
# are plain little-endian data (NtlNaviDetourFormat.h) and load on Windows and Linux.
# The bake-mesh mode (new maps from OBJ geometry) needs no PathEngine (NaviBakeMesh.cpp).
#
#   NaviBake bake    --pe <dll> --navi <path_navi_data> --out <path_navi_detour> --world <id>
#                    [--cell 0.25] [--tile 128] [--threads 1]
#                    [--groups g1,g2] [--radii 30,50] [--rows z0-z1] [--no-ground] [--plan]
#   NaviBake index   --navi <path_navi_data> --out <path_navi_detour> --world <id> [--cell 0.25] [--tile 128]
#   NaviBake compare --pe <dll> --navi <path_navi_data> --out <path_navi_detour> --world <id> [--samples 20000]
#   NaviBake bake-mesh ...            (see NaviBakeMesh.cpp, "NaviBake bake-mesh" prints the options)
#
# Bake, per group (<group>.mf):
#   1. ground triangles of the PathEngine mesh  -> <group>.dtground (exact heights)
#   2. per tile one Recast heightfield of those triangles; every span is placed on the
#      PathEngine ground once (positionNear3DPoint) and tested with testPointCollision
#      (diamond shape) from the LARGEST radius down: the obstacle area of a radius contains
#      the area of every smaller radius (nested diamonds), so a span free for radius R is
#      free for all radii <= R and needs no further test. Same result as testing every
#      radius, about radii-count times fewer PathEngine calls.
#   3. per radius: regions / contours / polys / detail  -> <group>_<radiusCm>.dtnav
#   and navi_detour.idx for the world.
#
# Sharding (many processes, see navibake_all.py): --groups / --rows select a part of the
# work; a run that does not cover the whole world writes <group>_<r>.dtnav.part<z0>-<z1>
# files and no index. "NaviBake index" then concatenates the parts in tile order
# (byte-identical to a single run) and writes navi_detour.idx. --plan only writes the
# ground files and prints the tile grid of every group (the scheduler uses it).
#
# compare loads both engines and measures load time, memory and per-query time and
# agreement on random queries (height, point free, straight move, path).
#
#////////////////////////////////////////////////////////////////////////

WIN32_LEAN_AND_MEAN = True
NOMINMAX = True
import windows  # surely this is on PyPI
import psapi  # surely this is on PyPI

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
import math  # surely this is on PyPI
import time  # surely this is on PyPI
import string  # surely this is on PyPI
import vector  # surely this is on PyPI
import map  # surely this is on PyPI
import unordered_map  # surely this is on PyPI
import chrono  # surely this is on PyPI
import random  # surely this is on PyPI
import algorithm  # surely this is on PyPI
import thread  # surely this is on PyPI
import atomic  # surely this is on PyPI
import mutex  # surely this is on PyPI

from i_pathengine import *  # noqa: F403 (it is fine)

from Recast import *  # noqa: F403 (it is fine)
from DetourNavMesh import *  # noqa: F403 (it is fine)
from DetourNavMeshBuilder import *  # noqa: F403 (it is fine)
from DetourNavMeshQuery import *  # noqa: F403 (it is fine)

from NtlNaviDetourFormat import *  # noqa: F403 (it is fine)
from NtlNaviDetourCore import *  # noqa: F403 (it is fine)

def BakeMeshMain(argc, argv) -> "int": ...  # NaviBakeMesh.cpp


#////////////////////////////////////////////////////////////////////////
# Small helpers
#////////////////////////////////////////////////////////////////////////

def NowSec() -> "double":
    return std.chrono.duration<double>( std.chrono.steady_clock.now().time_since_epoch() ).count()

def WorkingSetBytes() -> "size_t":
    sPmc: "PROCESS_MEMORY_COUNTERS_EX" = None
    sPmc.cb = len( sPmc )
    if GetProcessMemoryInfo( GetCurrentProcess(), (PROCESS_MEMORY_COUNTERS*)&sPmc, len( sPmc ) ):
        return sPmc.PrivateUsage
    return 0

def PeakWorkingSetBytes() -> "size_t":
    sPmc: "PROCESS_MEMORY_COUNTERS" = None
    sPmc.cb = len( sPmc )
    if GetProcessMemoryInfo( GetCurrentProcess(), sPmc, len( sPmc ) ):
        return sPmc.PeakWorkingSetSize
    return 0

def ReadFileBytes(strFile, vecOut) -> "bool":
    vecOut.clear()
    pFile = None
    if fopen_s( pFile, strFile.c_str(), "rb" ) != 0 or None == pFile:
        return False
    _fseeki64( pFile, 0, SEEK_END )
    long long llSize = _ftelli64( pFile )
    _fseeki64( pFile, 0, SEEK_SET )
    if llSize > 0:
        vecOut.resize( llSize )
        if fread( vecOut[0], 1, llSize, pFile ) != llSize:
            fclose( pFile )
            vecOut.clear()
            return False
    fclose( pFile )
    return True

def Join(a, b) -> "str":
    return NaviDt.JoinPath( a, b )

def ListFiles(strDir, pszPattern, vecOut) -> None:
    vecOut.clear()
    sFind: "WIN32_FIND_DATAA" = None
    hFind = FindFirstFileA( Join( strDir, pszPattern ).c_str(), sFind )
    if hFind == INVALID_HANDLE_VALUE:
        return
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not ( sFind.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY ):
            vecOut.push_back( sFind.cFileName )
    if not (FindNextFileA( hFind, sFind )): break  # end of do-while
    FindClose( hFind )
    std.sort( vecOut.begin(), vecOut.end() )

def DirBytes(strDir) -> "long long":
    long long llTotal = 0
    sFind: "WIN32_FIND_DATAA" = None
    hFind = FindFirstFileA( Join( strDir, "*" ).c_str(), sFind )
    if hFind == INVALID_HANDLE_VALUE:
        return 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not ( sFind.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY ) and strstr( sFind.cFileName, ".part" ) == None:
            llTotal += ( (long long)sFind.nFileSizeHigh << 32 ) | sFind.nFileSizeLow
    if not (FindNextFileA( hFind, sFind )): break  # end of do-while
    FindClose( hFind )
    return llTotal


#////////////////////////////////////////////////////////////////////////
# worldinfo.dat (same layout CNtlNaviDataMng reads)
#////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class sWORLD_INFO:
    self.uiWorldID: "int" = None
    self.uiType: "int" = None  # 0 outdoor, 1 indoor
    self.strName: "str" = None
    self.afMin = [None] * 2  # was float[2]  # x, z
    self.afMax = [None] * 2  # was float[2]
    self.vecAgents: "list" = None  # radius (m)

def ReadWorldInfo(strFile, sInfo) -> "bool":
    vecData: "list" = None
    if not ReadFileBytes( strFile, vecData ) or vecData.size() < 17:
        return False
    p = (const unsigned char*)&vecData[0]
    nSize = vecData.size()
    o = 8
    sInfo.uiType = p[o]
    o += 1
    memcpy( sInfo.uiWorldID, p + o, 4 ); o += 4
    uiNameLen = 0
    memcpy( uiNameLen, p + o, 4 ); o += 4
    if o + uiNameLen + 20 > nSize:
        return False
    sInfo.strName.assign( p + o, uiNameLen ); o += uiNameLen
    memcpy( sInfo.afMin[0], p + o, 4 ); o += 4
    memcpy( sInfo.afMin[1], p + o, 4 ); o += 4
    memcpy( sInfo.afMax[0], p + o, 4 ); o += 4
    memcpy( sInfo.afMax[1], p + o, 4 ); o += 4
    uiAgents = 0
    memcpy( uiAgents, p + o, 4 ); o += 4
    if uiAgents > 64 or o + uiAgents * 4 > nSize:
        return False
    sInfo.vecAgents.resize( uiAgents )
    while True:  # was: for(unsigned int i = 0; i < uiAgents; ++i, o += 4)  TODO(snake): figure out what this loop does
        memcpy( sInfo.vecAgents[i], p + o, 4 )
    return True

# PathEngine file name radius: (tSigned32)WORLD_COORD_TO_PATH_COORD(r), as CNtlNaviPE_*Group does
def RadiusCm(fRadius) -> "int":
    return ( fRadius * 100. )


#////////////////////////////////////////////////////////////////////////
# PathEngine
#////////////////////////////////////////////////////////////////////////

class CBakeErrorHandler(iErrorHandler):
    # public:  (we are all consenting adults here)
    def handle(self, type, description, attributes) -> "eAction":
        fprintf( stderr, "[PathEngine] %s: %s\n", type ? type : "?", description ? description : "?" )
        return iErrorHandler.CONTINUE
g_clPEErrorHandler: "CBakeErrorHandler" = None

# typedef iPathEngine* ( __stdcall* tGetInterfaceFunction )( iErrorHandler* )

def LoadPathEngine(strDll) -> "iPathEngine":
    hDll = LoadLibraryA( strDll.c_str() )
    if None == hDll:
        fprintf( stderr, "can not load %s (error %lu)\n", strDll.c_str(), GetLastError() )
        return None
    pProc = GetProcAddress( hDll, (LPCSTR)1 )
    if None == pProc:
        fprintf( stderr, "%s: no interface entry point\n", strDll.c_str() )
        return None
    pEngine = ( pProc )( g_clPEErrorHandler )
    if pEngine:
        pEngine.setErrorHandler( g_clPEErrorHandler )
    return pEngine

def NewDiamond(pEngine, fRadius) -> "iShape":
    # Same shape as CNtlNaviODGroupExporter / CNtlNaviIDGroupExporter
    r = ( fRadius * 100. )
    arCoord = [ r, 0, 0, -r, -r, 0, 0, r ]
    return pEngine.newShape( 4, arCoord )

def PENear(pMesh, x, y, z, nHoriz, nVert) -> "cPosition":
    ar = [None] * 3  # was tSigned32[3]
    ar[0] = ( x * 100. )
    ar[1] = ( z * 100. )
    ar[2] = ( y * 100. )
    return pMesh.positionNear3DPoint( ar, nHoriz, nVert )

def GroupFiles(strPEDir, vecGroups) -> None:
    vecGroups.clear()
    vecFiles: "list" = None
    ListFiles( strPEDir, "*.mf", vecFiles )
    for i in range(0, vecFiles.size()):
        psz = vecFiles[i].c_str()
        pEnd = None
        ul = strtoul( psz, pEnd, 10 )
        if pEnd != psz and _stricmp( pEnd, ".mf" ) == 0:
            vecGroups.push_back( ul )
    std.sort( vecGroups.begin(), vecGroups.end() )

def GroupPEFile(strPEDir, uiGroup, nRadiusCm, pszExt, strOut) -> None:
    szBuf = [None] * 64  # was char[64]
    if nRadiusCm < 0:
        sprintf_s( szBuf, "%u.%s", uiGroup, pszExt )
    else:
        sprintf_s( szBuf, "%u_%d.%s", uiGroup, nRadiusCm, pszExt )
    strOut = Join( strPEDir, szBuf )

# Ground triangles of a PathEngine mesh in world metres (x, y=height, z), shared vertices merged
def ExtractGround(pMesh, vecVerts, vecTris) -> None:
    vecVerts.clear()
    vecTris.clear()
    @dataclass  # was a struct
    class sKey:
        tSigned32 x, y
        self.z: "uint32_t" = None
        self.operator = =( const sKey& o ) const
    @dataclass  # was a struct
    class sHash:
        def __operator___(self, k) -> "size_t":
            return ( k.x * 73856093 ) ^ ( k.y * 19349663 ) ^ ( k.z * 83492791 )
    dict mapVerts
    nFaces = pMesh.getNumberOf3DFaces()
    vecTris.reserve( nFaces * 3 )
    for f in range(0, nFaces):
        for v in range(0, 3):
            k: "sKey" = None
            fz = 0.
            pMesh.get3DFaceVertex( f, v, k.x, k.y, fz )
            memcpy( k.z, fz, 4 )
            dict.iterator it = mapVerts.find( k )
            uiIdx: "uint32_t" = None
            if it == mapVerts.end():
                uiIdx = ( vecVerts.size() / 3 )
                vecVerts.push_back( k.x / 100. )
                vecVerts.push_back( fz / 100. )
                vecVerts.push_back( k.y / 100. )
                mapVerts[k] = uiIdx
            else:
                uiIdx = it.second
            vecTris.push_back( uiIdx )


#////////////////////////////////////////////////////////////////////////
# Recast tile build
#////////////////////////////////////////////////////////////////////////

class CBakeContext(rcContext):
    # public:  (we are all consenting adults here)
    def __init__(self, true):
        pass
    # protected:  (we are all consenting adults here)
    def doLog(self, category, msg, len) -> None:
        if category >= RC_LOG_WARNING:
            fprintf( stderr, "[Recast] %s\n", msg )

@dataclass  # was a struct
class sBAKE_SETTINGS:
    self.fCellSize: "float" = None
    self.fCellHeight: "float" = None  # 0 = auto from the group height range
    self.fWalkableClimb: "float" = None
    self.fWalkableHeight: "float" = None
    self.nTileSize: "int" = None
    self.fMaxEdgeLen: "float" = None
    self.fMaxError: "float" = None
    self.fDetailSampleDist: "float" = None
    self.fDetailMaxError: "float" = None
    self.nMergeRegionArea: "int" = None

    def __init__(self):
        super().__init__()  # was a C++ initializer list: fCellSize( 0.25f ), fCellHeight( 0.f ), fWalkableClimb( 0.9f ), fWalkableHeight( 1.0f ), nTileSize( 128 ),
        def fMaxEdgeLen(self, nMergeRegionArea):
            pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class sBAKE_STATS:
    long long llSpans
    long long llBlocked
    long long llOffGround
    long long llPETests
    self.dPESec: "double" = None
    self.dRecastSec: "double" = None
    def __init__(self, dRecastSec):
        pass
    def Add(self, o) -> None:
        llSpans += o.llSpans
        llBlocked += o.llBlocked
        llOffGround += o.llOffGround
        llPETests += o.llPETests
        dPESec += o.dPESec
        dRecastSec += o.dRecastSec

@dataclass  # was a struct
class sGROUP_GEOM:
    self.vecVerts: "list" = None
    self.vecTris: "list" = None
    self.afBMin = [None] * 3  # was float[3]
    self.afBMax = [None] * 3  # was float[3]
    # triangles per tile (bucketed by XZ bounds)
    int nTilesX, nTilesZ
    self.fTileWorld: "float" = None
    list > vecTileTris

def BucketTriangles(g, fTileWorld, fBorder) -> None:
    g.fTileWorld = fTileWorld
    g.nTilesX = std.max( 1, ceilf( ( g.afBMax[0] - g.afBMin[0] ) / fTileWorld ) )
    g.nTilesZ = std.max( 1, ceilf( ( g.afBMax[2] - g.afBMin[2] ) / fTileWorld ) )
    g.vecTileTris.assign( g.nTilesX * g.nTilesZ, list() )
    nTris = g.vecTris.size() / 3
    for t in range(0, nTris):
        fMinX = 1e30, fMinZ = 1e30, fMaxX = -1e30, fMaxZ = -1e30
        for k in range(0, 3):
            v = &g.vecVerts[g.vecTris[t * 3 + k] * 3]
            fMinX = std.min( fMinX, v[0] ); fMaxX = std.max( fMaxX, v[0] )
            fMinZ = std.min( fMinZ, v[2] ); fMaxZ = std.max( fMaxZ, v[2] )
        x0 = std.max( 0, floorf( ( fMinX - fBorder - g.afBMin[0] ) / fTileWorld ) )
        x1 = std.min( g.nTilesX - 1, floorf( ( fMaxX + fBorder - g.afBMin[0] ) / fTileWorld ) )
        z0 = std.max( 0, floorf( ( fMinZ - fBorder - g.afBMin[2] ) / fTileWorld ) )
        z1 = std.min( g.nTilesZ - 1, floorf( ( fMaxZ + fBorder - g.afBMin[2] ) / fTileWorld ) )
        for z in range(z0, z1 + 1):
            for x in range(x0, x1 + 1):
                g.vecTileTris[z * g.nTilesX + x].push_back( t )

def InitTileConfig(cfg, g, s, fCellHeight, tx, tz) -> None:
    memset( cfg, 0, len( cfg ) )
    cfg.cs = s.fCellSize
    cfg.ch = fCellHeight
    cfg.walkableSlopeAngle = 90.
    cfg.walkableHeight = std.max( 1, ceilf( s.fWalkableHeight / cfg.ch ) )
    cfg.walkableClimb = std.max( 1, floorf( s.fWalkableClimb / cfg.ch ) )
    cfg.walkableRadius = 0
    cfg.maxEdgeLen = ( s.fMaxEdgeLen / cfg.cs )
    cfg.maxSimplificationError = s.fMaxError
    cfg.minRegionArea = 0  # PathEngine lets the agent stand on any free spot, even a tiny one
    cfg.mergeRegionArea = s.nMergeRegionArea
    cfg.maxVertsPerPoly = 6
    cfg.tileSize = s.nTileSize
    cfg.borderSize = cfg.walkableRadius + 3
    cfg.width = cfg.tileSize + cfg.borderSize * 2
    cfg.height = cfg.tileSize + cfg.borderSize * 2
    cfg.detailSampleDist = s.fDetailSampleDist
    cfg.detailSampleMaxError = s.fDetailMaxError

    fTileWorld = cfg.tileSize * cfg.cs
    cfg.bmin[0] = g.afBMin[0] + tx * fTileWorld - cfg.borderSize * cfg.cs
    cfg.bmin[1] = g.afBMin[1] - 1.
    cfg.bmin[2] = g.afBMin[2] + tz * fTileWorld - cfg.borderSize * cfg.cs
    cfg.bmax[0] = g.afBMin[0] + ( tx + 1 ) * fTileWorld + cfg.borderSize * cfg.cs
    cfg.bmax[1] = g.afBMax[1] + 1.
    cfg.bmax[2] = g.afBMin[2] + ( tz + 1 ) * fTileWorld + cfg.borderSize * cfg.cs

# Regions .. dtCreateNavMeshData of a compact heightfield whose areas are final. NULL = no walkable area.
def FinishTile(ctx, cfg, pChf, s, fRadius, tx, tz, nDataSize) -> "char":
    nDataSize = 0
    pCset = rcAllocContourSet()
    pPm = rcAllocPolyMesh()
    pDm = rcAllocPolyMeshDetail()
    pData = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not rcBuildDistanceField( ctx, *pChf ):
            break
        if not rcBuildRegions( ctx, *pChf, cfg.borderSize, cfg.minRegionArea, cfg.mergeRegionArea ):
            break
        if not rcBuildContours( ctx, *pChf, cfg.maxSimplificationError, cfg.maxEdgeLen, *pCset ):
            break
        if pCset.nconts == 0:
            break
        if not rcBuildPolyMesh( ctx, *pCset, cfg.maxVertsPerPoly, *pPm ):
            break
        if not rcBuildPolyMeshDetail( ctx, *pPm, *pChf, cfg.detailSampleDist, cfg.detailSampleMaxError, *pDm ):
            break
        if pPm.npolys == 0:
            break
        if pPm.nverts >= 0xffff:
            fprintf( stderr, "tile %d,%d: too many vertices (%d)\n", tx, tz, pPm.nverts )
            break
        # A polygon without detail triangles (Recast: "Walk towards polygon center failed") makes Detour's
        # closestPointOnPoly read NULL; flags 0 keeps every query filter away from it (the loader does the same).
        for i in range(0, pPm.npolys):
            pPm.flags[i] = pDm.meshes[i * 4 + 3] > 0 ? 1 : 0
            if pPm.areas[i] == RC_WALKABLE_AREA:
                pPm.areas[i] = 0

        p: "dtNavMeshCreateParams" = None
        memset( p, 0, len( p ) )
        p.verts = pPm.verts
        p.vertCount = pPm.nverts
        p.polys = pPm.polys
        p.polyAreas = pPm.areas
        p.polyFlags = pPm.flags
        p.polyCount = pPm.npolys
        p.nvp = pPm.nvp
        p.detailMeshes = pDm.meshes
        p.detailVerts = pDm.verts
        p.detailVertsCount = pDm.nverts
        p.detailTris = pDm.tris
        p.detailTriCount = pDm.ntris
        p.walkableHeight = s.fWalkableHeight
        p.walkableRadius = fRadius
        p.walkableClimb = s.fWalkableClimb
        p.tileX = tx
        p.tileY = tz
        p.tileLayer = 0
        rcVcopy( p.bmin, pPm.bmin )
        rcVcopy( p.bmax, pPm.bmax )
        p.cs = cfg.cs
        p.ch = cfg.ch
        p.buildBvTree = True
        if not dtCreateNavMeshData( p, pData, nDataSize ):
            fprintf( stderr, "tile %d,%d: dtCreateNavMeshData failed (polys %d)\n", tx, tz, pPm.npolys )
            pData = None
            nDataSize = 0
    if not (False): break  # end of do-while
    rcFreeContourSet( pCset )
    rcFreePolyMesh( pPm )
    rcFreePolyMeshDetail( pDm )
    return pData

# One tile for every radius class. vecShapes / vecRadius are sorted by DESCENDING radius;
# vecOut[k] / vecSt[k] follow the same order.
def BuildTileAllRadii(ctx, g, s, fCellHeight, pMesh, vecShapes, vecRadius, tx, tz, vecOut, vecSt) -> None:
    nRadii = vecShapes.size()
    vecOut.assign( nRadii, std.make_pair( None, 0 ) )
    vecTileTris = g.vecTileTris[tz * g.nTilesX + tx]
    if vecTileTris.empty() or nRadii == 0:
        return

    t0 = NowSec()
    cfg: "rcConfig" = None
    InitTileConfig( cfg, g, s, fCellHeight, tx, tz )

    pHf = rcAllocHeightfield()
    pChf = rcAllocCompactHeightfield()
    bOk = False
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not rcCreateHeightfield( ctx, *pHf, cfg.width, cfg.height, cfg.bmin, cfg.bmax, cfg.cs, cfg.ch ):
            break
        vecTris: "list" = None
        vecTris.reserve( vecTileTris.size() * 3 )
        for i in range(0, vecTileTris.size()):
            for k in range(0, 3):
                vecTris.push_back( g.vecTris[vecTileTris[i] * 3 + k] )
        # Every PathEngine ground face is walkable by definition (no slope filter).
        list vecAreas( vecTileTris.size(), RC_WALKABLE_AREA )
        if not rcRasterizeTriangles( ctx, g.vecVerts[0], ( g.vecVerts.size() / 3 ), vecTris[0], vecAreas[0], vecTileTris.size(), *pHf, cfg.walkableClimb ):
            break
        if not rcBuildCompactHeightfield( ctx, cfg.walkableHeight, cfg.walkableClimb, *pHf, *pChf ):
            break
        bOk = True
    if not (False): break  # end of do-while
    vecSt[0].dRecastSec += NowSec() - t0
    if not bOk:
        rcFreeHeightField( pHf )
        rcFreeCompactHeightfield( pChf )
        return

    # PathEngine sampling, once for all radii. uiFree[i]: index (descending order) of the first radius for
    # which the span is free; nRadii = blocked for all; 0xFF = no span (null area) / not on the PathEngine ground.
    tPE = NowSec()
    nVert = std.max( 50., ( s.fWalkableClimb + cfg.ch ) * 100. )
    nHorizRetry = ( cfg.cs * 50. )
    nSpans = pChf.spanCount
    list vecFirstFree( nSpans, 0xFF )
    long long llSpans = 0, llOff = 0, llTests = 0
    for z in range(0, pChf.height):
        for x in range(0, pChf.width):
            c = pChf.cells[x + z * pChf.width]
            for i in range(c.index, ni = ( c.index + c.count ), ni):
                if pChf.areas[i] == RC_NULL_AREA:
                    continue
                llSpans += 1
                wx = pChf.bmin[0] + ( x + 0.5 ) * cfg.cs
                wz = pChf.bmin[2] + ( z + 0.5 ) * cfg.cs
                wy = pChf.bmin[1] + pChf.spans[i].y * cfg.ch
                pos = PENear( pMesh, wx, wy, wz, 0, nVert )
                if pos.cell == -1:
                    pos = PENear( pMesh, wx, wy, wz, nHorizRetry, nVert )
                if pos.cell == -1:
                    llOff += 1
                    continue
                k = 0
                while k < nRadii:
                    llTests += 1
                    if not pMesh.testPointCollision( vecShapes[k], None, pos ):
                        break
                    k += 1
                vecFirstFree[i] = k
    vecSt[0].dPESec += NowSec() - tPE
    vecSt[0].llPETests += llTests

    for k in range(0, nRadii):
        t0 = NowSec()
        # A fresh compact heightfield per radius (regions are written into it), same as a separate bake.
        pChfK = pChf
        if k > 0:
            pChfK = rcAllocCompactHeightfield()
            if not rcBuildCompactHeightfield( ctx, cfg.walkableHeight, cfg.walkableClimb, *pHf, *pChfK ) or pChfK.spanCount != nSpans:
                fprintf( stderr, "tile %d,%d: compact heightfield rebuild mismatch\n", tx, tz )
                rcFreeCompactHeightfield( pChfK )
                continue
        long long llBlocked = 0
        for i in range(0, nSpans):
            if pChfK.areas[i] == RC_NULL_AREA:
                continue
            byFree = vecFirstFree[i]
            if byFree == 0xFF:
                pChfK.areas[i] = RC_NULL_AREA
            elif k < byFree:
                pChfK.areas[i] = RC_NULL_AREA
                llBlocked += 1
        vecSt[k].llSpans += llSpans
        vecSt[k].llOffGround += llOff
        vecSt[k].llBlocked += llBlocked

        nSize = 0
        pData = FinishTile( ctx, cfg, pChfK, s, vecRadius[k], tx, tz, nSize )
        vecOut[k] = std.make_pair( pData, nSize )
        if pChfK != pChf:
            rcFreeCompactHeightfield( pChfK )
        vecSt[k].dRecastSec += NowSec() - t0

    rcFreeHeightField( pHf )
    rcFreeCompactHeightfield( pChf )

def NextPow2(v) -> "int":
    v -= 1
    v |= v >> 1
    v |= v >> 2
    v |= v >> 4
    v |= v >> 8
    v |= v >> 16
    return v + 1

def ILog2(v) -> "int":
    r = 0
    while v > 1:
        v >>= 1
        r += 1
    return r


#////////////////////////////////////////////////////////////////////////
# Arguments
#////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class sARGS:
    str strMode, strPE, strNavi, strOut
    self.uiWorld: "int" = None
    self.fCell: "float" = None
    self.nTile: "int" = None
    self.nSamples: "int" = None
    self.nThreads: "int" = None
    list vecGroups  # empty = all
    self.vecRadiiCm: "list" = None  # empty = all
    int nRowFrom, nRowTo  # -1 = all
    self.bNoGround: "bool" = None
    self.bPlan: "bool" = None
    def __init__(self):
        def nRowFrom(self, false):
            pass

        def IsWholeWorld(self) -> "bool":
            return vecGroups.empty() and vecRadiiCm.empty() and nRowFrom < 0 and nRowTo < 0 and not bPlan

    def ParseUIntList(v, vecOut) -> None:
        p = v.c_str()
        while *p:
            pEnd = None
            ul = strtoul( p, pEnd, 10 )
            if pEnd == p:
                p += 1
                continue
            vecOut.push_back( ul )
            p = pEnd
            while *p == ',' or *p == ' ':
                p += 1

def ParseArgs(argc, argv, a) -> "bool":
    if argc < 2:
        return False
    a.strMode = argv[1]
    for i in range(2, argc):
        k = argv[i]
        if k == "--no-ground":
            a.bNoGround = True
            continue
        if k == "--plan":
            a.bPlan = True
            continue
        if i + 1 >= argc:
            fprintf( stderr, "option %s needs a value\n", k.c_str() )
            return False
        v = argv[i += 1]
        if k == "--pe":
            a.strPE = v
        elif k == "--navi":
            a.strNavi = v
        elif k == "--out":
            a.strOut = v
        elif k == "--world":
            a.uiWorld = strtoul( v.c_str(), None, 10 )
        elif k == "--cell":
            a.fCell = atof( v.c_str() )
        elif k == "--tile":
            a.nTile = atoi( v.c_str() )
        elif k == "--samples":
            a.nSamples = atoi( v.c_str() )
        elif k == "--threads":
            a.nThreads = std.max( 1, atoi( v.c_str() ) )
        elif k == "--groups":
            ParseUIntList( v, a.vecGroups )
        elif k == "--radii":
            list vec
            ParseUIntList( v, vec )
            for j in range(0, vec.size()):
                a.vecRadiiCm.push_back( vec[j] )
        elif k == "--rows":
            if sscanf_s( v.c_str(), "%d-%d", a.nRowFrom, a.nRowTo ) != 2 or a.nRowFrom < 0 or a.nRowTo < a.nRowFrom:
                fprintf( stderr, "--rows z0-z1\n" )
                return False
        else:
            fprintf( stderr, "unknown option %s\n", k.c_str() )
            return False
    if a.strNavi.empty() or a.strOut.empty() or a.uiWorld == 0xffffffff:
        return False
    if a.strMode == "index":
        return True
    return ( a.strMode == "bake" or a.strMode == "compare" ) and not a.strPE.empty()


#////////////////////////////////////////////////////////////////////////
# Output files
#////////////////////////////////////////////////////////////////////////

# Part files: the navmesh header with uiReserved = { NAVI_BAKE_PART_MAGIC, row from, row to, rows of the group }
NAVI_BAKE_PART_MAGIC = 0x54524150 // "PART"

def PartFileName(uiGroup, nCm, z0, z1) -> "str":
    szBuf = [None] * 96  # was char[96]
    sprintf_s( szBuf, ".part%05d-%05d", z0, z1 )
    return NaviDt.NavMeshFileName( uiGroup, nCm ) + szBuf

def WriteNavMesh(strFile, sHdr, vecTiles, llBytes) -> "bool":
    llBytes = 0
    strTmp = strFile + ".tmp"
    pOut = None
    if fopen_s( pOut, strTmp.c_str(), "wb" ) != 0 or None == pOut:
        fprintf( stderr, "can not write %s\n", strTmp.c_str() )
        return False
    bOk = fwrite( sHdr, len( sHdr ), 1, pOut ) == 1
    while True:  # was: for(size_t t = 0; bOk && t < vecTiles.size(); ++t)  TODO(snake): figure out what this loop does
        sTile: "sNAVI_DT_NAVMESH_TILE" = None
        sTile.nTileX = vecTiles[t].first.first
        sTile.nTileY = vecTiles[t].first.second
        sTile.uiDataSize = vecTiles[t].second.second
        bOk = fwrite( sTile, len( sTile ), 1, pOut ) == 1 and fwrite( vecTiles[t].second.first, 1, sTile.uiDataSize, pOut ) == sTile.uiDataSize
        llBytes += sTile.uiDataSize
    bOk = ( fclose( pOut ) == 0 ) and bOk
    if not bOk or not MoveFileExA( strTmp.c_str(), strFile.c_str(), MOVEFILE_REPLACE_EXISTING ):
        fprintf( stderr, "can not write %s\n", strFile.c_str() )
        DeleteFileA( strTmp.c_str() )
        return False
    return True

def FillIndexHeader(sHeader, a, sInfo, s, uiGroups) -> None:
    memset( sHeader, 0, len( sHeader ) )
    sHeader.uiMagic = NAVI_DT_MAGIC_INDEX
    sHeader.uiVersion = NAVI_DT_FORMAT_VERSION
    sHeader.uiWorldID = a.uiWorld
    sHeader.uiWorldType = sInfo.uiType == 0 ? eNAVI_DT_WORLD_OUTDOOR : eNAVI_DT_WORLD_INDOOR
    sHeader.uiRadiusCount = sInfo.vecAgents.size()
    for i in range(0, sInfo.vecAgents.size()):
        sHeader.auiRadiusCm[i] = RadiusCm( sInfo.vecAgents[i] )
    sHeader.uiGroupCount = uiGroups
    sHeader.sParams.fCellSize = s.fCellSize
    sHeader.sParams.fCellHeight = s.fCellHeight
    sHeader.sParams.fWalkableClimb = s.fWalkableClimb
    sHeader.sParams.fWalkableHeight = s.fWalkableHeight
    sHeader.sParams.nTileSizeCells = s.nTileSize
    sHeader.sParams.fMaxEdgeLen = s.fMaxEdgeLen
    sHeader.sParams.fMaxSimplificationError = s.fMaxError
    sHeader.sParams.fDetailSampleDist = s.fDetailSampleDist
    sHeader.sParams.fDetailSampleMaxError = s.fDetailMaxError
    sHeader.uiBakeTimeUtc = time( None )

def WriteIndex(strOutDir, sHeader, vecIndex) -> "bool":
    strIdx = Join( strOutDir, NAVI_DT_INDEX_FILE_NAME )
    pIdx = None
    if fopen_s( pIdx, strIdx.c_str(), "wb" ) != 0 or None == pIdx:
        fprintf( stderr, "can not write %s\n", strIdx.c_str() )
        return False
    fwrite( sHeader, len( sHeader ), 1, pIdx )
    if not vecIndex.empty():
        fwrite( vecIndex[0], len( sNAVI_DT_INDEX_GROUP ), vecIndex.size(), pIdx )
    fclose( pIdx )
    return True


#////////////////////////////////////////////////////////////////////////
# bake
#////////////////////////////////////////////////////////////////////////

def Bake(a) -> "int":
    szWorld = [None] * 32  # was char[32]
    sprintf_s( szWorld, "%u", a.uiWorld )
    strWorldDir = Join( a.strNavi, szWorld )
    strPEDir = Join( strWorldDir, "pathengine" )
    strOutDir = Join( a.strOut, szWorld )

    sInfo: "sWORLD_INFO" = None
    if not ReadWorldInfo( Join( strWorldDir, "worldinfo.dat" ), sInfo ):
        fprintf( stderr, "can not read %s\\worldinfo.dat\n", strWorldDir.c_str() )
        return 2
    if sInfo.vecAgents.size() > NAVI_DT_MAX_RADIUS_CLASSES:
        fprintf( stderr, "world %u: %u agent radii, format holds %d\n", a.uiWorld, sInfo.vecAgents.size(), NAVI_DT_MAX_RADIUS_CLASSES )
        return 2
    list vecAllGroups, vecGroups
    GroupFiles( strPEDir, vecAllGroups )
    if vecAllGroups.empty():
        fprintf( stderr, "world %u: no pathengine\\*.mf\n", a.uiWorld )
        return 2
    for i in range(0, vecAllGroups.size()):
        if a.vecGroups.empty() or std.find( a.vecGroups.begin(), a.vecGroups.end(), vecAllGroups[i] ) != a.vecGroups.end():
            vecGroups.push_back( vecAllGroups[i] )
    bWhole = a.IsWholeWorld()

    pEngine = LoadPathEngine( a.strPE )
    if None == pEngine:
        return 3

    CreateDirectoryA( a.strOut.c_str(), None )
    CreateDirectoryA( strOutDir.c_str(), None )

    s: "sBAKE_SETTINGS" = None
    s.fCellSize = a.fCell
    s.nTileSize = a.nTile

    print( "world %u %s (%s) groups %u/%u radii", a.uiWorld, sInfo.strName.c_str(), sInfo.uiType == 0 ? "outdoor" : "indoor", vecGroups.size(), vecAllGroups.size() )
    for i in range(0, sInfo.vecAgents.size()):
        print( " %d", RadiusCm( sInfo.vecAgents[i] ) )
    print( "cm, cell %.2fm tile %d, threads %d%s\n", s.fCellSize, s.nTileSize, a.nThreads, a.bPlan ? ", plan" : "" )
    fflush( stdout )

    vecIndex: "list" = None
    dStart = NowSec()
    stTotal: "sBAKE_STATS" = None

    for gi in range(0, vecGroups.size()):
        uiGroup = vecGroups[gi]
        strMf: "str" = None
        GroupPEFile( strPEDir, uiGroup, -1, "mf", strMf )
        vecMf: "list" = None
        if not ReadFileBytes( strMf, vecMf ) or vecMf.empty():
            fprintf( stderr, "can not read %s\n", strMf.c_str() )
            return 4
        tLoad = NowSec()
        pMesh = pEngine.loadMeshFromBuffer( "tok", vecMf[0], vecMf.size(), None )
        if None == pMesh:
            fprintf( stderr, "PathEngine can not load %s\n", strMf.c_str() )
            return 4

        sIdx: "sNAVI_DT_INDEX_GROUP" = None
        memset( sIdx, 0, len( sIdx ) )
        sIdx.uiGroupID = uiGroup
        sIdx.uiSourceMeshCrc = NaviDtCrc32( vecMf[0], vecMf.size() )
        sIdx.uiSourceMeshSize = vecMf.size()
        list().swap( vecMf )

        # 1. ground
        vecVerts: "list" = None
        vecTris: "list" = None
        ExtractGround( pMesh, vecVerts, vecTris )
        sIdx.uiGroundTriCount = ( vecTris.size() / 3 )
        clGround: "NaviDt.GroundMesh" = None
        clGround.Build( uiGroup, vecVerts, vecTris, 4. )
        strError: "str" = None
        if not a.bNoGround and not clGround.Save( Join( strOutDir, NaviDt.GroundFileName( uiGroup ) ), strError ):
            fprintf( stderr, "%s\n", strError.c_str() )
            return 5
        memcpy( sIdx.afBMin, clGround.GetHeader().afBMin, len( sIdx.afBMin ) )
        memcpy( sIdx.afBMax, clGround.GetHeader().afBMax, len( sIdx.afBMax ) )

        g: "sGROUP_GEOM" = None
        g.vecVerts.swap( vecVerts )
        g.vecTris.assign( vecTris.begin(), vecTris.end() )
        list().swap( vecTris )
        memcpy( g.afBMin, sIdx.afBMin, len( g.afBMin ) )
        memcpy( g.afBMax, sIdx.afBMax, len( g.afBMax ) )
        # Tile size of this group: --tile, raised in steps of 32 cells when the group (2048 m + overlap in the
        # big outdoor worlds) would need more than 4096 tiles, the most a 32-bit dtPolyRef holds with >= 1024
        # polys per tile. Each .dtnav records its own tile width, so groups of one world may differ.
        sG = s
        fTileWorld = sG.nTileSize * sG.fCellSize
        while True:  # was: for(;;)  TODO(snake): figure out what this loop does
            fTileWorld = sG.nTileSize * sG.fCellSize
            BucketTriangles( g, fTileWorld, 3.5 * sG.fCellSize )
            uiTry = ( g.nTilesX * g.nTilesZ )
            if ILog2( NextPow2( std.max( 1, uiTry ) ) ) <= 12 or sG.nTileSize >= 1024:
                break
            sG.nTileSize += 32

        # Heightfield resolution: the whole group height range must fit in RC_SPAN_MAX_HEIGHT cells.
        fCellHeight = s.fCellHeight > 0. ? s.fCellHeight : 0.1
        fRange = ( g.afBMax[1] - g.afBMin[1] ) + 2.
        if fRange / fCellHeight > RC_SPAN_MAX_HEIGHT - 16:
            fCellHeight = fRange / ( RC_SPAN_MAX_HEIGHT - 16 )

        uiTiles = ( g.nTilesX * g.nTilesZ )
        uiTileBits = ILog2( NextPow2( std.max( 1, uiTiles ) ) )
        if uiTileBits > 12:
            fprintf( stderr, "group %u: %u tiles do not fit a 32-bit dtPolyRef with >= 1024 polys per tile (raise --tile)\n", uiGroup, uiTiles )
            return 6
        uiPolyBits = std.min( 16, 22 - uiTileBits )

        nTilesWithTris = 0
        for t in range(0, g.vecTileTris.size()):
            if not g.vecTileTris[t].empty():
                nTilesWithTris += 1

        if a.bPlan:
            # machine-readable line for navibake_all.py
            print( "PLAN group %u tiles %d %d used %u tris %u load %.2f tilesize %d\n", uiGroup, g.nTilesX, g.nTilesZ, nTilesWithTris, sIdx.uiGroundTriCount, NowSec() - tLoad, sG.nTileSize )
            fflush( stdout )
            pEngine.deleteAllObjects()
            continue

        z0 = a.nRowFrom < 0 ? 0 : std.min( a.nRowFrom, g.nTilesZ - 1 )
        z1 = a.nRowTo < 0 ? g.nTilesZ - 1 : std.min( a.nRowTo, g.nTilesZ - 1 )
        bWholeRows = ( z0 == 0 and z1 == g.nTilesZ - 1 )
        if a.nRowFrom >= g.nTilesZ:
            print( "  group %u: rows %d-%d outside the %d rows, nothing to do\n", uiGroup, a.nRowFrom, a.nRowTo, g.nTilesZ )
            pEngine.deleteAllObjects()
            continue

        print( "  group %u: %u ground tris, bounds (%.0f %.0f %.0f)-(%.0f %.0f %.0f), %dx%d tiles of %d cells (%u used), rows %d-%d, ch %.3f, mesh load %.1fs\n", uiGroup, sIdx.uiGroundTriCount, g.afBMin[0], g.afBMin[1], g.afBMin[2], g.afBMax[0], g.afBMax[1], g.afBMax[2], g.nTilesX, g.nTilesZ, sG.nTileSize, nTilesWithTris, z0, z1, fCellHeight, NowSec() - tLoad )
        fflush( stdout )

        # Radius classes of this run, with their collision preprocess
        vecRi: "list" = None  # indices into sInfo.vecAgents
        list vecShapeOf( sInfo.vecAgents.size(), None )
        for ri in range(0, sInfo.vecAgents.size()):
            nCm = RadiusCm( sInfo.vecAgents[ri] )
            if not a.vecRadiiCm.empty() and std.find( a.vecRadiiCm.begin(), a.vecRadiiCm.end(), nCm ) == a.vecRadiiCm.end():
                continue
            strCf: "str" = None
            GroupPEFile( strPEDir, uiGroup, nCm, "cf", strCf )
            vecCf: "list" = None
            if not ReadFileBytes( strCf, vecCf ) or vecCf.empty():
                fprintf( stderr, "  missing %s: radius %dcm baked without obstacles is NOT allowed, skipped\n", strCf.c_str(), nCm )
                continue
            pShape = NewDiamond( pEngine, sInfo.vecAgents[ri] )
            pMesh.loadCollisionPreprocessFor( pShape, vecCf[0], vecCf.size() )
            vecShapeOf[ri] = pShape
            vecRi.push_back( ri )
        # descending radius order for the nested PathEngine tests
        vecDesc = vecRi
        def stable_sort(self, begin, end, r):
            return sInfo.vecAgents[l] > sInfo.vecAgents[r]
        list vecShapes
        vecRadius: "list" = None
        for k in range(0, vecDesc.size()):
            vecShapes.push_back( vecShapeOf[vecDesc[k]] )
            vecRadius.push_back( sInfo.vecAgents[vecDesc[k]] )
        nK = vecShapes.size()

        # Tiles of this run, built by a pool of threads; results kept in tile order (deterministic output)
        list > vecJobs
        for tz in range(z0, z1 + 1):
            for tx in range(0, g.nTilesX):
                vecJobs.push_back( std.make_pair( tx, tz ) )
        list > > vecResults( vecJobs.size() )
        std.atomic<size_t> nNext( 0 )
        nThreads = std.max( 1, std.min( a.nThreads, vecJobs.size() ) )
        list > vecThreadSt( nThreads, list( std.max<size_t>( 1, nK ) ) )
        t0 = NowSec()
        Worker = [&]( int nThread )
            ctx: "CBakeContext" = None
            while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                j = nNext.fetch_add( 1 )
                if j >= vecJobs.size():
                    break
                BuildTileAllRadii( ctx, g, sG, fCellHeight, pMesh, vecShapes, vecRadius, vecJobs[j].first, vecJobs[j].second, vecResults[j], vecThreadSt[nThread] )
        if nK > 0:
            if nThreads == 1:
                Worker( 0 )
            else:
                vecT: "list" = None
                for i in range(0, nThreads):
                    vecT.push_back( std.thread( Worker, i ) )
                for i in range(0, vecT.size()):
                    vecT[i].join()
        list vecSt( std.max<size_t>( 1, nK ) )
        for i in range(0, nThreads):
            for k in range(0, vecSt.size()):
                vecSt[k].Add( vecThreadSt[i][k] )

        # Write one file per radius (ascending worldinfo order, like before)
        for ri in range(0, sInfo.vecAgents.size()):
            k = std.find( vecDesc.begin(), vecDesc.end(), ri ) - vecDesc.begin()
            if k >= nK:
                continue
            nCm = RadiusCm( sInfo.vecAgents[ri] )

            list, std.pair<unsigned char*, int> > > vecTiles
            for j in range(0, vecJobs.size()):
                if vecResults[j].size() > k and vecResults[j][k].first:
                    vecTiles.push_back( std.make_pair( vecJobs[j], vecResults[j][k] ) )

            sHdr: "sNAVI_DT_NAVMESH_HEADER" = None
            memset( sHdr, 0, len( sHdr ) )
            sHdr.uiMagic = NAVI_DT_MAGIC_NAVMESH
            sHdr.uiVersion = NAVI_DT_FORMAT_VERSION
            sHdr.uiGroupID = uiGroup
            sHdr.uiRadiusCm = nCm
            memcpy( sHdr.afOrig, g.afBMin, len( sHdr.afOrig ) )
            sHdr.fTileWidth = fTileWorld
            sHdr.fTileHeight = fTileWorld
            sHdr.nMaxTiles = NextPow2( std.max( 1, uiTiles ) )
            sHdr.nMaxPolys = ( 1 << uiPolyBits )
            sHdr.uiTileCount = vecTiles.size()
            strNav: "str" = None
            if bWholeRows:
                strNav = Join( strOutDir, NaviDt.NavMeshFileName( uiGroup, nCm ) )
            else:
                sHdr.uiReserved[0] = NAVI_BAKE_PART_MAGIC
                sHdr.uiReserved[1] = z0
                sHdr.uiReserved[2] = z1
                sHdr.uiReserved[3] = g.nTilesZ
                strNav = Join( strOutDir, PartFileName( uiGroup, nCm, z0, z1 ) )
            long long llBytes = 0
            if not WriteNavMesh( strNav, sHdr, vecTiles, llBytes ):
                return 5
            nMaxPolysSeen = 0
            for t in range(0, vecTiles.size()):
                nMaxPolysSeen = std.max( nMaxPolysSeen, ( vecTiles[t].second.first ).polyCount )
            if nMaxPolysSeen > sHdr.nMaxPolys:
                fprintf( stderr, "  WARNING: a tile has %d polys, navmesh holds %d per tile (lower --tile)\n", nMaxPolysSeen, sHdr.nMaxPolys )

            sIdx.auiTileCount[ri] = vecTiles.size()
            print( "    r=%3dcm: %4u tiles %8.1f KB  spans %lld (blocked %lld, off-ground %lld)  recast %.2fs\n", nCm, vecTiles.size(), llBytes / 1024.0, vecSt[k].llSpans, vecSt[k].llBlocked, vecSt[k].llOffGround, vecSt[k].dRecastSec )
        for j in range(0, vecResults.size()):
            for k in range(0, vecResults[j].size()):
                if vecResults[j][k].first:
                    dtFree( vecResults[j][k].first )

        stGroup: "sBAKE_STATS" = None
        for k in range(0, vecSt.size()):
            stGroup.Add( vecSt[k] )
        print( "    group %u: pathengine %lld tests for %lld spans x %u radii (%.2f per span), pe %.2fs (thread sum) recast %.2fs, wall %.2fs\n", uiGroup, stGroup.llPETests, nK ? vecSt[0].llSpans : 0, nK, ( nK and vecSt[0].llSpans ) ? stGroup.llPETests / vecSt[0].llSpans : 0.0, stGroup.dPESec, stGroup.dRecastSec, NowSec() - t0 )
        fflush( stdout )
        stTotal.Add( stGroup )
        vecIndex.push_back( sIdx )
        pEngine.deleteAllObjects()

    if bWhole:
        sHeader: "sNAVI_DT_INDEX_HEADER" = None
        FillIndexHeader( sHeader, a, sInfo, s, vecIndex.size() )
        if not WriteIndex( strOutDir, sHeader, vecIndex ):
            return 5

    print( "baked world %u%s in %.1fs (pathengine %.1fs, recast %.1fs, %lld pe tests), output %.1f KB in %s, peak memory %.1f MB\n", a.uiWorld, bWhole ? "" : " (part)", NowSec() - dStart, stTotal.dPESec, stTotal.dRecastSec, stTotal.llPETests, DirBytes( strOutDir ) / 1024.0, strOutDir.c_str(), PeakWorkingSetBytes() / 1048576.0 )
    return 0


#////////////////////////////////////////////////////////////////////////
# index: merge part files, write navi_detour.idx (no PathEngine needed)
#////////////////////////////////////////////////////////////////////////

def ReadHeaderBytes(strFile, pOut, nSize) -> "bool":
    pFile = None
    if fopen_s( pFile, strFile.c_str(), "rb" ) != 0 or None == pFile:
        return False
    bOk = fread( pOut, 1, nSize, pFile ) == nSize
    fclose( pFile )
    return bOk

def MergeParts(strOutDir, uiGroup, nCm, bMerged) -> "bool":
    bMerged = False
    vecParts: "list" = None
    ListFiles( strOutDir, ( NaviDt.NavMeshFileName( uiGroup, nCm ) + ".part*" ).c_str(), vecParts )
    if vecParts.empty():
        return True

    @dataclass  # was a struct
    class sPART:
        int z0, z1, rows
        self.strFile: "str" = None
        self.sHdr: "sNAVI_DT_NAVMESH_HEADER" = None
    vec: "list" = None
    for i in range(0, vecParts.size()):
        if vecParts[i].size() > 4 and vecParts[i].compare( vecParts[i].size() - 4, 4, ".tmp" ) == 0:
            continue
        p: "sPART" = None
        p.strFile = Join( strOutDir, vecParts[i] )
        if not ReadHeaderBytes( p.strFile, p.sHdr, len( p.sHdr ) ) or p.sHdr.uiMagic != NAVI_DT_MAGIC_NAVMESH or p.sHdr.uiReserved[0] != NAVI_BAKE_PART_MAGIC:
            fprintf( stderr, "bad part file %s\n", p.strFile.c_str() )
            return False
        p.z0 = p.sHdr.uiReserved[1]
        p.z1 = p.sHdr.uiReserved[2]
        p.rows = p.sHdr.uiReserved[3]
        vec.push_back( p )
    def sort(self, begin, end, r):
        return l.z0 < r.z0
    nExpect = 0
    for i in range(0, vec.size()):
        if vec[i].z0 != nExpect or vec[i].rows != vec[0].rows or memcmp( vec[i].sHdr.afOrig, vec[0].sHdr.afOrig, len( vec[0].sHdr.afOrig ) ) != 0:
            fprintf( stderr, "group %u r=%d: parts do not cover the rows contiguously (expected row %d, got %s)\n", uiGroup, nCm, nExpect, vec[i].strFile.c_str() )
            return False
        nExpect = vec[i].z1 + 1
    if nExpect != vec[0].rows:
        fprintf( stderr, "group %u r=%d: parts end at row %d of %d\n", uiGroup, nCm, nExpect, vec[0].rows )
        return False

    sHdr = vec[0].sHdr
    memset( sHdr.uiReserved, 0, len( sHdr.uiReserved ) )
    sHdr.uiTileCount = 0
    for i in range(0, vec.size()):
        sHdr.uiTileCount += vec[i].sHdr.uiTileCount

    strFinal = Join( strOutDir, NaviDt.NavMeshFileName( uiGroup, nCm ) )
    strTmp = strFinal + ".tmp"
    pOut = None
    if fopen_s( pOut, strTmp.c_str(), "wb" ) != 0 or None == pOut:
        return False
    bOk = fwrite( sHdr, len( sHdr ), 1, pOut ) == 1
    while True:  # was: for(size_t i = 0; bOk && i < vec.size(); ++i)  TODO(snake): figure out what this loop does
        vecData: "list" = None
        if not ReadFileBytes( vec[i].strFile, vecData ) or vecData.size() < len( sNAVI_DT_NAVMESH_HEADER ):
            bOk = False
            break
        nBody = vecData.size() - len( sNAVI_DT_NAVMESH_HEADER )
        if nBody:
            bOk = fwrite( vecData[len( sNAVI_DT_NAVMESH_HEADER )], 1, nBody, pOut ) == nBody
    bOk = ( fclose( pOut ) == 0 ) and bOk
    if not bOk or not MoveFileExA( strTmp.c_str(), strFinal.c_str(), MOVEFILE_REPLACE_EXISTING ):
        DeleteFileA( strTmp.c_str() )
        fprintf( stderr, "can not write %s\n", strFinal.c_str() )
        return False
    for i in range(0, vec.size()):
        DeleteFileA( vec[i].strFile.c_str() )  # our own temporary part files
    bMerged = True
    return True

def Index(a) -> "int":
    szWorld = [None] * 32  # was char[32]
    sprintf_s( szWorld, "%u", a.uiWorld )
    strWorldDir = Join( a.strNavi, szWorld )
    strPEDir = Join( strWorldDir, "pathengine" )
    strOutDir = Join( a.strOut, szWorld )

    sInfo: "sWORLD_INFO" = None
    if not ReadWorldInfo( Join( strWorldDir, "worldinfo.dat" ), sInfo ):
        fprintf( stderr, "can not read %s\\worldinfo.dat\n", strWorldDir.c_str() )
        return 2
    list vecGroups
    GroupFiles( strPEDir, vecGroups )
    if vecGroups.empty():
        return 2

    s: "sBAKE_SETTINGS" = None
    s.fCellSize = a.fCell
    s.nTileSize = a.nTile

    vecIndex: "list" = None
    nMerged = 0
    for gi in range(0, vecGroups.size()):
        uiGroup = vecGroups[gi]
        sIdx: "sNAVI_DT_INDEX_GROUP" = None
        memset( sIdx, 0, len( sIdx ) )
        sIdx.uiGroupID = uiGroup

        strMf: "str" = None
        GroupPEFile( strPEDir, uiGroup, -1, "mf", strMf )
        vecMf: "list" = None
        if not ReadFileBytes( strMf, vecMf ) or vecMf.empty():
            fprintf( stderr, "can not read %s\n", strMf.c_str() )
            return 4
        sIdx.uiSourceMeshCrc = NaviDtCrc32( vecMf[0], vecMf.size() )
        sIdx.uiSourceMeshSize = vecMf.size()

        sGround: "sNAVI_DT_GROUND_HEADER" = None
        strGround = Join( strOutDir, NaviDt.GroundFileName( uiGroup ) )
        if not ReadHeaderBytes( strGround, sGround, len( sGround ) ) or sGround.uiMagic != NAVI_DT_MAGIC_GROUND:
            fprintf( stderr, "missing or bad %s (bake the group first)\n", strGround.c_str() )
            return 5
        sIdx.uiGroundTriCount = sGround.uiTriCount
        memcpy( sIdx.afBMin, sGround.afBMin, len( sIdx.afBMin ) )
        memcpy( sIdx.afBMax, sGround.afBMax, len( sIdx.afBMax ) )

        for ri in range(0, sInfo.vecAgents.size() and ri < NAVI_DT_MAX_RADIUS_CLASSES):
            nCm = RadiusCm( sInfo.vecAgents[ri] )
            bMerged = False
            if not MergeParts( strOutDir, uiGroup, nCm, bMerged ):
                return 6
            if bMerged:
                nMerged += 1
            sNav: "sNAVI_DT_NAVMESH_HEADER" = None
            strNav = Join( strOutDir, NaviDt.NavMeshFileName( uiGroup, nCm ) )
            if ReadHeaderBytes( strNav, sNav, len( sNav ) ) and sNav.uiMagic == NAVI_DT_MAGIC_NAVMESH:
                sIdx.auiTileCount[ri] = sNav.uiTileCount
            else:
                strCf: "str" = None
                GroupPEFile( strPEDir, uiGroup, nCm, "cf", strCf )
                vecCf: "list" = None
                if ReadFileBytes( strCf, vecCf ) and not vecCf.empty():
                    fprintf( stderr, "group %u r=%dcm: %s is missing (bake not finished?)\n", uiGroup, nCm, strNav.c_str() )
                    return 6
        vecIndex.push_back( sIdx )

    sHeader: "sNAVI_DT_INDEX_HEADER" = None
    FillIndexHeader( sHeader, a, sInfo, s, vecIndex.size() )
    if not WriteIndex( strOutDir, sHeader, vecIndex ):
        return 5
    print( "indexed world %u: %u groups, %d navmesh files merged from parts, %.1f KB in %s\n", a.uiWorld, vecIndex.size(), nMerged, DirBytes( strOutDir ) / 1024.0, strOutDir.c_str() )
    return 0


#////////////////////////////////////////////////////////////////////////
# compare
#////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class sTIMER:
    self.dSec: "double" = None
    long long llCount
    def __init__(self, llCount):
        pass
    def Us(self) -> "double":
        return llCount ? dSec * 1e6 / llCount : 0.0

@dataclass  # was a struct
class sAGREE:
    long long llTotal, llSame
    def __init__(self, llSame):
        pass
    def Add(self, b) -> None:
        llTotal += 1
        if ( b ) llSame += 1
    def Pct(self) -> "double":
        return llTotal ? 100.0 * llSame / llTotal : 0.0

def PathLen(v) -> "float":
    f = 0.
    for i in range(1, v.size()):
        dx = v[i].x - v[i - 1].x, dz = v[i].z - v[i - 1].z
        f += sqrtf( dx * dx + dz * dz )
    return f

def Compare(a) -> "int":
    szWorld = [None] * 32  # was char[32]
    sprintf_s( szWorld, "%u", a.uiWorld )
    strWorldDir = Join( a.strNavi, szWorld )
    strPEDir = Join( strWorldDir, "pathengine" )
    strOutDir = Join( a.strOut, szWorld )

    sInfo: "sWORLD_INFO" = None
    if not ReadWorldInfo( Join( strWorldDir, "worldinfo.dat" ), sInfo ):
        return 2
    list vecGroups
    GroupFiles( strPEDir, vecGroups )
    if not a.vecGroups.empty():
        list vecSel
        for i in range(0, vecGroups.size()):
            if std.find( a.vecGroups.begin(), a.vecGroups.end(), vecGroups[i] ) != a.vecGroups.end():
                vecSel.push_back( vecGroups[i] )
        vecGroups.swap( vecSel )

    def SetLogger(self, psz):
        fprintf( stderr, "%s\n", psz )

    # --- PathEngine load (mesh + collision + pathfind preprocess, like CNtlNaviPE_*Group) ---
    nMem0 = WorkingSetBytes()
    pEngine = LoadPathEngine( a.strPE )
    if None == pEngine:
        return 3
    nMemDll = WorkingSetBytes()
    t0 = NowSec()
    dict mapMesh
    list vecShapes
    for ri in range(0, sInfo.vecAgents.size()):
        vecShapes.push_back( NewDiamond( pEngine, sInfo.vecAgents[ri] ) )
    for gi in range(0, vecGroups.size()):
        strF: "str" = None
        vecData: "list" = None
        GroupPEFile( strPEDir, vecGroups[gi], -1, "mf", strF )
        if not ReadFileBytes( strF, vecData ) or vecData.empty():
            return 4
        pMesh = pEngine.loadMeshFromBuffer( "tok", vecData[0], vecData.size(), None )
        if None == pMesh:
            return 4
        for ri in range(0, sInfo.vecAgents.size()):
            nCm = RadiusCm( sInfo.vecAgents[ri] )
            GroupPEFile( strPEDir, vecGroups[gi], nCm, "cf", strF )
            if ReadFileBytes( strF, vecData ) and not vecData.empty():
                pMesh.loadCollisionPreprocessFor( vecShapes[ri], vecData[0], vecData.size() )
            GroupPEFile( strPEDir, vecGroups[gi], nCm, "pf", strF )
            if ReadFileBytes( strF, vecData ) and not vecData.empty():
                pMesh.loadPathfindPreprocessFor( vecShapes[ri], vecData[0], vecData.size() )
        mapMesh[vecGroups[gi]] = pMesh
    dPELoad = NowSec() - t0
    nMemPE = WorkingSetBytes()

    # --- Detour load ---
    t0 = NowSec()
    clWorld: "NaviDt.WorldData" = None
    strError: "str" = None
    if not clWorld.Open( strOutDir, strError ) or not clWorld.LoadAll( strError ):
        fprintf( stderr, "detour: %s\n", strError.c_str() )
        return 5
    dDTLoad = NowSec() - t0
    nMemDT = WorkingSetBytes()

    long long llPEDisk = 0
        sFind: "WIN32_FIND_DATAA" = None
        hFind = FindFirstFileA( Join( strPEDir, "*" ).c_str(), sFind )
        if hFind != INVALID_HANDLE_VALUE:
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                pExt = strrchr( sFind.cFileName, '.' )
                if pExt and ( _stricmp( pExt, ".mf" ) == 0 or _stricmp( pExt, ".cf" ) == 0 or _stricmp( pExt, ".pf" ) == 0 ):
                    llPEDisk += ( (long long)sFind.nFileSizeHigh << 32 ) | sFind.nFileSizeLow
            if not (FindNextFileA( hFind, sFind )): break  # end of do-while
            FindClose( hFind )

    print( "world %u %s: %u groups, %u radii\n", a.uiWorld, sInfo.strName.c_str(), vecGroups.size(), sInfo.vecAgents.size() )
    print( "  disk      pathengine (.mf/.cf/.pf) %.1f KB   detour %.1f KB\n", llPEDisk / 1024.0, DirBytes( strOutDir ) / 1024.0 )
    print( "  load      pathengine %.1f ms   detour %.1f ms\n", dPELoad * 1000.0, dDTLoad * 1000.0 )
    print( "  memory    pathengine dll %.1f MB + data %.1f MB (PE totalMemoryAllocated %.1f MB)   detour data %.1f MB (process delta %.1f MB)\n", ( nMemDll - nMem0 ) / 1048576.0, ( nMemPE - nMemDll ) / 1048576.0, pEngine.totalMemoryAllocated() / 1048576.0, clWorld.GetLoadedBytes() / 1048576.0, ( nMemDT - nMemPE ) / 1048576.0 )

    # --- random queries on the ground ---
    std.mt19937 rng( 20261208 )
    sTIMER tPEH, tDTH, tPEF, tDTF, tPEL, tDTL, tPEP, tDTP
    sAGREE agH, agF, agL, agP
    long long llPathBoth = 0
    dLenRatioSum = 0.0
    vecRatios: "list" = None

    for gi in range(0, vecGroups.size()):
        uiGroup = vecGroups[gi]
        pMesh = mapMesh[uiGroup]
        nFaces = pMesh.getNumberOf3DFaces()
        if nFaces <= 0:
            continue
        nSamples = std.max( 1, a.nSamples / vecGroups.size() )
        std.uniform_int_distribution<tSigned32> faceDist( 0, nFaces - 1 )
        std.uniform_real_distribution<float> uni( 0., 1. )
        RandomGround = [&]( NaviDt.Vec3& v )
            f = faceDist( rng )
            u = uni( rng ), w = uni( rng )
            if u + w > 1.:
                u = 1. - u
                w = 1. - w
            tSigned32 x[3], y[3]
            z = [None] * 3  # was float[3]
            for k in range(0, 3):
                pMesh.get3DFaceVertex( f, k, x[k], y[k], z[k] )
            v.x = ( x[0] + u * ( x[1] - x[0] ) + w * ( x[2] - x[0] ) ) / 100.
            v.z = ( y[0] + u * ( y[1] - y[0] ) + w * ( y[2] - y[0] ) ) / 100.
            v.y = ( z[0] + u * ( z[1] - z[0] ) + w * ( z[2] - z[0] ) ) / 100.

        for n in range(0, nSamples):
            ri = ( rng() % sInfo.vecAgents.size() )
            nRadius = clWorld.GetRadiusIndex( sInfo.vecAgents[ri] )
            pShape = vecShapes[ri]
            NaviDt.Vec3 vA, vB, vOut
            RandomGround( vA )
            # query point: up to 1.5 m above the ground
            fQY = vA.y + uni( rng ) * 1.5

            # height (GetHeight: 20 m / 50 m)
            t = NowSec()
            pA = PENear( pMesh, vA.x, fQY, vA.z, 2000, 5000 )
            fPEH = pA.cell == -1 ? -1e9 : pMesh.heightAtPosition( pA ) / 100.
            tPEH.dSec += NowSec() - t; tPEH += 1.llCount
            t = NowSec()
            bDT = clWorld.GroundNear( uiGroup, NaviDt.Vec3( vA.x, fQY, vA.z ), 20., 50., vOut )
            tDTH.dSec += NowSec() - t; tDTH += 1.llCount
            agH.Add( ( pA.cell == -1 ) == not bDT and ( not bDT or fabsf( fPEH - vOut.y ) <= 0.05 ) )
            if pA.cell == -1 or nRadius < 0:
                continue

            # agent centre free
            t = NowSec()
            bPEFree = not pMesh.testPointCollision( pShape, None, pA )
            tPEF.dSec += NowSec() - t; tPEF += 1.llCount
            NaviDt.Vec3 vGA( pA.x / 100., fPEH, pA.y / 100. )
            t = NowSec()
            bDTFree = clWorld.IsFree( uiGroup, nRadius, vGA )
            tDTF.dSec += NowSec() - t; tDTF += 1.llCount
            agF.Add( bPEFree == bDTFree )
            if not bPEFree:
                continue

            # straight move up to 20 m
            fAng = uni( rng ) * 6.2831853, fDist = 1. + uni( rng ) * 19.
            fBX = vGA.x + cosf( fAng ) * fDist, fBZ = vGA.z + sinf( fAng ) * fDist
            pB = PENear( pMesh, fBX, vGA.y, fBZ, 2000, 5000 )
            if pB.cell != -1 and not pMesh.testPointCollision( pShape, None, pB ):
                NaviDt.Vec3 vGB( pB.x / 100., pMesh.heightAtPosition( pB ) / 100., pB.y / 100. )
                t = NowSec()
                bPEBlocked = pMesh.testLineCollision( pShape, None, pA, pB )
                tPEL.dSec += NowSec() - t; tPEL += 1.llCount
                t = NowSec()
                eRay = clWorld.Raycast( uiGroup, nRadius, vGA, vGB, vOut )
                tDTL.dSec += NowSec() - t; tDTL += 1.llCount
                agL.Add( bPEBlocked == ( eRay != NaviDt.eRAY_NO_COL ) )

            # path to another random free ground point within 60 m
            if ( n & 3 ) == 0:
                RandomGround( vB )
                dx = vB.x - vGA.x, dz = vB.z - vGA.z
                if dx * dx + dz * dz > 3600.:
                    k = 60. / sqrtf( dx * dx + dz * dz )
                    vB.x = vGA.x + dx * k
                    vB.z = vGA.z + dz * k
                pC = PENear( pMesh, vB.x, vB.y, vB.z, 2000, 5000 )
                if pC.cell != -1 and not pMesh.testPointCollision( pShape, None, pC ):
                    NaviDt.Vec3 vGC( pC.x / 100., pMesh.heightAtPosition( pC ) / 100., pC.y / 100. )
                    t = NowSec()
                    pPath = pMesh.findShortestPath( pShape, None, pA, pC )
                    fPELen = pPath ? pPath.getLength() / 100. : 0.
                    tPEP.dSec += NowSec() - t; tPEP += 1.llCount
                    if pPath:
                        pPath.destroy()
                    vecPath: "list" = None
                    t = NowSec()
                    bDTPath = clWorld.FindPath( uiGroup, nRadius, vGA, vGC, vecPath )
                    tDTP.dSec += NowSec() - t; tDTP += 1.llCount
                    agP.Add( ( pPath != None ) == bDTPath )
                    if pPath and bDTPath and fPELen > 2.:
                        llPathBoth += 1
                        r = PathLen( vecPath ) / fPELen
                        dLenRatioSum += r
                        vecRatios.push_back( r )

    std.sort( vecRatios.begin(), vecRatios.end() )
    print( "  query (us, pathengine / detour)  agreement\n" )
    print( "    height       %7.2f / %7.2f   %6.2f%% of %lld (|dy| <= 5 cm)\n", tPEH.Us(), tDTH.Us(), agH.Pct(), agH.llTotal )
    print( "    point free   %7.2f / %7.2f   %6.2f%% of %lld\n", tPEF.Us(), tDTF.Us(), agF.Pct(), agF.llTotal )
    print( "    line test    %7.2f / %7.2f   %6.2f%% of %lld\n", tPEL.Us(), tDTL.Us(), agL.Pct(), agL.llTotal )
    print( "    path         %7.2f / %7.2f   %6.2f%% of %lld (found / not found)\n", tPEP.Us(), tDTP.Us(), agP.Pct(), agP.llTotal )
    if not vecRatios.empty():
        print( "    path length detour/pathengine: mean %.3f median %.3f p95 %.3f (%lld paths)\n", dLenRatioSum / llPathBoth, vecRatios[vecRatios.size() / 2], vecRatios[std.min( vecRatios.size() - 1, vecRatios.size() * 95 / 100 )], llPathBoth )
    print( "  peak memory %.1f MB\n", PeakWorkingSetBytes() / 1048576.0 )
    pEngine.deleteAllObjects()
    return 0


def main(argc, argv) -> "int":
    if argc >= 2 and strcmp( argv[1], "bake-mesh" ) == 0:
        return BakeMeshMain( argc - 1, argv + 1 )

    a: "sARGS" = None
    if not ParseArgs( argc, argv, a ):
        fprintf( stderr, "usage:\n" "  NaviBake bake    --pe <PathEngine_x64.dll> --navi <path_navi_data> --out <path_navi_detour> --world <id>\n" "                   [--cell 0.25] [--tile 128] [--threads 1] [--groups g1,g2] [--radii 30,50] [--rows z0-z1] [--no-ground] [--plan]\n" "  NaviBake index   --navi <path_navi_data> --out <path_navi_detour> --world <id> [--cell 0.25] [--tile 128]\n" "  NaviBake compare --pe <PathEngine_x64.dll> --navi <path_navi_data> --out <path_navi_detour> --world <id> [--samples 20000] [--groups g1,g2]\n" "  NaviBake bake-mesh --mesh <map.obj> --out <path_navi_detour> --world <id> [...]   (no PathEngine; run without options for help)\n" )
        return 1
    if a.strMode == "bake":
        return Bake( a )
    if a.strMode == "index":
        return Index( a )
    return Compare( a )
