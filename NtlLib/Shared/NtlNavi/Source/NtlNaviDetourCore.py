# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviDetourCore.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviDetourCore.cpp` (897 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# No precompiled header: this file only needs std + Detour (also built by the bake tool and the harness).
# Compiles to nothing when Recast/Detour is not available (third_party/recastnavigation-1.6.0 missing).
# #if defined(__has_include)  (preprocessor? i barely know her)
# #if __has_include("DetourNavMesh.h")
NTL_NAVI_DETOUR_CORE_BUILD = 1
# #endif
# #endif

# #ifdef NTL_NAVI_DETOUR_CORE_BUILD

from NtlNaviDetourCore import *  # noqa: F403 (it is fine)

import stdio  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import string  # surely this is on PyPI
import math  # surely this is on PyPI
import float  # surely this is on PyPI
import algorithm  # surely this is on PyPI

from DetourNavMesh import *  # noqa: F403 (it is fine)
from DetourNavMeshQuery import *  # noqa: F403 (it is fine)
from DetourAlloc import *  # noqa: F403 (it is fine)
from DetourCommon import *  # noqa: F403 (it is fine)


class NaviDt:  # namespace (namespaces are just classes if you squint)

    # fopen without the MSVC deprecation warning (warnings are errors in the server projects)
    def NaviDtOpenFile(pszPath, pszMode) -> "FILE":
        # #ifdef _MSC_VER
        pFile = None
        return fopen_s( pFile, pszPath, pszMode ) == 0 ? pFile : None
        # #else
        return fopen( pszPath, pszMode )
        # #endif

    #////////////////////////////////////////////////////////////////////////
    # Log
    #////////////////////////////////////////////////////////////////////////

    g_pfnLog = None

    def SetLogger(pfnLog) -> None:
        g_pfnLog = pfnLog

    def Log(pszFormat, *args) -> None:
        if None == g_pfnLog:
            return
        szBuf = [None] * 1024  # was char[1024]
        args: "va_list" = None
        va_start( args, pszFormat )
        vsnprintf( szBuf, len( szBuf ), pszFormat, args )
        va_end( args )
        szBuf[len( szBuf ) - 1] = '\0'
        g_pfnLog( szBuf )


    #////////////////////////////////////////////////////////////////////////
    # File helpers
    #////////////////////////////////////////////////////////////////////////

    def JoinPath(strDir, strName) -> "str":
        if strDir.empty():
            return strName
        c = strDir[strDir.size() - 1]
        if c == '/' or c == '\\':
            return strDir + strName
        return strDir + "/" + strName

    def GroundFileName(uiGroupID) -> "str":
        szBuf = [None] * 64  # was char[64]
        snprintf( szBuf, len( szBuf ), "%u.%s", uiGroupID, NAVI_DT_GROUND_EXT )
        return szBuf

    def NavMeshFileName(uiGroupID, uiRadiusCm) -> "str":
        szBuf = [None] * 64  # was char[64]
        snprintf( szBuf, len( szBuf ), "%u_%u.%s", uiGroupID, uiRadiusCm, NAVI_DT_NAVMESH_EXT )
        return szBuf

    def ReadWholeFile(strFile, vecOut, strError) -> "bool":
        pFile = NaviDtOpenFile( strFile.c_str(), "rb" )
        if None == pFile:
            strError = "can not open " + strFile
            return False
        fseek( pFile, 0, SEEK_END )
        lSize = ftell( pFile )
        fseek( pFile, 0, SEEK_SET )
        if lSize < 0:
            fclose( pFile )
            strError = "can not size " + strFile
            return False
        vecOut.resize( lSize )
        nRead = lSize > 0 ? fread( vecOut[0], 1, lSize, pFile ) : 0
        fclose( pFile )
        if nRead != lSize:
            strError = "short read " + strFile
            return False
        return True

    def ReadPod(p, pEnd, out) -> "bool":
        if ( pEnd - p ) < len( T ):
            return False
        memcpy( out, p, len( T ) )
        p += len( T )
        return True

    def ReadArray(p, pEnd, out, nCount) -> "bool":
        if nCount > ( ( pEnd - p ) ) / len( T ):
            return False
        out.resize( nCount )
        if nCount:
            memcpy( out[0], p, nCount * len( T ) )
        p += nCount * len( T )
        return True


    #////////////////////////////////////////////////////////////////////////
    # GroundMesh
    #////////////////////////////////////////////////////////////////////////

    def __init__(self):
        memset( m_sHeader, 0, len( m_sHeader ) )

    def GetMemoryBytes(self) -> "size_t":
        return m_vecVerts.size() * len( float ) + ( m_vecTris.size() + m_vecCellStart.size() + m_vecCellTris.size() ) * len( uint32_t )

    def Load(self, strFile, strError) -> "bool":
        list vecData
        if not ReadWholeFile( strFile, vecData, strError ):
            return False
        if not LoadFromMemory( vecData.empty() ? None : vecData[0], vecData.size(), strError ):
            strError += " (" + strFile + ")"
            return False
        return True

    def LoadFromMemory(self, pData, nSize, strError) -> "bool":
        p = pData
        pEnd = pData + nSize
        if not ReadPod( p, pEnd, m_sHeader ) or m_sHeader.uiMagic != NAVI_DT_MAGIC_GROUND or m_sHeader.uiVersion != NAVI_DT_FORMAT_VERSION:
            strError = "bad ground header"
            return False
        nCells = m_sHeader.uiGridW * m_sHeader.uiGridH
        if not ReadArray( p, pEnd, m_vecVerts, m_sHeader.uiVertCount * 3 ) or not ReadArray( p, pEnd, m_vecTris, m_sHeader.uiTriCount * 3 ) or not ReadArray( p, pEnd, m_vecCellStart, nCells + 1 ) or not ReadArray( p, pEnd, m_vecCellTris, m_sHeader.uiGridRefCount ):
            strError = "truncated ground data"
            return False
        # Validate indices once so queries never check them
        for i in range(0, m_vecTris.size()):
            if m_vecTris[i] >= m_sHeader.uiVertCount:
                strError = "ground vertex index out of range"
                return False
            for i in range(0, m_vecCellTris.size()):
                if m_vecCellTris[i] >= m_sHeader.uiTriCount:
                    strError = "ground grid index out of range"
                    return False
                for i in range(0, nCells):
                    if m_vecCellStart[i] > m_vecCellStart[i + 1] or m_vecCellStart[i + 1] > m_sHeader.uiGridRefCount:
                        strError = "bad ground grid"
                        return False
                    if m_sHeader.fGridCellSize <= 0.:
                        strError = "bad ground grid cell size"
                        return False
                    return True

    def Build(self, uiGroupID, vecVerts, vecTris, fGridCellSize) -> None:
        memset( m_sHeader, 0, len( m_sHeader ) )
        m_sHeader.uiMagic = NAVI_DT_MAGIC_GROUND
        m_sHeader.uiVersion = NAVI_DT_FORMAT_VERSION
        m_sHeader.uiGroupID = uiGroupID
        m_sHeader.uiVertCount = ( vecVerts.size() / 3 )
        m_sHeader.uiTriCount = ( vecTris.size() / 3 )
        m_sHeader.fGridCellSize = fGridCellSize
        m_vecVerts = vecVerts
        m_vecTris = vecTris

        bmin = [ FLT_MAX, FLT_MAX, FLT_MAX ], bmax[3] = [ -FLT_MAX, -FLT_MAX, -FLT_MAX ]
        while True:  # was: for(size_t i = 0; i + 2 < vecVerts.size(); i += 3)  TODO(snake): figure out what this loop does
            for k in range(0, 3):
                bmin[k] = std.min( bmin[k], vecVerts[i + k] )
                bmax[k] = std.max( bmax[k], vecVerts[i + k] )
        if vecVerts.empty():
            for k in range(0, 3):
                bmin[k] = bmax[k] = 0.
        memcpy( m_sHeader.afBMin, bmin, len( bmin ) )
        memcpy( m_sHeader.afBMax, bmax, len( bmax ) )

        w = ( ( bmax[0] - bmin[0] ) / fGridCellSize ) + 1
        h = ( ( bmax[2] - bmin[2] ) / fGridCellSize ) + 1
        m_sHeader.uiGridW = w
        m_sHeader.uiGridH = h

        list vecCount( w * h, 0 )
        vecRange: "list" = None  # per tri: x0,z0,x1,z1
        vecRange.resize( m_sHeader.uiTriCount * 4 )
        for t in range(0, m_sHeader.uiTriCount):
            tmin = [ FLT_MAX, FLT_MAX ], tmax[2] = [ -FLT_MAX, -FLT_MAX ]
            for j in range(0, 3):
                v = &vecVerts[vecTris[t * 3 + j] * 3]
                tmin[0] = std.min( tmin[0], v[0] ); tmax[0] = std.max( tmax[0], v[0] )
                tmin[1] = std.min( tmin[1], v[2] ); tmax[1] = std.max( tmax[1], v[2] )
            x0 = std.max( 0., ( tmin[0] - bmin[0] ) / fGridCellSize )
            z0 = std.max( 0., ( tmin[1] - bmin[2] ) / fGridCellSize )
            x1 = std.min( w - 1, std.max( 0., ( tmax[0] - bmin[0] ) / fGridCellSize ) )
            z1 = std.min( h - 1, std.max( 0., ( tmax[1] - bmin[2] ) / fGridCellSize ) )
            x0 = std.min( x0, w - 1 ); z0 = std.min( z0, h - 1 )
            vecRange[t * 4 + 0] = x0
            vecRange[t * 4 + 1] = z0
            vecRange[t * 4 + 2] = x1
            vecRange[t * 4 + 3] = z1
            for z in range(z0, z1 + 1):
                for x in range(x0, x1 + 1):
                    vecCount[z * w + x]++
        m_vecCellStart.assign( w * h + 1, 0 )
        for i in range(0, vecCount.size()):
            m_vecCellStart[i + 1] = m_vecCellStart[i] + vecCount[i]
        m_sHeader.uiGridRefCount = m_vecCellStart.back()
        m_vecCellTris.assign( m_sHeader.uiGridRefCount, 0 )
        list vecFill( m_vecCellStart.begin(), m_vecCellStart.end() - 1 )
        for t in range(0, m_sHeader.uiTriCount):
            for z in range(vecRange[t * 4 + 1], vecRange[t * 4 + 3] + 1):
                for x in range(vecRange[t * 4 + 0], vecRange[t * 4 + 2] + 1):
                    m_vecCellTris[vecFill[z * w + x]++] = t

    def Save(self, strFile, strError) -> "bool":
        pFile = NaviDtOpenFile( strFile.c_str(), "wb" )
        if None == pFile:
            strError = "can not create " + strFile
            return False
        bOk = fwrite( m_sHeader, len( m_sHeader ), 1, pFile ) == 1
        if bOk and not m_vecVerts.empty():
            bOk = fwrite( m_vecVerts[0], len( float ), m_vecVerts.size(), pFile ) == m_vecVerts.size()
        if bOk and not m_vecTris.empty():
            bOk = fwrite( m_vecTris[0], len( uint32_t ), m_vecTris.size(), pFile ) == m_vecTris.size()
        if bOk and not m_vecCellStart.empty():
            bOk = fwrite( m_vecCellStart[0], len( uint32_t ), m_vecCellStart.size(), pFile ) == m_vecCellStart.size()
        if bOk and not m_vecCellTris.empty():
            bOk = fwrite( m_vecCellTris[0], len( uint32_t ), m_vecCellTris.size(), pFile ) == m_vecCellTris.size()
        if fclose( pFile ) != 0:
            bOk = False
        if not bOk:
            strError = "write failed " + strFile
        return bOk

    # Closest point of a 2D triangle to p (x,z). Returns squared distance; u,v,w barycentric of the closest point.
    def ClosestOnTri2D(a, b, c, px, pz, u, v, w) -> "float":
        # Inside test with barycentric coordinates
        v0x = b[0] - a[0], v0z = b[2] - a[2]
        v1x = c[0] - a[0], v1z = c[2] - a[2]
        v2x = px - a[0], v2z = pz - a[2]
        den = v0x * v1z - v1x * v0z
        if fabsf( den ) > 1e-12:
            bb = ( v2x * v1z - v1x * v2z ) / den
            cc = ( v0x * v2z - v2x * v0z ) / den
            eps = 1e-5
            if bb >= -eps and cc >= -eps and bb + cc <= 1. + eps:
                v = bb
                w = cc
                u = 1. - bb - cc
                return 0.
        # Closest point on the three edges
        P = [ a, b, c ]
        best = FLT_MAX
        for e in range(0, 3):
            s = P[e]
            t = P[( e + 1 ) % 3]
            dx = t[0] - s[0], dz = t[2] - s[2]
            len2 = dx * dx + dz * dz
            k = len2 > 1e-12 ? ( ( px - s[0] ) * dx + ( pz - s[2] ) * dz ) / len2 : 0.
            k = k < 0. ? 0. : ( k > 1. ? 1. : k )
            qx = s[0] + dx * k - px, qz = s[2] + dz * k - pz
            d2 = qx * qx + qz * qz
            if d2 < best:
                best = d2
                bw = [ 0., 0., 0. ]
                bw[e] = 1. - k
                bw[( e + 1 ) % 3] = k
                u = bw[0]
                v = bw[1]
                w = bw[2]
        return best

    def PositionNear(self, x, y, z, fHoriz, fVert, vOut, puiTri) -> "bool":
        if m_sHeader.uiTriCount == 0:
            return False
        if fHoriz < 0.:
            fHoriz = 0.

        cs = m_sHeader.fGridCellSize
        bmin = m_sHeader.afBMin
        gx0 = floorf( ( x - fHoriz - bmin[0] ) / cs )
        gx1 = floorf( ( x + fHoriz - bmin[0] ) / cs )
        gz0 = floorf( ( z - fHoriz - bmin[2] ) / cs )
        gz1 = floorf( ( z + fHoriz - bmin[2] ) / cs )
        gx0 = std.max( gx0, 0 ); gz0 = std.max( gz0, 0 )
        gx1 = std.min( gx1, m_sHeader.uiGridW - 1 ); gz1 = std.min( gz1, m_sHeader.uiGridH - 1 )
        if gx0 > gx1 or gz0 > gz1:
            return False

        fHoriz2 = fHoriz * fHoriz + 1e-8
        bestD2 = FLT_MAX, bestDy = FLT_MAX
        vBest: "Vec3" = None
        uiBestTri = 0xffffffff

        # Pass 1: only the cell of (x,z). Every triangle that contains the point is registered there,
        # and a containing triangle (distance 0) always beats any other, so most queries (positions
        # on the ground) end here. Pass 2: the whole horizontal range.
        cx = floorf( ( x - bmin[0] ) / cs ), cz = floorf( ( z - bmin[2] ) / cs )
        bInGrid = cx >= 0 and cz >= 0 and cx < m_sHeader.uiGridW and cz < m_sHeader.uiGridH
        for nPass in range(bInGrid ? 0 : 1, 2):
            if nPass == 1 and uiBestTri != 0xffffffff and bestD2 <= 0.:
                break
            pz0 = nPass == 0 ? cz : gz0, pz1 = nPass == 0 ? cz : gz1
            px0 = nPass == 0 ? cx : gx0, px1 = nPass == 0 ? cx : gx1
            for gz in range(pz0, pz1 + 1):
                for gx in range(px0, px1 + 1):
                    nCell = gz * m_sHeader.uiGridW + gx
                    for r in range(m_vecCellStart[nCell], m_vecCellStart[nCell + 1]):
                        t = m_vecCellTris[r]
                        a = &m_vecVerts[m_vecTris[t * 3 + 0] * 3]
                        b = &m_vecVerts[m_vecTris[t * 3 + 1] * 3]
                        c = &m_vecVerts[m_vecTris[t * 3 + 2] * 3]
                        float u, v, w
                        d2 = ClosestOnTri2D( a, b, c, x, z, u, v, w )
                        if d2 > fHoriz2 or d2 > bestD2 + 1e-6:
                            continue
                        hy = a[1] * u + b[1] * v + c[1] * w
                        dy = fabsf( hy - y )
                        if dy > fVert:
                            continue
                        # Square horizontal range (PathEngine ranges are per axis)
                        qx = a[0] * u + b[0] * v + c[0] * w
                        qz = a[2] * u + b[2] * v + c[2] * w
                        if fabsf( qx - x ) > fHoriz + 1e-4 or fabsf( qz - z ) > fHoriz + 1e-4:
                            continue
                        if d2 < bestD2 - 1e-6 or dy < bestDy:
                            bestD2 = d2
                            bestDy = dy
                            vBest = Vec3( d2 == 0. ? x : qx, hy, d2 == 0. ? z : qz )
                            uiBestTri = t

        if uiBestTri == 0xffffffff:
            return False
        vOut = vBest
        if puiTri:
            *puiTri = uiBestTri
        return True


    #////////////////////////////////////////////////////////////////////////
    # RadiusMesh
    #////////////////////////////////////////////////////////////////////////

    # Recast 1.6.0 can emit a ground polygon with an empty detail mesh ("Walk towards polygon center failed").
    # dtNavMesh::closestPointOnPoly then dereferences NULL (closestPointOnDetailEdges) when a query lands on it,
    # which crashed the GameServer on world 506. Such polygons get flags 0, so no dtQueryFilter accepts them:
    # queries never reach them, and old data cannot crash the server.
    def DisablePolysWithoutDetail(pNavMesh, tileRef) -> "int":
        pTile = pNavMesh.getTileByRef( tileRef )
        if None == pTile or None == pTile.header:
            return 0
        base = pNavMesh.getPolyRefBase( pTile )
        nDisabled = 0
        for i in range(0, pTile.header.polyCount):
            poly = pTile.polys[i]
            if poly.getType() != DT_POLYTYPE_GROUND or poly.flags == 0:
                continue
            if None != pTile.detailMeshes and i < pTile.header.detailMeshCount and pTile.detailMeshes[i].triCount > 0:
                continue
            pNavMesh.setPolyFlags( base | i, 0 )
            nDisabled += 1
        return nDisabled

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pNavMesh( NULL )
        def m_uiRadiusCm() -> ",":
            def m_nBytes() -> ",":
                pass  # TODO(snake): port the rest of this

    def __del__(self):
        if m_pNavMesh:
            dtFreeNavMesh( m_pNavMesh )

    def Load(self, strFile, strError) -> "bool":
        pFile = NaviDtOpenFile( strFile.c_str(), "rb" )
        if None == pFile:
            strError = "can not open " + strFile
            return False

        sHeader: "sNAVI_DT_NAVMESH_HEADER" = None
        if fread( sHeader, len( sHeader ), 1, pFile ) != 1 or sHeader.uiMagic != NAVI_DT_MAGIC_NAVMESH or sHeader.uiVersion != NAVI_DT_FORMAT_VERSION:
            fclose( pFile )
            strError = "bad navmesh header " + strFile
            return False

        sParams: "dtNavMeshParams" = None
        memcpy( sParams.orig, sHeader.afOrig, len( sParams.orig ) )
        sParams.tileWidth = sHeader.fTileWidth
        sParams.tileHeight = sHeader.fTileHeight
        sParams.maxTiles = sHeader.nMaxTiles
        sParams.maxPolys = sHeader.nMaxPolys

        m_pNavMesh = dtAllocNavMesh()
        if None == m_pNavMesh or dtStatusFailed( m_pNavMesh.init( sParams ) ):
            fclose( pFile )
            strError = "navmesh init failed " + strFile
            return False

        m_uiRadiusCm = sHeader.uiRadiusCm
        m_nBytes = 0
        nNoDetail = 0
        for i in range(0, sHeader.uiTileCount):
            sTile: "sNAVI_DT_NAVMESH_TILE" = None
            if fread( sTile, len( sTile ), 1, pFile ) != 1 or sTile.uiDataSize == 0 or sTile.uiDataSize > ( 256 << 20 ):
                fclose( pFile )
                strError = "bad tile record " + strFile
                return False
            pData = dtAlloc( sTile.uiDataSize, DT_ALLOC_PERM )
            if None == pData or fread( pData, 1, sTile.uiDataSize, pFile ) != sTile.uiDataSize:
                if pData:
                    dtFree( pData )
                fclose( pFile )
                strError = "short tile data " + strFile
                return False
            # Detour writes links into the tile data, so it must be a private writable copy (no read-only mmap).
            tileRef = 0
            if dtStatusFailed( m_pNavMesh.addTile( pData, sTile.uiDataSize, DT_TILE_FREE_DATA, 0, tileRef ) ):
                dtFree( pData )
                fclose( pFile )
                strError = "addTile failed " + strFile
                return False
            nNoDetail += DisablePolysWithoutDetail( m_pNavMesh, tileRef )
            m_nBytes += sTile.uiDataSize
        fclose( pFile )
        if nNoDetail > 0:
            Log( "[NAVI][DETOUR] %s: %d polygon(s) without detail triangles disabled (re-bake with the current NaviBake)", strFile.c_str(), nNoDetail )
        return True


    #////////////////////////////////////////////////////////////////////////
    # Per-thread query
    #////////////////////////////////////////////////////////////////////////

    class Anonymous:  # namespace (namespaces are just classes if you squint)
        NAVI_DT_QUERY_NODES = 8192

        @dataclass  # was a struct
        class sTHREAD_QUERY:
            self.pQuery: "dtNavMeshQuery" = None
            self.pBound: "dtNavMesh" = None

            def __init__(self, NULL):
                pass
            def __del__(self):
                if dtFreeNavMeshQuery( pQuery )

    def GetThreadQuery(pNavMesh) -> "dtNavMeshQuery":
        # One dtNavMeshQuery per thread, re-bound when the thread queries another navmesh.
        # init() keeps the node pool when maxNodes does not grow, so re-binding is cheap.
        static thread_local sTHREAD_QUERY s_sQuery
        if None == pNavMesh:
            return None
        if None == s_sQuery.pQuery:
            s_sQuery.pQuery = dtAllocNavMeshQuery()
            if None == s_sQuery.pQuery:
                return None
        if s_sQuery.pBound != pNavMesh:
            if dtStatusFailed( s_sQuery.pQuery.init( pNavMesh, NAVI_DT_QUERY_NODES ) ):
                s_sQuery.pBound = None
                return None
            s_sQuery.pBound = pNavMesh
        return s_sQuery.pQuery


    #////////////////////////////////////////////////////////////////////////
    # WorldData
    #////////////////////////////////////////////////////////////////////////

    def __init__(self):
        super().__init__()  # was a C++ initializer list: pGround( NULL )
        def bGroundFailed(false) -> ",":
            memset( sInfo, 0, len( sInfo ) )
            for i in range(0, NAVI_DT_MAX_RADIUS_CLASSES):
                apRadius[i] = None
                abRadiusFailed[i] = False

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_nLoadedBytes( 0 )
        memset( m_sHeader, 0, len( m_sHeader ) )

    def __del__(self):
        for d in :map<uint32_t, sGROUP_SLOT*>.iterator it = m_mapGroups.begin(); it != m_mapGroups.end(); it += 1:
            pSlot = it.second
            del pSlot.pGround.load()
            for i in range(0, NAVI_DT_MAX_RADIUS_CLASSES):
                del pSlot.apRadius[i].load()
            del pSlot
        m_mapGroups.clear()

    def Open(self, strFolder, strError) -> "bool":
        m_strFolder = strFolder
        list vecData
        if not ReadWholeFile( JoinPath( strFolder, NAVI_DT_INDEX_FILE_NAME ), vecData, strError ):
            return False

        p = vecData.empty() ? None : vecData[0]
        pEnd = p + vecData.size()
        if not ReadPod( p, pEnd, m_sHeader ) or m_sHeader.uiMagic != NAVI_DT_MAGIC_INDEX or m_sHeader.uiVersion != NAVI_DT_FORMAT_VERSION or m_sHeader.uiRadiusCount > NAVI_DT_MAX_RADIUS_CLASSES:
            strError = "bad index header in " + strFolder
            return False
        for i in range(0, m_sHeader.uiGroupCount):
            sGroup: "sNAVI_DT_INDEX_GROUP" = None
            if not ReadPod( p, pEnd, sGroup ):
                strError = "truncated index in " + strFolder
                return False
            pSlot = sGROUP_SLOT
            pSlot.sInfo = sGroup
            if not m_mapGroups.insert( std.make_pair( sGroup.uiGroupID, pSlot ) ).second:
                del pSlot
        return True

    def GetGroupIDs(self, vecOut) -> None:
        vecOut.clear()
        for d in :map<uint32_t, sGROUP_SLOT*>.const_iterator it = m_mapGroups.begin(); it != m_mapGroups.end(); it += 1:
            vecOut.push_back( it.first )

    def GetGroupInfo(self, uiGroupID) -> "sNAVI_DT_INDEX_GROUP":
        dict.const_iterator it = m_mapGroups.find( uiGroupID )
        return it == m_mapGroups.end() ? None : it.second.sInfo

    def GetRadiusIndex(self, fRadius) -> "int":
        nCm = floorf( fRadius * 100. + 0.5 )
        for i in range(0, m_sHeader.uiRadiusCount):
            if m_sHeader.auiRadiusCm[i] == nCm:
                return i
        return -1

    def GetGround(self, uiGroupID) -> "GroundMesh":
        dict.const_iterator it = m_mapGroups.find( uiGroupID )
        if it == m_mapGroups.end():
            return None
        pSlot = it.second
        pGround = pSlot.pGround.load( std.memory_order_acquire )
        if pGround or pSlot.bGroundFailed.load():
            return pGround

        std.lock_guard<std.mutex> lock( m_mtxLoad )
        pGround = pSlot.pGround.load( std.memory_order_acquire )
        if pGround or pSlot.bGroundFailed.load():
            return pGround

        pNew = GroundMesh
        strError: "str" = None
        if not pNew.Load( JoinPath( m_strFolder, GroundFileName( uiGroupID ) ), strError ):
            Log( "[NAVI][DETOUR] world %u group %u: ground load failed: %s", m_sHeader.uiWorldID, uiGroupID, strError.c_str() )
            del pNew
            pSlot.bGroundFailed = True
            return None
        m_nLoadedBytes += pNew.GetMemoryBytes()
        pSlot.pGround.store( pNew, std.memory_order_release )
        return pNew

    def GetRadius(self, uiGroupID, nRadius) -> "RadiusMesh":
        if nRadius < 0 or nRadius >= m_sHeader.uiRadiusCount:
            return None
        dict.const_iterator it = m_mapGroups.find( uiGroupID )
        if it == m_mapGroups.end():
            return None
        pSlot = it.second
        if pSlot.sInfo.auiTileCount[nRadius] == 0:
            return None  # nothing walkable for this agent size
        pMesh = pSlot.apRadius[nRadius].load( std.memory_order_acquire )
        if pMesh or pSlot.abRadiusFailed[nRadius].load():
            return pMesh

        std.lock_guard<std.mutex> lock( m_mtxLoad )
        pMesh = pSlot.apRadius[nRadius].load( std.memory_order_acquire )
        if pMesh or pSlot.abRadiusFailed[nRadius].load():
            return pMesh

        pNew = RadiusMesh
        strError: "str" = None
        if not pNew.Load( JoinPath( m_strFolder, NavMeshFileName( uiGroupID, m_sHeader.auiRadiusCm[nRadius] ) ), strError ):
            Log( "[NAVI][DETOUR] world %u group %u radius %u: navmesh load failed: %s", m_sHeader.uiWorldID, uiGroupID, m_sHeader.auiRadiusCm[nRadius], strError.c_str() )
            del pNew
            pSlot.abRadiusFailed[nRadius] = True
            return None
        m_nLoadedBytes += pNew.GetMemoryBytes()
        pSlot.apRadius[nRadius].store( pNew, std.memory_order_release )
        return pNew

    def LoadAll(self, strError) -> "bool":
        bOk = True
        for d in :map<uint32_t, sGROUP_SLOT*>.iterator it = m_mapGroups.begin(); it != m_mapGroups.end(); it += 1:
            if None == GetGround( it.first ):
                bOk = False
                strError = "ground of group failed"
            for r in range(0, m_sHeader.uiRadiusCount):
                if it.second.sInfo.auiTileCount[r] and None == GetRadius( it.first, r ):
                    bOk = False
                    strError = "navmesh of group failed"
        return bOk

    def GroundHeightAt(self, pGround, x, y, z, fFallback) -> "float":
        v: "Vec3" = None
        if pGround and ( pGround.PositionNear( x, y, z, 0., 3., v ) or pGround.PositionNear( x, y, z, 0.1, 50., v ) ):
            return v.y
        return fFallback

    def GroundNear(self, uiGroupID, vPos, fHoriz, fVert, vOut) -> "bool":
        pGround = GetGround( uiGroupID )
        if None == pGround:
            return False
        return pGround.PositionNear( vPos.x, vPos.y, vPos.z, fHoriz, fVert, vOut )

    class Anonymous:  # namespace (namespaces are just classes if you squint)
        # Vertical half extent used to find a navmesh polygon under a ground position.
        # The navmesh follows the ground within the detail error; a few metres keeps other floors out.
        NAVI_DT_POLY_VERT_EXTENT = 2.5
        # A ground position counts as "on the navmesh" when the closest navmesh point is this close (XZ).
        NAVI_DT_ON_MESH_TOLERANCE = 0.05

        def Dist2DSqr(a, b) -> "float":
            dx = a[0] - b[0], dz = a[2] - b[2]
            return dx * dx + dz * dz

    def IsFree(self, uiGroupID, nRadius, vGround) -> "bool":
        pMesh = GetRadius( uiGroupID, nRadius )
        if None == pMesh:
            return False
        pQuery = GetThreadQuery( pMesh.GetNavMesh() )
        if None == pQuery:
            return False
        filter: "dtQueryFilter" = None
        center = [ vGround.x, vGround.y, vGround.z ]
        ext = [ NAVI_DT_ON_MESH_TOLERANCE * 2., NAVI_DT_POLY_VERT_EXTENT, NAVI_DT_ON_MESH_TOLERANCE * 2. ]
        ref = 0
        nearest = [None] * 3  # was float[3]
        if dtStatusFailed( pQuery.findNearestPoly( center, ext, filter, ref, nearest ) ) or ref == 0:
            return False
        return Dist2DSqr( center, nearest ) <= NAVI_DT_ON_MESH_TOLERANCE * NAVI_DT_ON_MESH_TOLERANCE

    def ClosestFree(self, uiGroupID, nRadius, vGround, fMaxDist, vOut) -> "bool":
        pMesh = GetRadius( uiGroupID, nRadius )
        if None == pMesh:
            return False
        pQuery = GetThreadQuery( pMesh.GetNavMesh() )
        if None == pQuery:
            return False
        filter: "dtQueryFilter" = None
        center = [ vGround.x, vGround.y, vGround.z ]
        fHalf = std.max( fMaxDist, NAVI_DT_ON_MESH_TOLERANCE * 2. )
        ext = [ fHalf, std.max( NAVI_DT_POLY_VERT_EXTENT, fHalf * 0.75 ), fHalf ]
        ref = 0
        nearest = [None] * 3  # was float[3]
        if dtStatusFailed( pQuery.findNearestPoly( center, ext, filter, ref, nearest ) ) or ref == 0:
            return False
        if Dist2DSqr( center, nearest ) > ( fMaxDist + 0.01 ) * ( fMaxDist + 0.01 ):
            return False
        vOut = Vec3( nearest[0], GroundHeightAt( GetGround( uiGroupID ), nearest[0], nearest[1], nearest[2], nearest[1] ), nearest[2] )
        return True

    def Raycast(self, uiGroupID, nRadius, vSrc, vDest, vHit) -> "eRAY_RESULT":
        pMesh = GetRadius( uiGroupID, nRadius )
        if None == pMesh:
            return eRAY_FAILED
        pQuery = GetThreadQuery( pMesh.GetNavMesh() )
        if None == pQuery:
            return eRAY_FAILED
        pGround = GetGround( uiGroupID )

        filter: "dtQueryFilter" = None
        start = [ vSrc.x, vSrc.y, vSrc.z ]
        ext = [ NAVI_DT_ON_MESH_TOLERANCE * 2., NAVI_DT_POLY_VERT_EXTENT, NAVI_DT_ON_MESH_TOLERANCE * 2. ]
        startRef = 0
        nearest = [None] * 3  # was float[3]
        if dtStatusFailed( pQuery.findNearestPoly( start, ext, filter, startRef, nearest ) ) or startRef == 0 or Dist2DSqr( start, nearest ) > NAVI_DT_ON_MESH_TOLERANCE * NAVI_DT_ON_MESH_TOLERANCE:
            # The agent already overlaps an obstacle or the mesh edge: PathEngine reports a collision right away.
            vHit = vSrc
            return eRAY_COL

        end = [ vDest.x, nearest[1], vDest.z ]
        t = 0.
        hitNormal = [None] * 3  # was float[3]
        path = [None] * 256  # was dtPolyRef[256]
        nPath = 0
        if dtStatusFailed( pQuery.raycast( startRef, nearest, end, filter, t, hitNormal, path, nPath, 256 ) ):
            return eRAY_FAILED

        if t >= 1.:  # FLT_MAX: the end was reached
            vHit = vDest
            return eRAY_NO_COL

        hx = start[0] + ( end[0] - start[0] ) * t
        hz = start[2] + ( end[2] - start[2] ) * t
        vHit = Vec3( hx, GroundHeightAt( pGround, hx, vSrc.y, hz, vSrc.y ), hz )
        return eRAY_COL

    def FindPath(self, uiGroupID, nRadius, vSrc, vDest, vecOut) -> "bool":
        pMesh = GetRadius( uiGroupID, nRadius )
        if None == pMesh:
            return False
        pQuery = GetThreadQuery( pMesh.GetNavMesh() )
        if None == pQuery:
            return False
        pGround = GetGround( uiGroupID )

        filter: "dtQueryFilter" = None
        ext = [ NAVI_DT_ON_MESH_TOLERANCE * 2., NAVI_DT_POLY_VERT_EXTENT, NAVI_DT_ON_MESH_TOLERANCE * 2. ]
        start = [ vSrc.x, vSrc.y, vSrc.z ]
        goal = [ vDest.x, vDest.y, vDest.z ]
        startRef = 0, endRef = 0
        float startPt[3], endPt[3]
        if dtStatusFailed( pQuery.findNearestPoly( start, ext, filter, startRef, startPt ) ) or startRef == 0 or Dist2DSqr( start, startPt ) > NAVI_DT_ON_MESH_TOLERANCE * NAVI_DT_ON_MESH_TOLERANCE:
            return False  # PathEngine: no path from an obstructed start
        if dtStatusFailed( pQuery.findNearestPoly( goal, ext, filter, endRef, endPt ) ) or endRef == 0 or Dist2DSqr( goal, endPt ) > NAVI_DT_ON_MESH_TOLERANCE * NAVI_DT_ON_MESH_TOLERANCE:
            return False

        MAX_POLYS = 2048
        static thread_local dtPolyRef s_aPolys[MAX_POLYS]
        nPolys = 0
        status = pQuery.findPath( startRef, endRef, startPt, endPt, filter, s_aPolys, nPolys, MAX_POLYS )
        if dtStatusFailed( status ) or nPolys <= 0 or s_aPolys[nPolys - 1] != endRef:
            return False  # partial path = goal not reachable (PathEngine returns no path)

        MAX_POINTS = 512
        static thread_local float s_afPoints[MAX_POINTS * 3]
        nPoints = 0
        if dtStatusFailed( pQuery.findStraightPath( startPt, endPt, s_aPolys, nPolys, s_afPoints, None, None, nPoints, MAX_POINTS, 0 ) ) or nPoints <= 0:
            return False

        vecOut.clear()
        vecOut.reserve( nPoints )
        for i in range(0, nPoints):
            p = &s_afPoints[i * 3]
            vecOut.push_back( Vec3( p[0], GroundHeightAt( pGround, p[0], p[1], p[2], p[1] ), p[2] ) )
        # Start and goal on the same spot: Detour gives one point; callers (like PathEngine's) get both ends
        if vecOut.size() == 1:
            vecOut.push_back( Vec3( endPt[0], GroundHeightAt( pGround, endPt[0], endPt[1], endPt[2], endPt[1] ), endPt[2] ) )
        return True

# namespace NaviDt

# #endif	// NTL_NAVI_DETOUR_CORE_BUILD
