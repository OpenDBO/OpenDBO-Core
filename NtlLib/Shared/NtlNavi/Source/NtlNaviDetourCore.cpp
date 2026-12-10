// No precompiled header: this file only needs std + Detour (also built by the bake tool and the harness).
// Compiles to nothing when Recast/Detour is not available (third_party/recastnavigation-1.6.0 missing).
#if defined(__has_include)
	#if __has_include("DetourNavMesh.h")
		#define NTL_NAVI_DETOUR_CORE_BUILD 1
	#endif
#endif

#ifdef NTL_NAVI_DETOUR_CORE_BUILD

#include "NtlNaviDetourCore.h"

#include <stdio.h>
#include <stdarg.h>
#include <string.h>
#include <math.h>
#include <float.h>
#include <algorithm>

#include "DetourNavMesh.h"
#include "DetourNavMeshQuery.h"
#include "DetourAlloc.h"
#include "DetourCommon.h"


namespace NaviDt
{

// fopen without the MSVC deprecation warning (warnings are errors in the server projects)
static FILE* NaviDtOpenFile( const char* pszPath, const char* pszMode )
{
#ifdef _MSC_VER
	FILE* pFile = NULL;
	return fopen_s( &pFile, pszPath, pszMode ) == 0 ? pFile : NULL;
#else
	return fopen( pszPath, pszMode );
#endif
}

//////////////////////////////////////////////////////////////////////////
// Log
//////////////////////////////////////////////////////////////////////////

static LogFn g_pfnLog = NULL;

void SetLogger( LogFn pfnLog )
{
	g_pfnLog = pfnLog;
}

void Log( const char* pszFormat, ... )
{
	if ( NULL == g_pfnLog )
		return;
	char szBuf[1024];
	va_list args;
	va_start( args, pszFormat );
	vsnprintf( szBuf, sizeof( szBuf ), pszFormat, args );
	va_end( args );
	szBuf[sizeof( szBuf ) - 1] = '\0';
	g_pfnLog( szBuf );
}


//////////////////////////////////////////////////////////////////////////
// File helpers
//////////////////////////////////////////////////////////////////////////

std::string JoinPath( const std::string& strDir, const std::string& strName )
{
	if ( strDir.empty() )
		return strName;
	char c = strDir[strDir.size() - 1];
	if ( c == '/' || c == '\\' )
		return strDir + strName;
	return strDir + "/" + strName;
}

std::string GroundFileName( uint32_t uiGroupID )
{
	char szBuf[64];
	snprintf( szBuf, sizeof( szBuf ), "%u.%s", uiGroupID, NAVI_DT_GROUND_EXT );
	return szBuf;
}

std::string NavMeshFileName( uint32_t uiGroupID, uint32_t uiRadiusCm )
{
	char szBuf[64];
	snprintf( szBuf, sizeof( szBuf ), "%u_%u.%s", uiGroupID, uiRadiusCm, NAVI_DT_NAVMESH_EXT );
	return szBuf;
}

static bool ReadWholeFile( const std::string& strFile, std::vector<unsigned char>& vecOut, std::string& strError )
{
	FILE* pFile = NaviDtOpenFile( strFile.c_str(), "rb" );
	if ( NULL == pFile )
	{
		strError = "can not open " + strFile;
		return false;
	}
	fseek( pFile, 0, SEEK_END );
	long lSize = ftell( pFile );
	fseek( pFile, 0, SEEK_SET );
	if ( lSize < 0 )
	{
		fclose( pFile );
		strError = "can not size " + strFile;
		return false;
	}
	vecOut.resize( (size_t)lSize );
	size_t nRead = lSize > 0 ? fread( &vecOut[0], 1, (size_t)lSize, pFile ) : 0;
	fclose( pFile );
	if ( nRead != (size_t)lSize )
	{
		strError = "short read " + strFile;
		return false;
	}
	return true;
}

template <class T> static bool ReadPod( const unsigned char*& p, const unsigned char* pEnd, T& out )
{
	if ( (size_t)( pEnd - p ) < sizeof( T ) )
		return false;
	memcpy( &out, p, sizeof( T ) );
	p += sizeof( T );
	return true;
}

template <class T> static bool ReadArray( const unsigned char*& p, const unsigned char* pEnd, std::vector<T>& out, size_t nCount )
{
	if ( nCount > ( (size_t)( pEnd - p ) ) / sizeof( T ) )
		return false;
	out.resize( nCount );
	if ( nCount )
		memcpy( &out[0], p, nCount * sizeof( T ) );
	p += nCount * sizeof( T );
	return true;
}


//////////////////////////////////////////////////////////////////////////
// GroundMesh
//////////////////////////////////////////////////////////////////////////

GroundMesh::GroundMesh( void )
{
	memset( &m_sHeader, 0, sizeof( m_sHeader ) );
}

size_t GroundMesh::GetMemoryBytes( void ) const
{
	return m_vecVerts.size() * sizeof( float ) + ( m_vecTris.size() + m_vecCellStart.size() + m_vecCellTris.size() ) * sizeof( uint32_t );
}

bool GroundMesh::Load( const std::string& strFile, std::string& strError )
{
	std::vector<unsigned char> vecData;
	if ( !ReadWholeFile( strFile, vecData, strError ) )
		return false;
	if ( !LoadFromMemory( vecData.empty() ? NULL : &vecData[0], vecData.size(), strError ) )
	{
		strError += " (" + strFile + ")";
		return false;
	}
	return true;
}

bool GroundMesh::LoadFromMemory( const unsigned char* pData, size_t nSize, std::string& strError )
{
	const unsigned char* p = pData;
	const unsigned char* pEnd = pData + nSize;
	if ( !ReadPod( p, pEnd, m_sHeader ) || m_sHeader.uiMagic != NAVI_DT_MAGIC_GROUND || m_sHeader.uiVersion != NAVI_DT_FORMAT_VERSION )
	{
		strError = "bad ground header";
		return false;
	}
	size_t nCells = (size_t)m_sHeader.uiGridW * m_sHeader.uiGridH;
	if ( !ReadArray( p, pEnd, m_vecVerts, (size_t)m_sHeader.uiVertCount * 3 ) ||
		 !ReadArray( p, pEnd, m_vecTris, (size_t)m_sHeader.uiTriCount * 3 ) ||
		 !ReadArray( p, pEnd, m_vecCellStart, nCells + 1 ) ||
		 !ReadArray( p, pEnd, m_vecCellTris, (size_t)m_sHeader.uiGridRefCount ) )
	{
		strError = "truncated ground data";
		return false;
	}
	// Validate indices once so queries never check them
	for ( size_t i = 0; i < m_vecTris.size(); ++i )
		if ( m_vecTris[i] >= m_sHeader.uiVertCount ) { strError = "ground vertex index out of range"; return false; }
	for ( size_t i = 0; i < m_vecCellTris.size(); ++i )
		if ( m_vecCellTris[i] >= m_sHeader.uiTriCount ) { strError = "ground grid index out of range"; return false; }
	for ( size_t i = 0; i < nCells; ++i )
		if ( m_vecCellStart[i] > m_vecCellStart[i + 1] || m_vecCellStart[i + 1] > m_sHeader.uiGridRefCount ) { strError = "bad ground grid"; return false; }
	if ( m_sHeader.fGridCellSize <= 0.f ) { strError = "bad ground grid cell size"; return false; }
	return true;
}

void GroundMesh::Build( uint32_t uiGroupID, const std::vector<float>& vecVerts, const std::vector<uint32_t>& vecTris, float fGridCellSize )
{
	memset( &m_sHeader, 0, sizeof( m_sHeader ) );
	m_sHeader.uiMagic = NAVI_DT_MAGIC_GROUND;
	m_sHeader.uiVersion = NAVI_DT_FORMAT_VERSION;
	m_sHeader.uiGroupID = uiGroupID;
	m_sHeader.uiVertCount = (uint32_t)( vecVerts.size() / 3 );
	m_sHeader.uiTriCount = (uint32_t)( vecTris.size() / 3 );
	m_sHeader.fGridCellSize = fGridCellSize;
	m_vecVerts = vecVerts;
	m_vecTris = vecTris;

	float bmin[3] = { FLT_MAX, FLT_MAX, FLT_MAX }, bmax[3] = { -FLT_MAX, -FLT_MAX, -FLT_MAX };
	for ( size_t i = 0; i + 2 < vecVerts.size(); i += 3 )
		for ( int k = 0; k < 3; ++k )
		{
			bmin[k] = std::min( bmin[k], vecVerts[i + k] );
			bmax[k] = std::max( bmax[k], vecVerts[i + k] );
		}
	if ( vecVerts.empty() )
	{
		for ( int k = 0; k < 3; ++k ) bmin[k] = bmax[k] = 0.f;
	}
	memcpy( m_sHeader.afBMin, bmin, sizeof( bmin ) );
	memcpy( m_sHeader.afBMax, bmax, sizeof( bmax ) );

	uint32_t w = (uint32_t)( ( bmax[0] - bmin[0] ) / fGridCellSize ) + 1;
	uint32_t h = (uint32_t)( ( bmax[2] - bmin[2] ) / fGridCellSize ) + 1;
	m_sHeader.uiGridW = w;
	m_sHeader.uiGridH = h;

	std::vector<uint32_t> vecCount( (size_t)w * h, 0 );
	std::vector<uint32_t> vecRange;	// per tri: x0,z0,x1,z1
	vecRange.resize( (size_t)m_sHeader.uiTriCount * 4 );
	for ( uint32_t t = 0; t < m_sHeader.uiTriCount; ++t )
	{
		float tmin[2] = { FLT_MAX, FLT_MAX }, tmax[2] = { -FLT_MAX, -FLT_MAX };
		for ( int j = 0; j < 3; ++j )
		{
			const float* v = &vecVerts[vecTris[t * 3 + j] * 3];
			tmin[0] = std::min( tmin[0], v[0] ); tmax[0] = std::max( tmax[0], v[0] );
			tmin[1] = std::min( tmin[1], v[2] ); tmax[1] = std::max( tmax[1], v[2] );
		}
		uint32_t x0 = (uint32_t)std::max( 0.f, ( tmin[0] - bmin[0] ) / fGridCellSize );
		uint32_t z0 = (uint32_t)std::max( 0.f, ( tmin[1] - bmin[2] ) / fGridCellSize );
		uint32_t x1 = std::min( w - 1, (uint32_t)std::max( 0.f, ( tmax[0] - bmin[0] ) / fGridCellSize ) );
		uint32_t z1 = std::min( h - 1, (uint32_t)std::max( 0.f, ( tmax[1] - bmin[2] ) / fGridCellSize ) );
		x0 = std::min( x0, w - 1 ); z0 = std::min( z0, h - 1 );
		vecRange[t * 4 + 0] = x0; vecRange[t * 4 + 1] = z0; vecRange[t * 4 + 2] = x1; vecRange[t * 4 + 3] = z1;
		for ( uint32_t z = z0; z <= z1; ++z )
			for ( uint32_t x = x0; x <= x1; ++x )
				vecCount[(size_t)z * w + x]++;
	}
	m_vecCellStart.assign( (size_t)w * h + 1, 0 );
	for ( size_t i = 0; i < vecCount.size(); ++i )
		m_vecCellStart[i + 1] = m_vecCellStart[i] + vecCount[i];
	m_sHeader.uiGridRefCount = m_vecCellStart.back();
	m_vecCellTris.assign( m_sHeader.uiGridRefCount, 0 );
	std::vector<uint32_t> vecFill( m_vecCellStart.begin(), m_vecCellStart.end() - 1 );
	for ( uint32_t t = 0; t < m_sHeader.uiTriCount; ++t )
		for ( uint32_t z = vecRange[t * 4 + 1]; z <= vecRange[t * 4 + 3]; ++z )
			for ( uint32_t x = vecRange[t * 4 + 0]; x <= vecRange[t * 4 + 2]; ++x )
				m_vecCellTris[vecFill[(size_t)z * w + x]++] = t;
}

bool GroundMesh::Save( const std::string& strFile, std::string& strError ) const
{
	FILE* pFile = NaviDtOpenFile( strFile.c_str(), "wb" );
	if ( NULL == pFile )
	{
		strError = "can not create " + strFile;
		return false;
	}
	bool bOk = fwrite( &m_sHeader, sizeof( m_sHeader ), 1, pFile ) == 1;
	if ( bOk && !m_vecVerts.empty() )		bOk = fwrite( &m_vecVerts[0], sizeof( float ), m_vecVerts.size(), pFile ) == m_vecVerts.size();
	if ( bOk && !m_vecTris.empty() )		bOk = fwrite( &m_vecTris[0], sizeof( uint32_t ), m_vecTris.size(), pFile ) == m_vecTris.size();
	if ( bOk && !m_vecCellStart.empty() )	bOk = fwrite( &m_vecCellStart[0], sizeof( uint32_t ), m_vecCellStart.size(), pFile ) == m_vecCellStart.size();
	if ( bOk && !m_vecCellTris.empty() )	bOk = fwrite( &m_vecCellTris[0], sizeof( uint32_t ), m_vecCellTris.size(), pFile ) == m_vecCellTris.size();
	if ( fclose( pFile ) != 0 )
		bOk = false;
	if ( !bOk )
		strError = "write failed " + strFile;
	return bOk;
}

// Closest point of a 2D triangle to p (x,z). Returns squared distance; u,v,w barycentric of the closest point.
static float ClosestOnTri2D( const float* a, const float* b, const float* c, float px, float pz, float& u, float& v, float& w )
{
	// Inside test with barycentric coordinates
	float v0x = b[0] - a[0], v0z = b[2] - a[2];
	float v1x = c[0] - a[0], v1z = c[2] - a[2];
	float v2x = px - a[0], v2z = pz - a[2];
	float den = v0x * v1z - v1x * v0z;
	if ( fabsf( den ) > 1e-12f )
	{
		float bb = ( v2x * v1z - v1x * v2z ) / den;
		float cc = ( v0x * v2z - v2x * v0z ) / den;
		const float eps = 1e-5f;
		if ( bb >= -eps && cc >= -eps && bb + cc <= 1.f + eps )
		{
			v = bb; w = cc; u = 1.f - bb - cc;
			return 0.f;
		}
	}
	// Closest point on the three edges
	const float* P[3] = { a, b, c };
	float best = FLT_MAX;
	for ( int e = 0; e < 3; ++e )
	{
		const float* s = P[e];
		const float* t = P[( e + 1 ) % 3];
		float dx = t[0] - s[0], dz = t[2] - s[2];
		float len2 = dx * dx + dz * dz;
		float k = len2 > 1e-12f ? ( ( px - s[0] ) * dx + ( pz - s[2] ) * dz ) / len2 : 0.f;
		k = k < 0.f ? 0.f : ( k > 1.f ? 1.f : k );
		float qx = s[0] + dx * k - px, qz = s[2] + dz * k - pz;
		float d2 = qx * qx + qz * qz;
		if ( d2 < best )
		{
			best = d2;
			float bw[3] = { 0.f, 0.f, 0.f };
			bw[e] = 1.f - k;
			bw[( e + 1 ) % 3] = k;
			u = bw[0]; v = bw[1]; w = bw[2];
		}
	}
	return best;
}

bool GroundMesh::PositionNear( float x, float y, float z, float fHoriz, float fVert, Vec3& vOut, uint32_t* puiTri ) const
{
	if ( m_sHeader.uiTriCount == 0 )
		return false;
	if ( fHoriz < 0.f ) fHoriz = 0.f;

	const float cs = m_sHeader.fGridCellSize;
	const float* bmin = m_sHeader.afBMin;
	int gx0 = (int)floorf( ( x - fHoriz - bmin[0] ) / cs );
	int gx1 = (int)floorf( ( x + fHoriz - bmin[0] ) / cs );
	int gz0 = (int)floorf( ( z - fHoriz - bmin[2] ) / cs );
	int gz1 = (int)floorf( ( z + fHoriz - bmin[2] ) / cs );
	gx0 = std::max( gx0, 0 ); gz0 = std::max( gz0, 0 );
	gx1 = std::min( gx1, (int)m_sHeader.uiGridW - 1 ); gz1 = std::min( gz1, (int)m_sHeader.uiGridH - 1 );
	if ( gx0 > gx1 || gz0 > gz1 )
		return false;

	const float fHoriz2 = fHoriz * fHoriz + 1e-8f;
	float bestD2 = FLT_MAX, bestDy = FLT_MAX;
	Vec3 vBest;
	uint32_t uiBestTri = 0xffffffffu;

	// Pass 1: only the cell of (x,z). Every triangle that contains the point is registered there,
	// and a containing triangle (distance 0) always beats any other, so most queries (positions
	// on the ground) end here. Pass 2: the whole horizontal range.
	const int cx = (int)floorf( ( x - bmin[0] ) / cs ), cz = (int)floorf( ( z - bmin[2] ) / cs );
	const bool bInGrid = cx >= 0 && cz >= 0 && cx < (int)m_sHeader.uiGridW && cz < (int)m_sHeader.uiGridH;
	for ( int nPass = bInGrid ? 0 : 1; nPass < 2; ++nPass )
	{
	if ( nPass == 1 && uiBestTri != 0xffffffffu && bestD2 <= 0.f )
		break;
	const int pz0 = nPass == 0 ? cz : gz0, pz1 = nPass == 0 ? cz : gz1;
	const int px0 = nPass == 0 ? cx : gx0, px1 = nPass == 0 ? cx : gx1;
	for ( int gz = pz0; gz <= pz1; ++gz )
	{
		for ( int gx = px0; gx <= px1; ++gx )
		{
			size_t nCell = (size_t)gz * m_sHeader.uiGridW + gx;
			for ( uint32_t r = m_vecCellStart[nCell]; r < m_vecCellStart[nCell + 1]; ++r )
			{
				uint32_t t = m_vecCellTris[r];
				const float* a = &m_vecVerts[m_vecTris[t * 3 + 0] * 3];
				const float* b = &m_vecVerts[m_vecTris[t * 3 + 1] * 3];
				const float* c = &m_vecVerts[m_vecTris[t * 3 + 2] * 3];
				float u, v, w;
				float d2 = ClosestOnTri2D( a, b, c, x, z, u, v, w );
				if ( d2 > fHoriz2 || d2 > bestD2 + 1e-6f )
					continue;
				float hy = a[1] * u + b[1] * v + c[1] * w;
				float dy = fabsf( hy - y );
				if ( dy > fVert )
					continue;
				// Square horizontal range (PathEngine ranges are per axis)
				float qx = a[0] * u + b[0] * v + c[0] * w;
				float qz = a[2] * u + b[2] * v + c[2] * w;
				if ( fabsf( qx - x ) > fHoriz + 1e-4f || fabsf( qz - z ) > fHoriz + 1e-4f )
					continue;
				if ( d2 < bestD2 - 1e-6f || dy < bestDy )
				{
					bestD2 = d2;
					bestDy = dy;
					vBest = Vec3( d2 == 0.f ? x : qx, hy, d2 == 0.f ? z : qz );
					uiBestTri = t;
				}
			}
		}
	}
	}

	if ( uiBestTri == 0xffffffffu )
		return false;
	vOut = vBest;
	if ( puiTri )
		*puiTri = uiBestTri;
	return true;
}


//////////////////////////////////////////////////////////////////////////
// RadiusMesh
//////////////////////////////////////////////////////////////////////////

// Recast 1.6.0 can emit a ground polygon with an empty detail mesh ("Walk towards polygon center failed").
// dtNavMesh::closestPointOnPoly then dereferences NULL (closestPointOnDetailEdges) when a query lands on it,
// which crashed the GameServer on world 506. Such polygons get flags 0, so no dtQueryFilter accepts them:
// queries never reach them, and old data cannot crash the server.
static int DisablePolysWithoutDetail( dtNavMesh* pNavMesh, dtTileRef tileRef )
{
	const dtMeshTile* pTile = pNavMesh->getTileByRef( tileRef );
	if ( NULL == pTile || NULL == pTile->header )
		return 0;
	const dtPolyRef base = pNavMesh->getPolyRefBase( pTile );
	int nDisabled = 0;
	for ( int i = 0; i < pTile->header->polyCount; ++i )
	{
		const dtPoly& poly = pTile->polys[i];
		if ( poly.getType() != DT_POLYTYPE_GROUND || poly.flags == 0 )
			continue;
		if ( NULL != pTile->detailMeshes && i < pTile->header->detailMeshCount && pTile->detailMeshes[i].triCount > 0 )
			continue;
		pNavMesh->setPolyFlags( base | (dtPolyRef)i, 0 );
		++nDisabled;
	}
	return nDisabled;
}

RadiusMesh::RadiusMesh( void )
	: m_pNavMesh( NULL )
	, m_uiRadiusCm( 0 )
	, m_nBytes( 0 )
{
}

RadiusMesh::~RadiusMesh( void )
{
	if ( m_pNavMesh )
		dtFreeNavMesh( m_pNavMesh );
}

bool RadiusMesh::Load( const std::string& strFile, std::string& strError )
{
	FILE* pFile = NaviDtOpenFile( strFile.c_str(), "rb" );
	if ( NULL == pFile )
	{
		strError = "can not open " + strFile;
		return false;
	}

	sNAVI_DT_NAVMESH_HEADER sHeader;
	if ( fread( &sHeader, sizeof( sHeader ), 1, pFile ) != 1 || sHeader.uiMagic != NAVI_DT_MAGIC_NAVMESH || sHeader.uiVersion != NAVI_DT_FORMAT_VERSION )
	{
		fclose( pFile );
		strError = "bad navmesh header " + strFile;
		return false;
	}

	dtNavMeshParams sParams;
	memcpy( sParams.orig, sHeader.afOrig, sizeof( sParams.orig ) );
	sParams.tileWidth = sHeader.fTileWidth;
	sParams.tileHeight = sHeader.fTileHeight;
	sParams.maxTiles = sHeader.nMaxTiles;
	sParams.maxPolys = sHeader.nMaxPolys;

	m_pNavMesh = dtAllocNavMesh();
	if ( NULL == m_pNavMesh || dtStatusFailed( m_pNavMesh->init( &sParams ) ) )
	{
		fclose( pFile );
		strError = "navmesh init failed " + strFile;
		return false;
	}

	m_uiRadiusCm = sHeader.uiRadiusCm;
	m_nBytes = 0;
	int nNoDetail = 0;
	for ( uint32_t i = 0; i < sHeader.uiTileCount; ++i )
	{
		sNAVI_DT_NAVMESH_TILE sTile;
		if ( fread( &sTile, sizeof( sTile ), 1, pFile ) != 1 || sTile.uiDataSize == 0 || sTile.uiDataSize > ( 256u << 20 ) )
		{
			fclose( pFile );
			strError = "bad tile record " + strFile;
			return false;
		}
		unsigned char* pData = (unsigned char*)dtAlloc( sTile.uiDataSize, DT_ALLOC_PERM );
		if ( NULL == pData || fread( pData, 1, sTile.uiDataSize, pFile ) != sTile.uiDataSize )
		{
			if ( pData ) dtFree( pData );
			fclose( pFile );
			strError = "short tile data " + strFile;
			return false;
		}
		// Detour writes links into the tile data, so it must be a private writable copy (no read-only mmap).
		dtTileRef tileRef = 0;
		if ( dtStatusFailed( m_pNavMesh->addTile( pData, (int)sTile.uiDataSize, DT_TILE_FREE_DATA, 0, &tileRef ) ) )
		{
			dtFree( pData );
			fclose( pFile );
			strError = "addTile failed " + strFile;
			return false;
		}
		nNoDetail += DisablePolysWithoutDetail( m_pNavMesh, tileRef );
		m_nBytes += sTile.uiDataSize;
	}
	fclose( pFile );
	if ( nNoDetail > 0 )
		Log( "[NAVI][DETOUR] %s: %d polygon(s) without detail triangles disabled (re-bake with the current NaviBake)", strFile.c_str(), nNoDetail );
	return true;
}


//////////////////////////////////////////////////////////////////////////
// Per-thread query
//////////////////////////////////////////////////////////////////////////

namespace
{
	const int NAVI_DT_QUERY_NODES = 8192;

	struct sTHREAD_QUERY
	{
		dtNavMeshQuery*		pQuery;
		const dtNavMesh*	pBound;

		sTHREAD_QUERY( void ) : pQuery( NULL ), pBound( NULL ) {}
		~sTHREAD_QUERY( void ) { if ( pQuery ) dtFreeNavMeshQuery( pQuery ); }
	};
}

dtNavMeshQuery* GetThreadQuery( const dtNavMesh* pNavMesh )
{
	// One dtNavMeshQuery per thread, re-bound when the thread queries another navmesh.
	// init() keeps the node pool when maxNodes does not grow, so re-binding is cheap.
	static thread_local sTHREAD_QUERY s_sQuery;
	if ( NULL == pNavMesh )
		return NULL;
	if ( NULL == s_sQuery.pQuery )
	{
		s_sQuery.pQuery = dtAllocNavMeshQuery();
		if ( NULL == s_sQuery.pQuery )
			return NULL;
	}
	if ( s_sQuery.pBound != pNavMesh )
	{
		if ( dtStatusFailed( s_sQuery.pQuery->init( pNavMesh, NAVI_DT_QUERY_NODES ) ) )
		{
			s_sQuery.pBound = NULL;
			return NULL;
		}
		s_sQuery.pBound = pNavMesh;
	}
	return s_sQuery.pQuery;
}


//////////////////////////////////////////////////////////////////////////
// WorldData
//////////////////////////////////////////////////////////////////////////

WorldData::sGROUP_SLOT::sGROUP_SLOT( void )
	: pGround( NULL )
	, bGroundFailed( false )
{
	memset( &sInfo, 0, sizeof( sInfo ) );
	for ( int i = 0; i < NAVI_DT_MAX_RADIUS_CLASSES; ++i )
	{
		apRadius[i] = NULL;
		abRadiusFailed[i] = false;
	}
}

WorldData::WorldData( void )
	: m_nLoadedBytes( 0 )
{
	memset( &m_sHeader, 0, sizeof( m_sHeader ) );
}

WorldData::~WorldData( void )
{
	for ( std::map<uint32_t, sGROUP_SLOT*>::iterator it = m_mapGroups.begin(); it != m_mapGroups.end(); ++it )
	{
		sGROUP_SLOT* pSlot = it->second;
		delete pSlot->pGround.load();
		for ( int i = 0; i < NAVI_DT_MAX_RADIUS_CLASSES; ++i )
			delete pSlot->apRadius[i].load();
		delete pSlot;
	}
	m_mapGroups.clear();
}

bool WorldData::Open( const std::string& strFolder, std::string& strError )
{
	m_strFolder = strFolder;
	std::vector<unsigned char> vecData;
	if ( !ReadWholeFile( JoinPath( strFolder, NAVI_DT_INDEX_FILE_NAME ), vecData, strError ) )
		return false;

	const unsigned char* p = vecData.empty() ? NULL : &vecData[0];
	const unsigned char* pEnd = p + vecData.size();
	if ( !ReadPod( p, pEnd, m_sHeader ) || m_sHeader.uiMagic != NAVI_DT_MAGIC_INDEX || m_sHeader.uiVersion != NAVI_DT_FORMAT_VERSION ||
		 m_sHeader.uiRadiusCount > NAVI_DT_MAX_RADIUS_CLASSES )
	{
		strError = "bad index header in " + strFolder;
		return false;
	}
	for ( uint32_t i = 0; i < m_sHeader.uiGroupCount; ++i )
	{
		sNAVI_DT_INDEX_GROUP sGroup;
		if ( !ReadPod( p, pEnd, sGroup ) )
		{
			strError = "truncated index in " + strFolder;
			return false;
		}
		sGROUP_SLOT* pSlot = new sGROUP_SLOT;
		pSlot->sInfo = sGroup;
		if ( !m_mapGroups.insert( std::make_pair( sGroup.uiGroupID, pSlot ) ).second )
			delete pSlot;
	}
	return true;
}

void WorldData::GetGroupIDs( std::vector<uint32_t>& vecOut ) const
{
	vecOut.clear();
	for ( std::map<uint32_t, sGROUP_SLOT*>::const_iterator it = m_mapGroups.begin(); it != m_mapGroups.end(); ++it )
		vecOut.push_back( it->first );
}

const sNAVI_DT_INDEX_GROUP* WorldData::GetGroupInfo( uint32_t uiGroupID ) const
{
	std::map<uint32_t, sGROUP_SLOT*>::const_iterator it = m_mapGroups.find( uiGroupID );
	return it == m_mapGroups.end() ? NULL : &it->second->sInfo;
}

int WorldData::GetRadiusIndex( float fRadius ) const
{
	int nCm = (int)floorf( fRadius * 100.f + 0.5f );
	for ( uint32_t i = 0; i < m_sHeader.uiRadiusCount; ++i )
		if ( (int)m_sHeader.auiRadiusCm[i] == nCm )
			return (int)i;
	return -1;
}

const GroundMesh* WorldData::GetGround( uint32_t uiGroupID ) const
{
	std::map<uint32_t, sGROUP_SLOT*>::const_iterator it = m_mapGroups.find( uiGroupID );
	if ( it == m_mapGroups.end() )
		return NULL;
	sGROUP_SLOT* pSlot = it->second;
	GroundMesh* pGround = pSlot->pGround.load( std::memory_order_acquire );
	if ( pGround || pSlot->bGroundFailed.load() )
		return pGround;

	std::lock_guard<std::mutex> lock( m_mtxLoad );
	pGround = pSlot->pGround.load( std::memory_order_acquire );
	if ( pGround || pSlot->bGroundFailed.load() )
		return pGround;

	GroundMesh* pNew = new GroundMesh;
	std::string strError;
	if ( !pNew->Load( JoinPath( m_strFolder, GroundFileName( uiGroupID ) ), strError ) )
	{
		Log( "[NAVI][DETOUR] world %u group %u: ground load failed: %s", m_sHeader.uiWorldID, uiGroupID, strError.c_str() );
		delete pNew;
		pSlot->bGroundFailed = true;
		return NULL;
	}
	m_nLoadedBytes += pNew->GetMemoryBytes();
	pSlot->pGround.store( pNew, std::memory_order_release );
	return pNew;
}

const RadiusMesh* WorldData::GetRadius( uint32_t uiGroupID, int nRadius ) const
{
	if ( nRadius < 0 || nRadius >= (int)m_sHeader.uiRadiusCount )
		return NULL;
	std::map<uint32_t, sGROUP_SLOT*>::const_iterator it = m_mapGroups.find( uiGroupID );
	if ( it == m_mapGroups.end() )
		return NULL;
	sGROUP_SLOT* pSlot = it->second;
	if ( pSlot->sInfo.auiTileCount[nRadius] == 0 )
		return NULL;	// nothing walkable for this agent size
	RadiusMesh* pMesh = pSlot->apRadius[nRadius].load( std::memory_order_acquire );
	if ( pMesh || pSlot->abRadiusFailed[nRadius].load() )
		return pMesh;

	std::lock_guard<std::mutex> lock( m_mtxLoad );
	pMesh = pSlot->apRadius[nRadius].load( std::memory_order_acquire );
	if ( pMesh || pSlot->abRadiusFailed[nRadius].load() )
		return pMesh;

	RadiusMesh* pNew = new RadiusMesh;
	std::string strError;
	if ( !pNew->Load( JoinPath( m_strFolder, NavMeshFileName( uiGroupID, m_sHeader.auiRadiusCm[nRadius] ) ), strError ) )
	{
		Log( "[NAVI][DETOUR] world %u group %u radius %u: navmesh load failed: %s", m_sHeader.uiWorldID, uiGroupID, m_sHeader.auiRadiusCm[nRadius], strError.c_str() );
		delete pNew;
		pSlot->abRadiusFailed[nRadius] = true;
		return NULL;
	}
	m_nLoadedBytes += pNew->GetMemoryBytes();
	pSlot->apRadius[nRadius].store( pNew, std::memory_order_release );
	return pNew;
}

bool WorldData::LoadAll( std::string& strError )
{
	bool bOk = true;
	for ( std::map<uint32_t, sGROUP_SLOT*>::iterator it = m_mapGroups.begin(); it != m_mapGroups.end(); ++it )
	{
		if ( NULL == GetGround( it->first ) )
		{
			bOk = false;
			strError = "ground of group failed";
		}
		for ( uint32_t r = 0; r < m_sHeader.uiRadiusCount; ++r )
			if ( it->second->sInfo.auiTileCount[r] && NULL == GetRadius( it->first, (int)r ) )
			{
				bOk = false;
				strError = "navmesh of group failed";
			}
	}
	return bOk;
}

float WorldData::GroundHeightAt( const GroundMesh* pGround, float x, float y, float z, float fFallback ) const
{
	Vec3 v;
	if ( pGround && ( pGround->PositionNear( x, y, z, 0.f, 3.f, v ) || pGround->PositionNear( x, y, z, 0.1f, 50.f, v ) ) )
		return v.y;
	return fFallback;
}

bool WorldData::GroundNear( uint32_t uiGroupID, const Vec3& vPos, float fHoriz, float fVert, Vec3& vOut ) const
{
	const GroundMesh* pGround = GetGround( uiGroupID );
	if ( NULL == pGround )
		return false;
	return pGround->PositionNear( vPos.x, vPos.y, vPos.z, fHoriz, fVert, vOut );
}

namespace
{
	// Vertical half extent used to find a navmesh polygon under a ground position.
	// The navmesh follows the ground within the detail error; a few metres keeps other floors out.
	const float NAVI_DT_POLY_VERT_EXTENT = 2.5f;
	// A ground position counts as "on the navmesh" when the closest navmesh point is this close (XZ).
	const float NAVI_DT_ON_MESH_TOLERANCE = 0.05f;

	inline float Dist2DSqr( const float* a, const float* b )
	{
		float dx = a[0] - b[0], dz = a[2] - b[2];
		return dx * dx + dz * dz;
	}
}

bool WorldData::IsFree( uint32_t uiGroupID, int nRadius, const Vec3& vGround ) const
{
	const RadiusMesh* pMesh = GetRadius( uiGroupID, nRadius );
	if ( NULL == pMesh )
		return false;
	dtNavMeshQuery* pQuery = GetThreadQuery( pMesh->GetNavMesh() );
	if ( NULL == pQuery )
		return false;
	dtQueryFilter filter;
	float center[3] = { vGround.x, vGround.y, vGround.z };
	float ext[3] = { NAVI_DT_ON_MESH_TOLERANCE * 2.f, NAVI_DT_POLY_VERT_EXTENT, NAVI_DT_ON_MESH_TOLERANCE * 2.f };
	dtPolyRef ref = 0;
	float nearest[3];
	if ( dtStatusFailed( pQuery->findNearestPoly( center, ext, &filter, &ref, nearest ) ) || ref == 0 )
		return false;
	return Dist2DSqr( center, nearest ) <= NAVI_DT_ON_MESH_TOLERANCE * NAVI_DT_ON_MESH_TOLERANCE;
}

bool WorldData::ClosestFree( uint32_t uiGroupID, int nRadius, const Vec3& vGround, float fMaxDist, Vec3& vOut ) const
{
	const RadiusMesh* pMesh = GetRadius( uiGroupID, nRadius );
	if ( NULL == pMesh )
		return false;
	dtNavMeshQuery* pQuery = GetThreadQuery( pMesh->GetNavMesh() );
	if ( NULL == pQuery )
		return false;
	dtQueryFilter filter;
	float center[3] = { vGround.x, vGround.y, vGround.z };
	float fHalf = std::max( fMaxDist, NAVI_DT_ON_MESH_TOLERANCE * 2.f );
	float ext[3] = { fHalf, std::max( NAVI_DT_POLY_VERT_EXTENT, fHalf * 0.75f ), fHalf };
	dtPolyRef ref = 0;
	float nearest[3];
	if ( dtStatusFailed( pQuery->findNearestPoly( center, ext, &filter, &ref, nearest ) ) || ref == 0 )
		return false;
	if ( Dist2DSqr( center, nearest ) > ( fMaxDist + 0.01f ) * ( fMaxDist + 0.01f ) )
		return false;
	vOut = Vec3( nearest[0], GroundHeightAt( GetGround( uiGroupID ), nearest[0], nearest[1], nearest[2], nearest[1] ), nearest[2] );
	return true;
}

eRAY_RESULT WorldData::Raycast( uint32_t uiGroupID, int nRadius, const Vec3& vSrc, const Vec3& vDest, Vec3& vHit ) const
{
	const RadiusMesh* pMesh = GetRadius( uiGroupID, nRadius );
	if ( NULL == pMesh )
		return eRAY_FAILED;
	dtNavMeshQuery* pQuery = GetThreadQuery( pMesh->GetNavMesh() );
	if ( NULL == pQuery )
		return eRAY_FAILED;
	const GroundMesh* pGround = GetGround( uiGroupID );

	dtQueryFilter filter;
	float start[3] = { vSrc.x, vSrc.y, vSrc.z };
	float ext[3] = { NAVI_DT_ON_MESH_TOLERANCE * 2.f, NAVI_DT_POLY_VERT_EXTENT, NAVI_DT_ON_MESH_TOLERANCE * 2.f };
	dtPolyRef startRef = 0;
	float nearest[3];
	if ( dtStatusFailed( pQuery->findNearestPoly( start, ext, &filter, &startRef, nearest ) ) || startRef == 0 ||
		 Dist2DSqr( start, nearest ) > NAVI_DT_ON_MESH_TOLERANCE * NAVI_DT_ON_MESH_TOLERANCE )
	{
		// The agent already overlaps an obstacle or the mesh edge: PathEngine reports a collision right away.
		vHit = vSrc;
		return eRAY_COL;
	}

	float end[3] = { vDest.x, nearest[1], vDest.z };
	float t = 0.f;
	float hitNormal[3];
	dtPolyRef path[256];
	int nPath = 0;
	if ( dtStatusFailed( pQuery->raycast( startRef, nearest, end, &filter, &t, hitNormal, path, &nPath, 256 ) ) )
		return eRAY_FAILED;

	if ( t >= 1.f )	// FLT_MAX: the end was reached
	{
		vHit = vDest;
		return eRAY_NO_COL;
	}

	float hx = start[0] + ( end[0] - start[0] ) * t;
	float hz = start[2] + ( end[2] - start[2] ) * t;
	vHit = Vec3( hx, GroundHeightAt( pGround, hx, vSrc.y, hz, vSrc.y ), hz );
	return eRAY_COL;
}

bool WorldData::FindPath( uint32_t uiGroupID, int nRadius, const Vec3& vSrc, const Vec3& vDest, std::vector<Vec3>& vecOut ) const
{
	const RadiusMesh* pMesh = GetRadius( uiGroupID, nRadius );
	if ( NULL == pMesh )
		return false;
	dtNavMeshQuery* pQuery = GetThreadQuery( pMesh->GetNavMesh() );
	if ( NULL == pQuery )
		return false;
	const GroundMesh* pGround = GetGround( uiGroupID );

	dtQueryFilter filter;
	float ext[3] = { NAVI_DT_ON_MESH_TOLERANCE * 2.f, NAVI_DT_POLY_VERT_EXTENT, NAVI_DT_ON_MESH_TOLERANCE * 2.f };
	float start[3] = { vSrc.x, vSrc.y, vSrc.z };
	float goal[3] = { vDest.x, vDest.y, vDest.z };
	dtPolyRef startRef = 0, endRef = 0;
	float startPt[3], endPt[3];
	if ( dtStatusFailed( pQuery->findNearestPoly( start, ext, &filter, &startRef, startPt ) ) || startRef == 0 ||
		 Dist2DSqr( start, startPt ) > NAVI_DT_ON_MESH_TOLERANCE * NAVI_DT_ON_MESH_TOLERANCE )
		return false;	// PathEngine: no path from an obstructed start
	if ( dtStatusFailed( pQuery->findNearestPoly( goal, ext, &filter, &endRef, endPt ) ) || endRef == 0 ||
		 Dist2DSqr( goal, endPt ) > NAVI_DT_ON_MESH_TOLERANCE * NAVI_DT_ON_MESH_TOLERANCE )
		return false;

	static const int MAX_POLYS = 2048;
	static thread_local dtPolyRef s_aPolys[MAX_POLYS];
	int nPolys = 0;
	dtStatus status = pQuery->findPath( startRef, endRef, startPt, endPt, &filter, s_aPolys, &nPolys, MAX_POLYS );
	if ( dtStatusFailed( status ) || nPolys <= 0 || s_aPolys[nPolys - 1] != endRef )
		return false;	// partial path = goal not reachable (PathEngine returns no path)

	static const int MAX_POINTS = 512;
	static thread_local float s_afPoints[MAX_POINTS * 3];
	int nPoints = 0;
	if ( dtStatusFailed( pQuery->findStraightPath( startPt, endPt, s_aPolys, nPolys, s_afPoints, NULL, NULL, &nPoints, MAX_POINTS, 0 ) ) || nPoints <= 0 )
		return false;

	vecOut.clear();
	vecOut.reserve( (size_t)nPoints );
	for ( int i = 0; i < nPoints; ++i )
	{
		const float* p = &s_afPoints[i * 3];
		vecOut.push_back( Vec3( p[0], GroundHeightAt( pGround, p[0], p[1], p[2], p[1] ), p[2] ) );
	}
	// Start and goal on the same spot: Detour gives one point; callers (like PathEngine's) get both ends
	if ( vecOut.size() == 1 )
		vecOut.push_back( Vec3( endPt[0], GroundHeightAt( pGround, endPt[0], endPt[1], endPt[2], endPt[1] ), endPt[2] ) );
	return true;
}

}	// namespace NaviDt

#endif	// NTL_NAVI_DETOUR_CORE_BUILD
