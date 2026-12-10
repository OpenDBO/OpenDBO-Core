//////////////////////////////////////////////////////////////////////////
//
// NaviBake - offline bake of PathEngine navigation data (path_navi_data) into
// Recast/Detour data (path_navi_detour) for the NtlNavi Detour backend.
//
// Windows only for the PathEngine modes: the source meshes are PathEngine "tok"
// meshes and the burnt-in obstacles are only reachable through the PathEngine DLL
// (testPointCollision with the per-radius collision preprocess). The output files
// are plain little-endian data (NtlNaviDetourFormat.h) and load on Windows and Linux.
// The bake-mesh mode (new maps from OBJ geometry) needs no PathEngine (NaviBakeMesh.cpp).
//
//   NaviBake bake    --pe <dll> --navi <path_navi_data> --out <path_navi_detour> --world <id>
//                    [--cell 0.25] [--tile 128] [--threads 1]
//                    [--groups g1,g2] [--radii 30,50] [--rows z0-z1] [--no-ground] [--plan]
//   NaviBake index   --navi <path_navi_data> --out <path_navi_detour> --world <id> [--cell 0.25] [--tile 128]
//   NaviBake compare --pe <dll> --navi <path_navi_data> --out <path_navi_detour> --world <id> [--samples 20000]
//   NaviBake bake-mesh ...            (see NaviBakeMesh.cpp, "NaviBake bake-mesh" prints the options)
//
// Bake, per group (<group>.mf):
//   1. ground triangles of the PathEngine mesh  -> <group>.dtground (exact heights)
//   2. per tile one Recast heightfield of those triangles; every span is placed on the
//      PathEngine ground once (positionNear3DPoint) and tested with testPointCollision
//      (diamond shape) from the LARGEST radius down: the obstacle area of a radius contains
//      the area of every smaller radius (nested diamonds), so a span free for radius R is
//      free for all radii <= R and needs no further test. Same result as testing every
//      radius, about radii-count times fewer PathEngine calls.
//   3. per radius: regions / contours / polys / detail  -> <group>_<radiusCm>.dtnav
//   and navi_detour.idx for the world.
//
// Sharding (many processes, see navibake_all.py): --groups / --rows select a part of the
// work; a run that does not cover the whole world writes <group>_<r>.dtnav.part<z0>-<z1>
// files and no index. "NaviBake index" then concatenates the parts in tile order
// (byte-identical to a single run) and writes navi_detour.idx. --plan only writes the
// ground files and prints the tile grid of every group (the scheduler uses it).
//
// compare loads both engines and measures load time, memory and per-query time and
// agreement on random queries (height, point free, straight move, path).
//
//////////////////////////////////////////////////////////////////////////

#define WIN32_LEAN_AND_MEAN
#define NOMINMAX
#include <windows.h>
#include <psapi.h>

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <string>
#include <vector>
#include <map>
#include <unordered_map>
#include <chrono>
#include <random>
#include <algorithm>
#include <thread>
#include <atomic>
#include <mutex>

#include "i_pathengine.h"

#include "Recast.h"
#include "DetourNavMesh.h"
#include "DetourNavMeshBuilder.h"
#include "DetourNavMeshQuery.h"

#include "NtlNaviDetourFormat.h"
#include "NtlNaviDetourCore.h"

int BakeMeshMain( int argc, char** argv );	// NaviBakeMesh.cpp


//////////////////////////////////////////////////////////////////////////
// Small helpers
//////////////////////////////////////////////////////////////////////////

static double NowSec( void )
{
	return std::chrono::duration<double>( std::chrono::steady_clock::now().time_since_epoch() ).count();
}

static size_t WorkingSetBytes( void )
{
	PROCESS_MEMORY_COUNTERS_EX sPmc;
	sPmc.cb = sizeof( sPmc );
	if ( GetProcessMemoryInfo( GetCurrentProcess(), (PROCESS_MEMORY_COUNTERS*)&sPmc, sizeof( sPmc ) ) )
		return (size_t)sPmc.PrivateUsage;
	return 0;
}

static size_t PeakWorkingSetBytes( void )
{
	PROCESS_MEMORY_COUNTERS sPmc;
	sPmc.cb = sizeof( sPmc );
	if ( GetProcessMemoryInfo( GetCurrentProcess(), &sPmc, sizeof( sPmc ) ) )
		return (size_t)sPmc.PeakWorkingSetSize;
	return 0;
}

static bool ReadFileBytes( const std::string& strFile, std::vector<char>& vecOut )
{
	vecOut.clear();
	FILE* pFile = NULL;
	if ( fopen_s( &pFile, strFile.c_str(), "rb" ) != 0 || NULL == pFile )
		return false;
	_fseeki64( pFile, 0, SEEK_END );
	long long llSize = _ftelli64( pFile );
	_fseeki64( pFile, 0, SEEK_SET );
	if ( llSize > 0 )
	{
		vecOut.resize( (size_t)llSize );
		if ( fread( &vecOut[0], 1, (size_t)llSize, pFile ) != (size_t)llSize )
		{
			fclose( pFile );
			vecOut.clear();
			return false;
		}
	}
	fclose( pFile );
	return true;
}

static std::string Join( const std::string& a, const std::string& b )
{
	return NaviDt::JoinPath( a, b );
}

static void ListFiles( const std::string& strDir, const char* pszPattern, std::vector<std::string>& vecOut )
{
	vecOut.clear();
	WIN32_FIND_DATAA sFind;
	HANDLE hFind = FindFirstFileA( Join( strDir, pszPattern ).c_str(), &sFind );
	if ( hFind == INVALID_HANDLE_VALUE )
		return;
	do
	{
		if ( !( sFind.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY ) )
			vecOut.push_back( sFind.cFileName );
	} while ( FindNextFileA( hFind, &sFind ) );
	FindClose( hFind );
	std::sort( vecOut.begin(), vecOut.end() );
}

static long long DirBytes( const std::string& strDir )
{
	long long llTotal = 0;
	WIN32_FIND_DATAA sFind;
	HANDLE hFind = FindFirstFileA( Join( strDir, "*" ).c_str(), &sFind );
	if ( hFind == INVALID_HANDLE_VALUE )
		return 0;
	do
	{
		if ( !( sFind.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY ) && strstr( sFind.cFileName, ".part" ) == NULL )
			llTotal += ( (long long)sFind.nFileSizeHigh << 32 ) | sFind.nFileSizeLow;
	} while ( FindNextFileA( hFind, &sFind ) );
	FindClose( hFind );
	return llTotal;
}


//////////////////////////////////////////////////////////////////////////
// worldinfo.dat (same layout CNtlNaviDataMng reads)
//////////////////////////////////////////////////////////////////////////

struct sWORLD_INFO
{
	unsigned int		uiWorldID;
	unsigned int		uiType;			// 0 outdoor, 1 indoor
	std::string			strName;
	float				afMin[2];		// x, z
	float				afMax[2];
	std::vector<float>	vecAgents;		// radius (m)
};

static bool ReadWorldInfo( const std::string& strFile, sWORLD_INFO& sInfo )
{
	std::vector<char> vecData;
	if ( !ReadFileBytes( strFile, vecData ) || vecData.size() < 17 )
		return false;
	const unsigned char* p = (const unsigned char*)&vecData[0];
	size_t nSize = vecData.size();
	size_t o = 8;
	sInfo.uiType = p[o]; o += 1;
	memcpy( &sInfo.uiWorldID, p + o, 4 ); o += 4;
	unsigned int uiNameLen = 0;
	memcpy( &uiNameLen, p + o, 4 ); o += 4;
	if ( o + uiNameLen + 20 > nSize )
		return false;
	sInfo.strName.assign( (const char*)p + o, uiNameLen ); o += uiNameLen;
	memcpy( &sInfo.afMin[0], p + o, 4 ); o += 4;
	memcpy( &sInfo.afMin[1], p + o, 4 ); o += 4;
	memcpy( &sInfo.afMax[0], p + o, 4 ); o += 4;
	memcpy( &sInfo.afMax[1], p + o, 4 ); o += 4;
	unsigned int uiAgents = 0;
	memcpy( &uiAgents, p + o, 4 ); o += 4;
	if ( uiAgents > 64 || o + uiAgents * 4 > nSize )
		return false;
	sInfo.vecAgents.resize( uiAgents );
	for ( unsigned int i = 0; i < uiAgents; ++i, o += 4 )
		memcpy( &sInfo.vecAgents[i], p + o, 4 );
	return true;
}

// PathEngine file name radius: (tSigned32)WORLD_COORD_TO_PATH_COORD(r), as CNtlNaviPE_*Group does
static int RadiusCm( float fRadius )
{
	return (int)(tSigned32)( fRadius * 100.f );
}


//////////////////////////////////////////////////////////////////////////
// PathEngine
//////////////////////////////////////////////////////////////////////////

class CBakeErrorHandler : public iErrorHandler
{
public:
	virtual eAction handle( const char* type, const char* description, const char *const* /*attributes*/ )
	{
		fprintf( stderr, "[PathEngine] %s: %s\n", type ? type : "?", description ? description : "?" );
		return iErrorHandler::CONTINUE;
	}
};
static CBakeErrorHandler g_clPEErrorHandler;

typedef iPathEngine* ( __stdcall* tGetInterfaceFunction )( iErrorHandler* );

static iPathEngine* LoadPathEngine( const std::string& strDll )
{
	HMODULE hDll = LoadLibraryA( strDll.c_str() );
	if ( NULL == hDll )
	{
		fprintf( stderr, "can not load %s (error %lu)\n", strDll.c_str(), GetLastError() );
		return NULL;
	}
	FARPROC pProc = GetProcAddress( hDll, (LPCSTR)1 );
	if ( NULL == pProc )
	{
		fprintf( stderr, "%s: no interface entry point\n", strDll.c_str() );
		return NULL;
	}
	iPathEngine* pEngine = ( (tGetInterfaceFunction)pProc )( &g_clPEErrorHandler );
	if ( pEngine )
		pEngine->setErrorHandler( &g_clPEErrorHandler );
	return pEngine;
}

static iShape* NewDiamond( iPathEngine* pEngine, float fRadius )
{
	// Same shape as CNtlNaviODGroupExporter / CNtlNaviIDGroupExporter
	tSigned32 r = (tSigned32)( fRadius * 100.f );
	tSigned32 arCoord[8] = { r, 0, 0, -r, -r, 0, 0, r };
	return pEngine->newShape( 4, arCoord );
}

static cPosition PENear( iMesh* pMesh, float x, float y, float z, tSigned32 nHoriz, tSigned32 nVert )
{
	tSigned32 ar[3];
	ar[0] = (tSigned32)( x * 100.f );
	ar[1] = (tSigned32)( z * 100.f );
	ar[2] = (tSigned32)( y * 100.f );
	return pMesh->positionNear3DPoint( ar, nHoriz, nVert );
}

static void GroupFiles( const std::string& strPEDir, std::vector<unsigned int>& vecGroups )
{
	vecGroups.clear();
	std::vector<std::string> vecFiles;
	ListFiles( strPEDir, "*.mf", vecFiles );
	for ( size_t i = 0; i < vecFiles.size(); ++i )
	{
		const char* psz = vecFiles[i].c_str();
		char* pEnd = NULL;
		unsigned long ul = strtoul( psz, &pEnd, 10 );
		if ( pEnd != psz && _stricmp( pEnd, ".mf" ) == 0 )
			vecGroups.push_back( (unsigned int)ul );
	}
	std::sort( vecGroups.begin(), vecGroups.end() );
}

static void GroupPEFile( const std::string& strPEDir, unsigned int uiGroup, int nRadiusCm, const char* pszExt, std::string& strOut )
{
	char szBuf[64];
	if ( nRadiusCm < 0 )
		sprintf_s( szBuf, "%u.%s", uiGroup, pszExt );
	else
		sprintf_s( szBuf, "%u_%d.%s", uiGroup, nRadiusCm, pszExt );
	strOut = Join( strPEDir, szBuf );
}

// Ground triangles of a PathEngine mesh in world metres (x, y=height, z), shared vertices merged
static void ExtractGround( iMesh* pMesh, std::vector<float>& vecVerts, std::vector<uint32_t>& vecTris )
{
	vecVerts.clear();
	vecTris.clear();
	struct sKey
	{
		tSigned32 x, y; uint32_t z;
		bool operator==( const sKey& o ) const { return x == o.x && y == o.y && z == o.z; }
	};
	struct sHash
	{
		size_t operator()( const sKey& k ) const { return ( (size_t)(uint32_t)k.x * 73856093u ) ^ ( (size_t)(uint32_t)k.y * 19349663u ) ^ ( (size_t)k.z * 83492791u ); }
	};
	std::unordered_map<sKey, uint32_t, sHash> mapVerts;
	tSigned32 nFaces = pMesh->getNumberOf3DFaces();
	vecTris.reserve( (size_t)nFaces * 3 );
	for ( tSigned32 f = 0; f < nFaces; ++f )
	{
		for ( tSigned32 v = 0; v < 3; ++v )
		{
			sKey k;
			float fz = 0.f;
			pMesh->get3DFaceVertex( f, v, k.x, k.y, fz );
			memcpy( &k.z, &fz, 4 );
			std::unordered_map<sKey, uint32_t, sHash>::iterator it = mapVerts.find( k );
			uint32_t uiIdx;
			if ( it == mapVerts.end() )
			{
				uiIdx = (uint32_t)( vecVerts.size() / 3 );
				vecVerts.push_back( k.x / 100.f );
				vecVerts.push_back( fz / 100.f );
				vecVerts.push_back( k.y / 100.f );
				mapVerts[k] = uiIdx;
			}
			else
			{
				uiIdx = it->second;
			}
			vecTris.push_back( uiIdx );
		}
	}
}


//////////////////////////////////////////////////////////////////////////
// Recast tile build
//////////////////////////////////////////////////////////////////////////

class CBakeContext : public rcContext
{
public:
	CBakeContext( void ) : rcContext( true ) {}
protected:
	virtual void doLog( const rcLogCategory category, const char* msg, const int /*len*/ )
	{
		if ( category >= RC_LOG_WARNING )
			fprintf( stderr, "[Recast] %s\n", msg );
	}
};

struct sBAKE_SETTINGS
{
	float	fCellSize;
	float	fCellHeight;		// 0 = auto from the group height range
	float	fWalkableClimb;
	float	fWalkableHeight;
	int		nTileSize;
	float	fMaxEdgeLen;
	float	fMaxError;
	float	fDetailSampleDist;
	float	fDetailMaxError;
	int		nMergeRegionArea;

	sBAKE_SETTINGS( void )
		: fCellSize( 0.25f ), fCellHeight( 0.f ), fWalkableClimb( 0.9f ), fWalkableHeight( 1.0f ), nTileSize( 128 ),
		  fMaxEdgeLen( 12.f ), fMaxError( 1.1f ), fDetailSampleDist( 1.5f ), fDetailMaxError( 0.25f ), nMergeRegionArea( 20 )
	{}
};

struct sBAKE_STATS
{
	long long	llSpans;
	long long	llBlocked;
	long long	llOffGround;
	long long	llPETests;
	double		dPESec;
	double		dRecastSec;
	sBAKE_STATS( void ) : llSpans( 0 ), llBlocked( 0 ), llOffGround( 0 ), llPETests( 0 ), dPESec( 0 ), dRecastSec( 0 ) {}
	void Add( const sBAKE_STATS& o )
	{
		llSpans += o.llSpans; llBlocked += o.llBlocked; llOffGround += o.llOffGround; llPETests += o.llPETests;
		dPESec += o.dPESec; dRecastSec += o.dRecastSec;
	}
};

struct sGROUP_GEOM
{
	std::vector<float>		vecVerts;
	std::vector<int>		vecTris;
	float					afBMin[3];
	float					afBMax[3];
	// triangles per tile (bucketed by XZ bounds)
	int						nTilesX, nTilesZ;
	float					fTileWorld;
	std::vector< std::vector<int> > vecTileTris;
};

static void BucketTriangles( sGROUP_GEOM& g, float fTileWorld, float fBorder )
{
	g.fTileWorld = fTileWorld;
	g.nTilesX = std::max( 1, (int)ceilf( ( g.afBMax[0] - g.afBMin[0] ) / fTileWorld ) );
	g.nTilesZ = std::max( 1, (int)ceilf( ( g.afBMax[2] - g.afBMin[2] ) / fTileWorld ) );
	g.vecTileTris.assign( (size_t)g.nTilesX * g.nTilesZ, std::vector<int>() );
	size_t nTris = g.vecTris.size() / 3;
	for ( size_t t = 0; t < nTris; ++t )
	{
		float fMinX = 1e30f, fMinZ = 1e30f, fMaxX = -1e30f, fMaxZ = -1e30f;
		for ( int k = 0; k < 3; ++k )
		{
			const float* v = &g.vecVerts[(size_t)g.vecTris[t * 3 + k] * 3];
			fMinX = std::min( fMinX, v[0] ); fMaxX = std::max( fMaxX, v[0] );
			fMinZ = std::min( fMinZ, v[2] ); fMaxZ = std::max( fMaxZ, v[2] );
		}
		int x0 = std::max( 0, (int)floorf( ( fMinX - fBorder - g.afBMin[0] ) / fTileWorld ) );
		int x1 = std::min( g.nTilesX - 1, (int)floorf( ( fMaxX + fBorder - g.afBMin[0] ) / fTileWorld ) );
		int z0 = std::max( 0, (int)floorf( ( fMinZ - fBorder - g.afBMin[2] ) / fTileWorld ) );
		int z1 = std::min( g.nTilesZ - 1, (int)floorf( ( fMaxZ + fBorder - g.afBMin[2] ) / fTileWorld ) );
		for ( int z = z0; z <= z1; ++z )
			for ( int x = x0; x <= x1; ++x )
				g.vecTileTris[(size_t)z * g.nTilesX + x].push_back( (int)t );
	}
}

static void InitTileConfig( rcConfig& cfg, const sGROUP_GEOM& g, const sBAKE_SETTINGS& s, float fCellHeight, int tx, int tz )
{
	memset( &cfg, 0, sizeof( cfg ) );
	cfg.cs = s.fCellSize;
	cfg.ch = fCellHeight;
	cfg.walkableSlopeAngle = 90.f;
	cfg.walkableHeight = std::max( 1, (int)ceilf( s.fWalkableHeight / cfg.ch ) );
	cfg.walkableClimb = std::max( 1, (int)floorf( s.fWalkableClimb / cfg.ch ) );
	cfg.walkableRadius = 0;
	cfg.maxEdgeLen = (int)( s.fMaxEdgeLen / cfg.cs );
	cfg.maxSimplificationError = s.fMaxError;
	cfg.minRegionArea = 0;			// PathEngine lets the agent stand on any free spot, even a tiny one
	cfg.mergeRegionArea = s.nMergeRegionArea;
	cfg.maxVertsPerPoly = 6;
	cfg.tileSize = s.nTileSize;
	cfg.borderSize = cfg.walkableRadius + 3;
	cfg.width = cfg.tileSize + cfg.borderSize * 2;
	cfg.height = cfg.tileSize + cfg.borderSize * 2;
	cfg.detailSampleDist = s.fDetailSampleDist;
	cfg.detailSampleMaxError = s.fDetailMaxError;

	const float fTileWorld = cfg.tileSize * cfg.cs;
	cfg.bmin[0] = g.afBMin[0] + tx * fTileWorld - cfg.borderSize * cfg.cs;
	cfg.bmin[1] = g.afBMin[1] - 1.f;
	cfg.bmin[2] = g.afBMin[2] + tz * fTileWorld - cfg.borderSize * cfg.cs;
	cfg.bmax[0] = g.afBMin[0] + ( tx + 1 ) * fTileWorld + cfg.borderSize * cfg.cs;
	cfg.bmax[1] = g.afBMax[1] + 1.f;
	cfg.bmax[2] = g.afBMin[2] + ( tz + 1 ) * fTileWorld + cfg.borderSize * cfg.cs;
}

// Regions .. dtCreateNavMeshData of a compact heightfield whose areas are final. NULL = no walkable area.
static unsigned char* FinishTile( CBakeContext& ctx, const rcConfig& cfg, rcCompactHeightfield* pChf, const sBAKE_SETTINGS& s,
								  float fRadius, int tx, int tz, int& nDataSize )
{
	nDataSize = 0;
	rcContourSet* pCset = rcAllocContourSet();
	rcPolyMesh* pPm = rcAllocPolyMesh();
	rcPolyMeshDetail* pDm = rcAllocPolyMeshDetail();
	unsigned char* pData = NULL;
	do
	{
		if ( !rcBuildDistanceField( &ctx, *pChf ) )
			break;
		if ( !rcBuildRegions( &ctx, *pChf, cfg.borderSize, cfg.minRegionArea, cfg.mergeRegionArea ) )
			break;
		if ( !rcBuildContours( &ctx, *pChf, cfg.maxSimplificationError, cfg.maxEdgeLen, *pCset ) )
			break;
		if ( pCset->nconts == 0 )
			break;
		if ( !rcBuildPolyMesh( &ctx, *pCset, cfg.maxVertsPerPoly, *pPm ) )
			break;
		if ( !rcBuildPolyMeshDetail( &ctx, *pPm, *pChf, cfg.detailSampleDist, cfg.detailSampleMaxError, *pDm ) )
			break;
		if ( pPm->npolys == 0 )
			break;
		if ( pPm->nverts >= 0xffff )
		{
			fprintf( stderr, "tile %d,%d: too many vertices (%d)\n", tx, tz, pPm->nverts );
			break;
		}
		// A polygon without detail triangles (Recast: "Walk towards polygon center failed") makes Detour's
		// closestPointOnPoly read NULL; flags 0 keeps every query filter away from it (the loader does the same).
		for ( int i = 0; i < pPm->npolys; ++i )
		{
			pPm->flags[i] = pDm->meshes[i * 4 + 3] > 0 ? 1 : 0;
			if ( pPm->areas[i] == RC_WALKABLE_AREA )
				pPm->areas[i] = 0;
		}

		dtNavMeshCreateParams p;
		memset( &p, 0, sizeof( p ) );
		p.verts = pPm->verts;
		p.vertCount = pPm->nverts;
		p.polys = pPm->polys;
		p.polyAreas = pPm->areas;
		p.polyFlags = pPm->flags;
		p.polyCount = pPm->npolys;
		p.nvp = pPm->nvp;
		p.detailMeshes = pDm->meshes;
		p.detailVerts = pDm->verts;
		p.detailVertsCount = pDm->nverts;
		p.detailTris = pDm->tris;
		p.detailTriCount = pDm->ntris;
		p.walkableHeight = s.fWalkableHeight;
		p.walkableRadius = fRadius;
		p.walkableClimb = s.fWalkableClimb;
		p.tileX = tx;
		p.tileY = tz;
		p.tileLayer = 0;
		rcVcopy( p.bmin, pPm->bmin );
		rcVcopy( p.bmax, pPm->bmax );
		p.cs = cfg.cs;
		p.ch = cfg.ch;
		p.buildBvTree = true;
		if ( !dtCreateNavMeshData( &p, &pData, &nDataSize ) )
		{
			fprintf( stderr, "tile %d,%d: dtCreateNavMeshData failed (polys %d)\n", tx, tz, pPm->npolys );
			pData = NULL;
			nDataSize = 0;
		}
	} while ( false );
	rcFreeContourSet( pCset );
	rcFreePolyMesh( pPm );
	rcFreePolyMeshDetail( pDm );
	return pData;
}

// One tile for every radius class. vecShapes / vecRadius are sorted by DESCENDING radius;
// vecOut[k] / vecSt[k] follow the same order.
static void BuildTileAllRadii( CBakeContext& ctx, const sGROUP_GEOM& g, const sBAKE_SETTINGS& s, float fCellHeight, iMesh* pMesh,
							   const std::vector<iShape*>& vecShapes, const std::vector<float>& vecRadius, int tx, int tz,
							   std::vector< std::pair<unsigned char*, int> >& vecOut, std::vector<sBAKE_STATS>& vecSt )
{
	const size_t nRadii = vecShapes.size();
	vecOut.assign( nRadii, std::make_pair( (unsigned char*)NULL, 0 ) );
	const std::vector<int>& vecTileTris = g.vecTileTris[(size_t)tz * g.nTilesX + tx];
	if ( vecTileTris.empty() || nRadii == 0 )
		return;

	double t0 = NowSec();
	rcConfig cfg;
	InitTileConfig( cfg, g, s, fCellHeight, tx, tz );

	rcHeightfield* pHf = rcAllocHeightfield();
	rcCompactHeightfield* pChf = rcAllocCompactHeightfield();
	bool bOk = false;
	do
	{
		if ( !rcCreateHeightfield( &ctx, *pHf, cfg.width, cfg.height, cfg.bmin, cfg.bmax, cfg.cs, cfg.ch ) )
			break;
		std::vector<int> vecTris;
		vecTris.reserve( vecTileTris.size() * 3 );
		for ( size_t i = 0; i < vecTileTris.size(); ++i )
			for ( int k = 0; k < 3; ++k )
				vecTris.push_back( g.vecTris[(size_t)vecTileTris[i] * 3 + k] );
		// Every PathEngine ground face is walkable by definition (no slope filter).
		std::vector<unsigned char> vecAreas( vecTileTris.size(), RC_WALKABLE_AREA );
		if ( !rcRasterizeTriangles( &ctx, &g.vecVerts[0], (int)( g.vecVerts.size() / 3 ), &vecTris[0], &vecAreas[0],
									(int)vecTileTris.size(), *pHf, cfg.walkableClimb ) )
			break;
		if ( !rcBuildCompactHeightfield( &ctx, cfg.walkableHeight, cfg.walkableClimb, *pHf, *pChf ) )
			break;
		bOk = true;
	} while ( false );
	vecSt[0].dRecastSec += NowSec() - t0;
	if ( !bOk )
	{
		rcFreeHeightField( pHf );
		rcFreeCompactHeightfield( pChf );
		return;
	}

	// PathEngine sampling, once for all radii. uiFree[i]: index (descending order) of the first radius for
	// which the span is free; nRadii = blocked for all; 0xFF = no span (null area) / not on the PathEngine ground.
	double tPE = NowSec();
	const tSigned32 nVert = (tSigned32)std::max( 50.f, ( s.fWalkableClimb + cfg.ch ) * 100.f );
	const tSigned32 nHorizRetry = (tSigned32)( cfg.cs * 50.f );
	const int nSpans = pChf->spanCount;
	std::vector<unsigned char> vecFirstFree( (size_t)nSpans, 0xFF );
	long long llSpans = 0, llOff = 0, llTests = 0;
	for ( int z = 0; z < pChf->height; ++z )
	{
		for ( int x = 0; x < pChf->width; ++x )
		{
			const rcCompactCell& c = pChf->cells[x + z * pChf->width];
			for ( int i = (int)c.index, ni = (int)( c.index + c.count ); i < ni; ++i )
			{
				if ( pChf->areas[i] == RC_NULL_AREA )
					continue;
				++llSpans;
				const float wx = pChf->bmin[0] + ( x + 0.5f ) * cfg.cs;
				const float wz = pChf->bmin[2] + ( z + 0.5f ) * cfg.cs;
				const float wy = pChf->bmin[1] + pChf->spans[i].y * cfg.ch;
				cPosition pos = PENear( pMesh, wx, wy, wz, 0, nVert );
				if ( pos.cell == -1 )
					pos = PENear( pMesh, wx, wy, wz, nHorizRetry, nVert );
				if ( pos.cell == -1 )
				{
					++llOff;
					continue;
				}
				size_t k = 0;
				while ( k < nRadii )
				{
					++llTests;
					if ( !pMesh->testPointCollision( vecShapes[k], NULL, pos ) )
						break;
					++k;
				}
				vecFirstFree[i] = (unsigned char)k;
			}
		}
	}
	vecSt[0].dPESec += NowSec() - tPE;
	vecSt[0].llPETests += llTests;

	for ( size_t k = 0; k < nRadii; ++k )
	{
		t0 = NowSec();
		// A fresh compact heightfield per radius (regions are written into it), same as a separate bake.
		rcCompactHeightfield* pChfK = pChf;
		if ( k > 0 )
		{
			pChfK = rcAllocCompactHeightfield();
			if ( !rcBuildCompactHeightfield( &ctx, cfg.walkableHeight, cfg.walkableClimb, *pHf, *pChfK ) || pChfK->spanCount != nSpans )
			{
				fprintf( stderr, "tile %d,%d: compact heightfield rebuild mismatch\n", tx, tz );
				rcFreeCompactHeightfield( pChfK );
				continue;
			}
		}
		long long llBlocked = 0;
		for ( int i = 0; i < nSpans; ++i )
		{
			if ( pChfK->areas[i] == RC_NULL_AREA )
				continue;
			const unsigned char byFree = vecFirstFree[i];
			if ( byFree == 0xFF )
				pChfK->areas[i] = RC_NULL_AREA;
			else if ( k < byFree )
			{
				pChfK->areas[i] = RC_NULL_AREA;
				++llBlocked;
			}
		}
		vecSt[k].llSpans += llSpans;
		vecSt[k].llOffGround += llOff;
		vecSt[k].llBlocked += llBlocked;

		int nSize = 0;
		unsigned char* pData = FinishTile( ctx, cfg, pChfK, s, vecRadius[k], tx, tz, nSize );
		vecOut[k] = std::make_pair( pData, nSize );
		if ( pChfK != pChf )
			rcFreeCompactHeightfield( pChfK );
		vecSt[k].dRecastSec += NowSec() - t0;
	}

	rcFreeHeightField( pHf );
	rcFreeCompactHeightfield( pChf );
}

static unsigned int NextPow2( unsigned int v )
{
	v--;
	v |= v >> 1; v |= v >> 2; v |= v >> 4; v |= v >> 8; v |= v >> 16;
	return v + 1;
}

static unsigned int ILog2( unsigned int v )
{
	unsigned int r = 0;
	while ( v > 1 ) { v >>= 1; ++r; }
	return r;
}


//////////////////////////////////////////////////////////////////////////
// Arguments
//////////////////////////////////////////////////////////////////////////

struct sARGS
{
	std::string		strMode, strPE, strNavi, strOut;
	unsigned int	uiWorld;
	float			fCell;
	int				nTile;
	int				nSamples;
	int				nThreads;
	std::vector<unsigned int> vecGroups;	// empty = all
	std::vector<int>	vecRadiiCm;			// empty = all
	int				nRowFrom, nRowTo;		// -1 = all
	bool			bNoGround;
	bool			bPlan;
	sARGS( void ) : uiWorld( 0xffffffffu ), fCell( 0.25f ), nTile( 128 ), nSamples( 20000 ), nThreads( 1 ),
		nRowFrom( -1 ), nRowTo( -1 ), bNoGround( false ), bPlan( false ) {}

	bool IsWholeWorld( void ) const { return vecGroups.empty() && vecRadiiCm.empty() && nRowFrom < 0 && nRowTo < 0 && !bPlan; }
};

static void ParseUIntList( const std::string& v, std::vector<unsigned int>& vecOut )
{
	const char* p = v.c_str();
	while ( *p )
	{
		char* pEnd = NULL;
		unsigned long ul = strtoul( p, &pEnd, 10 );
		if ( pEnd == p ) { ++p; continue; }
		vecOut.push_back( (unsigned int)ul );
		p = pEnd;
		while ( *p == ',' || *p == ' ' ) ++p;
	}
}

static bool ParseArgs( int argc, char** argv, sARGS& a )
{
	if ( argc < 2 )
		return false;
	a.strMode = argv[1];
	for ( int i = 2; i < argc; ++i )
	{
		std::string k = argv[i];
		if ( k == "--no-ground" ) { a.bNoGround = true; continue; }
		if ( k == "--plan" ) { a.bPlan = true; continue; }
		if ( i + 1 >= argc ) { fprintf( stderr, "option %s needs a value\n", k.c_str() ); return false; }
		std::string v = argv[++i];
		if ( k == "--pe" ) a.strPE = v;
		else if ( k == "--navi" ) a.strNavi = v;
		else if ( k == "--out" ) a.strOut = v;
		else if ( k == "--world" ) a.uiWorld = (unsigned int)strtoul( v.c_str(), NULL, 10 );
		else if ( k == "--cell" ) a.fCell = (float)atof( v.c_str() );
		else if ( k == "--tile" ) a.nTile = atoi( v.c_str() );
		else if ( k == "--samples" ) a.nSamples = atoi( v.c_str() );
		else if ( k == "--threads" ) a.nThreads = std::max( 1, atoi( v.c_str() ) );
		else if ( k == "--groups" ) ParseUIntList( v, a.vecGroups );
		else if ( k == "--radii" )
		{
			std::vector<unsigned int> vec;
			ParseUIntList( v, vec );
			for ( size_t j = 0; j < vec.size(); ++j ) a.vecRadiiCm.push_back( (int)vec[j] );
		}
		else if ( k == "--rows" )
		{
			if ( sscanf_s( v.c_str(), "%d-%d", &a.nRowFrom, &a.nRowTo ) != 2 || a.nRowFrom < 0 || a.nRowTo < a.nRowFrom )
			{
				fprintf( stderr, "--rows z0-z1\n" );
				return false;
			}
		}
		else { fprintf( stderr, "unknown option %s\n", k.c_str() ); return false; }
	}
	if ( a.strNavi.empty() || a.strOut.empty() || a.uiWorld == 0xffffffffu )
		return false;
	if ( a.strMode == "index" )
		return true;
	return ( a.strMode == "bake" || a.strMode == "compare" ) && !a.strPE.empty();
}


//////////////////////////////////////////////////////////////////////////
// Output files
//////////////////////////////////////////////////////////////////////////

// Part files: the navmesh header with uiReserved = { NAVI_BAKE_PART_MAGIC, row from, row to, rows of the group }
#define NAVI_BAKE_PART_MAGIC	0x54524150u		// "PART"

static std::string PartFileName( unsigned int uiGroup, int nCm, int z0, int z1 )
{
	char szBuf[96];
	sprintf_s( szBuf, ".part%05d-%05d", z0, z1 );
	return NaviDt::NavMeshFileName( uiGroup, (uint32_t)nCm ) + szBuf;
}

static bool WriteNavMesh( const std::string& strFile, const sNAVI_DT_NAVMESH_HEADER& sHdr,
						  const std::vector< std::pair< std::pair<int, int>, std::pair<unsigned char*, int> > >& vecTiles, long long& llBytes )
{
	llBytes = 0;
	std::string strTmp = strFile + ".tmp";
	FILE* pOut = NULL;
	if ( fopen_s( &pOut, strTmp.c_str(), "wb" ) != 0 || NULL == pOut )
	{
		fprintf( stderr, "can not write %s\n", strTmp.c_str() );
		return false;
	}
	bool bOk = fwrite( &sHdr, sizeof( sHdr ), 1, pOut ) == 1;
	for ( size_t t = 0; bOk && t < vecTiles.size(); ++t )
	{
		sNAVI_DT_NAVMESH_TILE sTile;
		sTile.nTileX = vecTiles[t].first.first;
		sTile.nTileY = vecTiles[t].first.second;
		sTile.uiDataSize = (uint32_t)vecTiles[t].second.second;
		bOk = fwrite( &sTile, sizeof( sTile ), 1, pOut ) == 1 && fwrite( vecTiles[t].second.first, 1, sTile.uiDataSize, pOut ) == sTile.uiDataSize;
		llBytes += sTile.uiDataSize;
	}
	bOk = ( fclose( pOut ) == 0 ) && bOk;
	if ( !bOk || !MoveFileExA( strTmp.c_str(), strFile.c_str(), MOVEFILE_REPLACE_EXISTING ) )
	{
		fprintf( stderr, "can not write %s\n", strFile.c_str() );
		DeleteFileA( strTmp.c_str() );
		return false;
	}
	return true;
}

static void FillIndexHeader( sNAVI_DT_INDEX_HEADER& sHeader, const sARGS& a, const sWORLD_INFO& sInfo, const sBAKE_SETTINGS& s, uint32_t uiGroups )
{
	memset( &sHeader, 0, sizeof( sHeader ) );
	sHeader.uiMagic = NAVI_DT_MAGIC_INDEX;
	sHeader.uiVersion = NAVI_DT_FORMAT_VERSION;
	sHeader.uiWorldID = a.uiWorld;
	sHeader.uiWorldType = sInfo.uiType == 0 ? eNAVI_DT_WORLD_OUTDOOR : eNAVI_DT_WORLD_INDOOR;
	sHeader.uiRadiusCount = (uint32_t)sInfo.vecAgents.size();
	for ( size_t i = 0; i < sInfo.vecAgents.size(); ++i )
		sHeader.auiRadiusCm[i] = (uint32_t)RadiusCm( sInfo.vecAgents[i] );
	sHeader.uiGroupCount = uiGroups;
	sHeader.sParams.fCellSize = s.fCellSize;
	sHeader.sParams.fCellHeight = s.fCellHeight;
	sHeader.sParams.fWalkableClimb = s.fWalkableClimb;
	sHeader.sParams.fWalkableHeight = s.fWalkableHeight;
	sHeader.sParams.nTileSizeCells = s.nTileSize;
	sHeader.sParams.fMaxEdgeLen = s.fMaxEdgeLen;
	sHeader.sParams.fMaxSimplificationError = s.fMaxError;
	sHeader.sParams.fDetailSampleDist = s.fDetailSampleDist;
	sHeader.sParams.fDetailSampleMaxError = s.fDetailMaxError;
	sHeader.uiBakeTimeUtc = (uint32_t)time( NULL );
}

static bool WriteIndex( const std::string& strOutDir, const sNAVI_DT_INDEX_HEADER& sHeader, const std::vector<sNAVI_DT_INDEX_GROUP>& vecIndex )
{
	const std::string strIdx = Join( strOutDir, NAVI_DT_INDEX_FILE_NAME );
	FILE* pIdx = NULL;
	if ( fopen_s( &pIdx, strIdx.c_str(), "wb" ) != 0 || NULL == pIdx )
	{
		fprintf( stderr, "can not write %s\n", strIdx.c_str() );
		return false;
	}
	fwrite( &sHeader, sizeof( sHeader ), 1, pIdx );
	if ( !vecIndex.empty() )
		fwrite( &vecIndex[0], sizeof( sNAVI_DT_INDEX_GROUP ), vecIndex.size(), pIdx );
	fclose( pIdx );
	return true;
}


//////////////////////////////////////////////////////////////////////////
// bake
//////////////////////////////////////////////////////////////////////////

static int Bake( const sARGS& a )
{
	char szWorld[32];
	sprintf_s( szWorld, "%u", a.uiWorld );
	const std::string strWorldDir = Join( a.strNavi, szWorld );
	const std::string strPEDir = Join( strWorldDir, "pathengine" );
	const std::string strOutDir = Join( a.strOut, szWorld );

	sWORLD_INFO sInfo;
	if ( !ReadWorldInfo( Join( strWorldDir, "worldinfo.dat" ), sInfo ) )
	{
		fprintf( stderr, "can not read %s\\worldinfo.dat\n", strWorldDir.c_str() );
		return 2;
	}
	if ( sInfo.vecAgents.size() > NAVI_DT_MAX_RADIUS_CLASSES )
	{
		fprintf( stderr, "world %u: %u agent radii, format holds %d\n", a.uiWorld, (unsigned)sInfo.vecAgents.size(), NAVI_DT_MAX_RADIUS_CLASSES );
		return 2;
	}
	std::vector<unsigned int> vecAllGroups, vecGroups;
	GroupFiles( strPEDir, vecAllGroups );
	if ( vecAllGroups.empty() )
	{
		fprintf( stderr, "world %u: no pathengine\\*.mf\n", a.uiWorld );
		return 2;
	}
	for ( size_t i = 0; i < vecAllGroups.size(); ++i )
		if ( a.vecGroups.empty() || std::find( a.vecGroups.begin(), a.vecGroups.end(), vecAllGroups[i] ) != a.vecGroups.end() )
			vecGroups.push_back( vecAllGroups[i] );
	const bool bWhole = a.IsWholeWorld();

	iPathEngine* pEngine = LoadPathEngine( a.strPE );
	if ( NULL == pEngine )
		return 3;

	CreateDirectoryA( a.strOut.c_str(), NULL );
	CreateDirectoryA( strOutDir.c_str(), NULL );

	sBAKE_SETTINGS s;
	s.fCellSize = a.fCell;
	s.nTileSize = a.nTile;

	printf( "world %u %s (%s) groups %u/%u radii", a.uiWorld, sInfo.strName.c_str(), sInfo.uiType == 0 ? "outdoor" : "indoor",
			(unsigned)vecGroups.size(), (unsigned)vecAllGroups.size() );
	for ( size_t i = 0; i < sInfo.vecAgents.size(); ++i )
		printf( " %d", RadiusCm( sInfo.vecAgents[i] ) );
	printf( "cm, cell %.2fm tile %d, threads %d%s\n", s.fCellSize, s.nTileSize, a.nThreads, a.bPlan ? ", plan" : "" );
	fflush( stdout );

	std::vector<sNAVI_DT_INDEX_GROUP> vecIndex;
	double dStart = NowSec();
	sBAKE_STATS stTotal;

	for ( size_t gi = 0; gi < vecGroups.size(); ++gi )
	{
		const unsigned int uiGroup = vecGroups[gi];
		std::string strMf;
		GroupPEFile( strPEDir, uiGroup, -1, "mf", strMf );
		std::vector<char> vecMf;
		if ( !ReadFileBytes( strMf, vecMf ) || vecMf.empty() )
		{
			fprintf( stderr, "can not read %s\n", strMf.c_str() );
			return 4;
		}
		double tLoad = NowSec();
		iMesh* pMesh = pEngine->loadMeshFromBuffer( "tok", &vecMf[0], (tUnsigned32)vecMf.size(), NULL );
		if ( NULL == pMesh )
		{
			fprintf( stderr, "PathEngine can not load %s\n", strMf.c_str() );
			return 4;
		}

		sNAVI_DT_INDEX_GROUP sIdx;
		memset( &sIdx, 0, sizeof( sIdx ) );
		sIdx.uiGroupID = uiGroup;
		sIdx.uiSourceMeshCrc = NaviDtCrc32( &vecMf[0], vecMf.size() );
		sIdx.uiSourceMeshSize = (uint32_t)vecMf.size();
		std::vector<char>().swap( vecMf );

		// 1. ground
		std::vector<float> vecVerts;
		std::vector<uint32_t> vecTris;
		ExtractGround( pMesh, vecVerts, vecTris );
		sIdx.uiGroundTriCount = (uint32_t)( vecTris.size() / 3 );
		NaviDt::GroundMesh clGround;
		clGround.Build( uiGroup, vecVerts, vecTris, 4.f );
		std::string strError;
		if ( !a.bNoGround && !clGround.Save( Join( strOutDir, NaviDt::GroundFileName( uiGroup ) ), strError ) )
		{
			fprintf( stderr, "%s\n", strError.c_str() );
			return 5;
		}
		memcpy( sIdx.afBMin, clGround.GetHeader().afBMin, sizeof( sIdx.afBMin ) );
		memcpy( sIdx.afBMax, clGround.GetHeader().afBMax, sizeof( sIdx.afBMax ) );

		sGROUP_GEOM g;
		g.vecVerts.swap( vecVerts );
		g.vecTris.assign( vecTris.begin(), vecTris.end() );
		std::vector<uint32_t>().swap( vecTris );
		memcpy( g.afBMin, sIdx.afBMin, sizeof( g.afBMin ) );
		memcpy( g.afBMax, sIdx.afBMax, sizeof( g.afBMax ) );
		// Tile size of this group: --tile, raised in steps of 32 cells when the group (2048 m + overlap in the
		// big outdoor worlds) would need more than 4096 tiles, the most a 32-bit dtPolyRef holds with >= 1024
		// polys per tile. Each .dtnav records its own tile width, so groups of one world may differ.
		sBAKE_SETTINGS sG = s;
		float fTileWorld = sG.nTileSize * sG.fCellSize;
		for ( ;; )
		{
			fTileWorld = sG.nTileSize * sG.fCellSize;
			BucketTriangles( g, fTileWorld, 3.5f * sG.fCellSize );
			const unsigned int uiTry = (unsigned int)( g.nTilesX * g.nTilesZ );
			if ( ILog2( NextPow2( std::max( 1u, uiTry ) ) ) <= 12 || sG.nTileSize >= 1024 )
				break;
			sG.nTileSize += 32;
		}

		// Heightfield resolution: the whole group height range must fit in RC_SPAN_MAX_HEIGHT cells.
		float fCellHeight = s.fCellHeight > 0.f ? s.fCellHeight : 0.1f;
		const float fRange = ( g.afBMax[1] - g.afBMin[1] ) + 2.f;
		if ( fRange / fCellHeight > RC_SPAN_MAX_HEIGHT - 16 )
			fCellHeight = fRange / ( RC_SPAN_MAX_HEIGHT - 16 );

		const unsigned int uiTiles = (unsigned int)( g.nTilesX * g.nTilesZ );
		const unsigned int uiTileBits = ILog2( NextPow2( std::max( 1u, uiTiles ) ) );
		if ( uiTileBits > 12 )
		{
			fprintf( stderr, "group %u: %u tiles do not fit a 32-bit dtPolyRef with >= 1024 polys per tile (raise --tile)\n", uiGroup, uiTiles );
			return 6;
		}
		const unsigned int uiPolyBits = std::min( 16u, 22u - uiTileBits );

		size_t nTilesWithTris = 0;
		for ( size_t t = 0; t < g.vecTileTris.size(); ++t )
			if ( !g.vecTileTris[t].empty() )
				++nTilesWithTris;

		if ( a.bPlan )
		{
			// machine-readable line for navibake_all.py
			printf( "PLAN group %u tiles %d %d used %u tris %u load %.2f tilesize %d\n", uiGroup, g.nTilesX, g.nTilesZ, (unsigned)nTilesWithTris,
					sIdx.uiGroundTriCount, NowSec() - tLoad, sG.nTileSize );
			fflush( stdout );
			pEngine->deleteAllObjects();
			continue;
		}

		const int z0 = a.nRowFrom < 0 ? 0 : std::min( a.nRowFrom, g.nTilesZ - 1 );
		const int z1 = a.nRowTo < 0 ? g.nTilesZ - 1 : std::min( a.nRowTo, g.nTilesZ - 1 );
		const bool bWholeRows = ( z0 == 0 && z1 == g.nTilesZ - 1 );
		if ( a.nRowFrom >= g.nTilesZ )
		{
			printf( "  group %u: rows %d-%d outside the %d rows, nothing to do\n", uiGroup, a.nRowFrom, a.nRowTo, g.nTilesZ );
			pEngine->deleteAllObjects();
			continue;
		}

		printf( "  group %u: %u ground tris, bounds (%.0f %.0f %.0f)-(%.0f %.0f %.0f), %dx%d tiles of %d cells (%u used), rows %d-%d, ch %.3f, mesh load %.1fs\n", uiGroup,
				sIdx.uiGroundTriCount, g.afBMin[0], g.afBMin[1], g.afBMin[2], g.afBMax[0], g.afBMax[1], g.afBMax[2], g.nTilesX, g.nTilesZ, sG.nTileSize,
				(unsigned)nTilesWithTris, z0, z1, fCellHeight, NowSec() - tLoad );
		fflush( stdout );

		// Radius classes of this run, with their collision preprocess
		std::vector<int> vecRi;			// indices into sInfo.vecAgents
		std::vector<iShape*> vecShapeOf( sInfo.vecAgents.size(), (iShape*)NULL );
		for ( size_t ri = 0; ri < sInfo.vecAgents.size(); ++ri )
		{
			const int nCm = RadiusCm( sInfo.vecAgents[ri] );
			if ( !a.vecRadiiCm.empty() && std::find( a.vecRadiiCm.begin(), a.vecRadiiCm.end(), nCm ) == a.vecRadiiCm.end() )
				continue;
			std::string strCf;
			GroupPEFile( strPEDir, uiGroup, nCm, "cf", strCf );
			std::vector<char> vecCf;
			if ( !ReadFileBytes( strCf, vecCf ) || vecCf.empty() )
			{
				fprintf( stderr, "  missing %s: radius %dcm baked without obstacles is NOT allowed, skipped\n", strCf.c_str(), nCm );
				continue;
			}
			iShape* pShape = NewDiamond( pEngine, sInfo.vecAgents[ri] );
			pMesh->loadCollisionPreprocessFor( pShape, &vecCf[0], (tUnsigned32)vecCf.size() );
			vecShapeOf[ri] = pShape;
			vecRi.push_back( (int)ri );
		}
		// descending radius order for the nested PathEngine tests
		std::vector<int> vecDesc = vecRi;
		std::stable_sort( vecDesc.begin(), vecDesc.end(), [&]( int l, int r ) { return sInfo.vecAgents[l] > sInfo.vecAgents[r]; } );
		std::vector<iShape*> vecShapes;
		std::vector<float> vecRadius;
		for ( size_t k = 0; k < vecDesc.size(); ++k )
		{
			vecShapes.push_back( vecShapeOf[vecDesc[k]] );
			vecRadius.push_back( sInfo.vecAgents[vecDesc[k]] );
		}
		const size_t nK = vecShapes.size();

		// Tiles of this run, built by a pool of threads; results kept in tile order (deterministic output)
		std::vector< std::pair<int, int> > vecJobs;
		for ( int tz = z0; tz <= z1; ++tz )
			for ( int tx = 0; tx < g.nTilesX; ++tx )
				vecJobs.push_back( std::make_pair( tx, tz ) );
		std::vector< std::vector< std::pair<unsigned char*, int> > > vecResults( vecJobs.size() );
		std::atomic<size_t> nNext( 0 );
		const int nThreads = std::max( 1, std::min( a.nThreads, (int)vecJobs.size() ) );
		std::vector< std::vector<sBAKE_STATS> > vecThreadSt( (size_t)nThreads, std::vector<sBAKE_STATS>( std::max<size_t>( 1, nK ) ) );
		double t0 = NowSec();
		auto Worker = [&]( int nThread )
		{
			CBakeContext ctx;
			for ( ;; )
			{
				const size_t j = nNext.fetch_add( 1 );
				if ( j >= vecJobs.size() )
					break;
				BuildTileAllRadii( ctx, g, sG, fCellHeight, pMesh, vecShapes, vecRadius, vecJobs[j].first, vecJobs[j].second, vecResults[j], vecThreadSt[nThread] );
			}
		};
		if ( nK > 0 )
		{
			if ( nThreads == 1 )
				Worker( 0 );
			else
			{
				std::vector<std::thread> vecT;
				for ( int i = 0; i < nThreads; ++i )
					vecT.push_back( std::thread( Worker, i ) );
				for ( size_t i = 0; i < vecT.size(); ++i )
					vecT[i].join();
			}
		}
		std::vector<sBAKE_STATS> vecSt( std::max<size_t>( 1, nK ) );
		for ( int i = 0; i < nThreads; ++i )
			for ( size_t k = 0; k < vecSt.size(); ++k )
				vecSt[k].Add( vecThreadSt[i][k] );

		// Write one file per radius (ascending worldinfo order, like before)
		for ( size_t ri = 0; ri < sInfo.vecAgents.size(); ++ri )
		{
			size_t k = std::find( vecDesc.begin(), vecDesc.end(), (int)ri ) - vecDesc.begin();
			if ( k >= nK )
				continue;
			const int nCm = RadiusCm( sInfo.vecAgents[ri] );

			std::vector< std::pair< std::pair<int, int>, std::pair<unsigned char*, int> > > vecTiles;
			for ( size_t j = 0; j < vecJobs.size(); ++j )
				if ( vecResults[j].size() > k && vecResults[j][k].first )
					vecTiles.push_back( std::make_pair( vecJobs[j], vecResults[j][k] ) );

			sNAVI_DT_NAVMESH_HEADER sHdr;
			memset( &sHdr, 0, sizeof( sHdr ) );
			sHdr.uiMagic = NAVI_DT_MAGIC_NAVMESH;
			sHdr.uiVersion = NAVI_DT_FORMAT_VERSION;
			sHdr.uiGroupID = uiGroup;
			sHdr.uiRadiusCm = (uint32_t)nCm;
			memcpy( sHdr.afOrig, g.afBMin, sizeof( sHdr.afOrig ) );
			sHdr.fTileWidth = fTileWorld;
			sHdr.fTileHeight = fTileWorld;
			sHdr.nMaxTiles = (int32_t)NextPow2( std::max( 1u, uiTiles ) );
			sHdr.nMaxPolys = (int32_t)( 1u << uiPolyBits );
			sHdr.uiTileCount = (uint32_t)vecTiles.size();
			std::string strNav;
			if ( bWholeRows )
				strNav = Join( strOutDir, NaviDt::NavMeshFileName( uiGroup, (uint32_t)nCm ) );
			else
			{
				sHdr.uiReserved[0] = NAVI_BAKE_PART_MAGIC;
				sHdr.uiReserved[1] = (uint32_t)z0;
				sHdr.uiReserved[2] = (uint32_t)z1;
				sHdr.uiReserved[3] = (uint32_t)g.nTilesZ;
				strNav = Join( strOutDir, PartFileName( uiGroup, nCm, z0, z1 ) );
			}
			long long llBytes = 0;
			if ( !WriteNavMesh( strNav, sHdr, vecTiles, llBytes ) )
				return 5;
			int nMaxPolysSeen = 0;
			for ( size_t t = 0; t < vecTiles.size(); ++t )
				nMaxPolysSeen = std::max( nMaxPolysSeen, ( (const dtMeshHeader*)vecTiles[t].second.first )->polyCount );
			if ( nMaxPolysSeen > sHdr.nMaxPolys )
				fprintf( stderr, "  WARNING: a tile has %d polys, navmesh holds %d per tile (lower --tile)\n", nMaxPolysSeen, sHdr.nMaxPolys );

			sIdx.auiTileCount[ri] = (uint32_t)vecTiles.size();
			printf( "    r=%3dcm: %4u tiles %8.1f KB  spans %lld (blocked %lld, off-ground %lld)  recast %.2fs\n",
					nCm, (unsigned)vecTiles.size(), llBytes / 1024.0, vecSt[k].llSpans, vecSt[k].llBlocked, vecSt[k].llOffGround, vecSt[k].dRecastSec );
		}
		for ( size_t j = 0; j < vecResults.size(); ++j )
			for ( size_t k = 0; k < vecResults[j].size(); ++k )
				if ( vecResults[j][k].first )
					dtFree( vecResults[j][k].first );

		sBAKE_STATS stGroup;
		for ( size_t k = 0; k < vecSt.size(); ++k )
			stGroup.Add( vecSt[k] );
		printf( "    group %u: pathengine %lld tests for %lld spans x %u radii (%.2f per span), pe %.2fs (thread sum) recast %.2fs, wall %.2fs\n",
				uiGroup, stGroup.llPETests, nK ? vecSt[0].llSpans : 0, (unsigned)nK,
				( nK && vecSt[0].llSpans ) ? (double)stGroup.llPETests / vecSt[0].llSpans : 0.0, stGroup.dPESec, stGroup.dRecastSec, NowSec() - t0 );
		fflush( stdout );
		stTotal.Add( stGroup );
		vecIndex.push_back( sIdx );
		pEngine->deleteAllObjects();
	}

	if ( bWhole )
	{
		sNAVI_DT_INDEX_HEADER sHeader;
		FillIndexHeader( sHeader, a, sInfo, s, (uint32_t)vecIndex.size() );
		if ( !WriteIndex( strOutDir, sHeader, vecIndex ) )
			return 5;
	}

	printf( "baked world %u%s in %.1fs (pathengine %.1fs, recast %.1fs, %lld pe tests), output %.1f KB in %s, peak memory %.1f MB\n", a.uiWorld,
			bWhole ? "" : " (part)", NowSec() - dStart, stTotal.dPESec, stTotal.dRecastSec, stTotal.llPETests,
			DirBytes( strOutDir ) / 1024.0, strOutDir.c_str(), PeakWorkingSetBytes() / 1048576.0 );
	return 0;
}


//////////////////////////////////////////////////////////////////////////
// index: merge part files, write navi_detour.idx (no PathEngine needed)
//////////////////////////////////////////////////////////////////////////

static bool ReadHeaderBytes( const std::string& strFile, void* pOut, size_t nSize )
{
	FILE* pFile = NULL;
	if ( fopen_s( &pFile, strFile.c_str(), "rb" ) != 0 || NULL == pFile )
		return false;
	bool bOk = fread( pOut, 1, nSize, pFile ) == nSize;
	fclose( pFile );
	return bOk;
}

static bool MergeParts( const std::string& strOutDir, unsigned int uiGroup, int nCm, bool& bMerged )
{
	bMerged = false;
	std::vector<std::string> vecParts;
	ListFiles( strOutDir, ( NaviDt::NavMeshFileName( uiGroup, (uint32_t)nCm ) + ".part*" ).c_str(), vecParts );
	if ( vecParts.empty() )
		return true;

	struct sPART { int z0, z1, rows; std::string strFile; sNAVI_DT_NAVMESH_HEADER sHdr; };
	std::vector<sPART> vec;
	for ( size_t i = 0; i < vecParts.size(); ++i )
	{
		if ( vecParts[i].size() > 4 && vecParts[i].compare( vecParts[i].size() - 4, 4, ".tmp" ) == 0 )
			continue;
		sPART p;
		p.strFile = Join( strOutDir, vecParts[i] );
		if ( !ReadHeaderBytes( p.strFile, &p.sHdr, sizeof( p.sHdr ) ) || p.sHdr.uiMagic != NAVI_DT_MAGIC_NAVMESH || p.sHdr.uiReserved[0] != NAVI_BAKE_PART_MAGIC )
		{
			fprintf( stderr, "bad part file %s\n", p.strFile.c_str() );
			return false;
		}
		p.z0 = (int)p.sHdr.uiReserved[1];
		p.z1 = (int)p.sHdr.uiReserved[2];
		p.rows = (int)p.sHdr.uiReserved[3];
		vec.push_back( p );
	}
	std::sort( vec.begin(), vec.end(), []( const sPART& l, const sPART& r ) { return l.z0 < r.z0; } );
	int nExpect = 0;
	for ( size_t i = 0; i < vec.size(); ++i )
	{
		if ( vec[i].z0 != nExpect || vec[i].rows != vec[0].rows || memcmp( vec[i].sHdr.afOrig, vec[0].sHdr.afOrig, sizeof( vec[0].sHdr.afOrig ) ) != 0 )
		{
			fprintf( stderr, "group %u r=%d: parts do not cover the rows contiguously (expected row %d, got %s)\n", uiGroup, nCm, nExpect, vec[i].strFile.c_str() );
			return false;
		}
		nExpect = vec[i].z1 + 1;
	}
	if ( nExpect != vec[0].rows )
	{
		fprintf( stderr, "group %u r=%d: parts end at row %d of %d\n", uiGroup, nCm, nExpect, vec[0].rows );
		return false;
	}

	sNAVI_DT_NAVMESH_HEADER sHdr = vec[0].sHdr;
	memset( sHdr.uiReserved, 0, sizeof( sHdr.uiReserved ) );
	sHdr.uiTileCount = 0;
	for ( size_t i = 0; i < vec.size(); ++i )
		sHdr.uiTileCount += vec[i].sHdr.uiTileCount;

	const std::string strFinal = Join( strOutDir, NaviDt::NavMeshFileName( uiGroup, (uint32_t)nCm ) );
	const std::string strTmp = strFinal + ".tmp";
	FILE* pOut = NULL;
	if ( fopen_s( &pOut, strTmp.c_str(), "wb" ) != 0 || NULL == pOut )
		return false;
	bool bOk = fwrite( &sHdr, sizeof( sHdr ), 1, pOut ) == 1;
	for ( size_t i = 0; bOk && i < vec.size(); ++i )
	{
		std::vector<char> vecData;
		if ( !ReadFileBytes( vec[i].strFile, vecData ) || vecData.size() < sizeof( sNAVI_DT_NAVMESH_HEADER ) )
		{
			bOk = false;
			break;
		}
		const size_t nBody = vecData.size() - sizeof( sNAVI_DT_NAVMESH_HEADER );
		if ( nBody )
			bOk = fwrite( &vecData[sizeof( sNAVI_DT_NAVMESH_HEADER )], 1, nBody, pOut ) == nBody;
	}
	bOk = ( fclose( pOut ) == 0 ) && bOk;
	if ( !bOk || !MoveFileExA( strTmp.c_str(), strFinal.c_str(), MOVEFILE_REPLACE_EXISTING ) )
	{
		DeleteFileA( strTmp.c_str() );
		fprintf( stderr, "can not write %s\n", strFinal.c_str() );
		return false;
	}
	for ( size_t i = 0; i < vec.size(); ++i )
		DeleteFileA( vec[i].strFile.c_str() );		// our own temporary part files
	bMerged = true;
	return true;
}

static int Index( const sARGS& a )
{
	char szWorld[32];
	sprintf_s( szWorld, "%u", a.uiWorld );
	const std::string strWorldDir = Join( a.strNavi, szWorld );
	const std::string strPEDir = Join( strWorldDir, "pathengine" );
	const std::string strOutDir = Join( a.strOut, szWorld );

	sWORLD_INFO sInfo;
	if ( !ReadWorldInfo( Join( strWorldDir, "worldinfo.dat" ), sInfo ) )
	{
		fprintf( stderr, "can not read %s\\worldinfo.dat\n", strWorldDir.c_str() );
		return 2;
	}
	std::vector<unsigned int> vecGroups;
	GroupFiles( strPEDir, vecGroups );
	if ( vecGroups.empty() )
		return 2;

	sBAKE_SETTINGS s;
	s.fCellSize = a.fCell;
	s.nTileSize = a.nTile;

	std::vector<sNAVI_DT_INDEX_GROUP> vecIndex;
	int nMerged = 0;
	for ( size_t gi = 0; gi < vecGroups.size(); ++gi )
	{
		const unsigned int uiGroup = vecGroups[gi];
		sNAVI_DT_INDEX_GROUP sIdx;
		memset( &sIdx, 0, sizeof( sIdx ) );
		sIdx.uiGroupID = uiGroup;

		std::string strMf;
		GroupPEFile( strPEDir, uiGroup, -1, "mf", strMf );
		std::vector<char> vecMf;
		if ( !ReadFileBytes( strMf, vecMf ) || vecMf.empty() )
		{
			fprintf( stderr, "can not read %s\n", strMf.c_str() );
			return 4;
		}
		sIdx.uiSourceMeshCrc = NaviDtCrc32( &vecMf[0], vecMf.size() );
		sIdx.uiSourceMeshSize = (uint32_t)vecMf.size();

		sNAVI_DT_GROUND_HEADER sGround;
		const std::string strGround = Join( strOutDir, NaviDt::GroundFileName( uiGroup ) );
		if ( !ReadHeaderBytes( strGround, &sGround, sizeof( sGround ) ) || sGround.uiMagic != NAVI_DT_MAGIC_GROUND )
		{
			fprintf( stderr, "missing or bad %s (bake the group first)\n", strGround.c_str() );
			return 5;
		}
		sIdx.uiGroundTriCount = sGround.uiTriCount;
		memcpy( sIdx.afBMin, sGround.afBMin, sizeof( sIdx.afBMin ) );
		memcpy( sIdx.afBMax, sGround.afBMax, sizeof( sIdx.afBMax ) );

		for ( size_t ri = 0; ri < sInfo.vecAgents.size() && ri < NAVI_DT_MAX_RADIUS_CLASSES; ++ri )
		{
			const int nCm = RadiusCm( sInfo.vecAgents[ri] );
			bool bMerged = false;
			if ( !MergeParts( strOutDir, uiGroup, nCm, bMerged ) )
				return 6;
			if ( bMerged )
				++nMerged;
			sNAVI_DT_NAVMESH_HEADER sNav;
			const std::string strNav = Join( strOutDir, NaviDt::NavMeshFileName( uiGroup, (uint32_t)nCm ) );
			if ( ReadHeaderBytes( strNav, &sNav, sizeof( sNav ) ) && sNav.uiMagic == NAVI_DT_MAGIC_NAVMESH )
				sIdx.auiTileCount[ri] = sNav.uiTileCount;
			else
			{
				std::string strCf;
				GroupPEFile( strPEDir, uiGroup, nCm, "cf", strCf );
				std::vector<char> vecCf;
				if ( ReadFileBytes( strCf, vecCf ) && !vecCf.empty() )
				{
					fprintf( stderr, "group %u r=%dcm: %s is missing (bake not finished?)\n", uiGroup, nCm, strNav.c_str() );
					return 6;
				}
			}
		}
		vecIndex.push_back( sIdx );
	}

	sNAVI_DT_INDEX_HEADER sHeader;
	FillIndexHeader( sHeader, a, sInfo, s, (uint32_t)vecIndex.size() );
	if ( !WriteIndex( strOutDir, sHeader, vecIndex ) )
		return 5;
	printf( "indexed world %u: %u groups, %d navmesh files merged from parts, %.1f KB in %s\n", a.uiWorld, (unsigned)vecIndex.size(), nMerged,
			DirBytes( strOutDir ) / 1024.0, strOutDir.c_str() );
	return 0;
}


//////////////////////////////////////////////////////////////////////////
// compare
//////////////////////////////////////////////////////////////////////////

struct sTIMER
{
	double dSec; long long llCount;
	sTIMER( void ) : dSec( 0 ), llCount( 0 ) {}
	double Us( void ) const { return llCount ? dSec * 1e6 / llCount : 0.0; }
};

struct sAGREE
{
	long long llTotal, llSame;
	sAGREE( void ) : llTotal( 0 ), llSame( 0 ) {}
	void Add( bool b ) { ++llTotal; if ( b ) ++llSame; }
	double Pct( void ) const { return llTotal ? 100.0 * llSame / llTotal : 0.0; }
};

static float PathLen( const std::vector<NaviDt::Vec3>& v )
{
	float f = 0.f;
	for ( size_t i = 1; i < v.size(); ++i )
	{
		float dx = v[i].x - v[i - 1].x, dz = v[i].z - v[i - 1].z;
		f += sqrtf( dx * dx + dz * dz );
	}
	return f;
}

static int Compare( const sARGS& a )
{
	char szWorld[32];
	sprintf_s( szWorld, "%u", a.uiWorld );
	const std::string strWorldDir = Join( a.strNavi, szWorld );
	const std::string strPEDir = Join( strWorldDir, "pathengine" );
	const std::string strOutDir = Join( a.strOut, szWorld );

	sWORLD_INFO sInfo;
	if ( !ReadWorldInfo( Join( strWorldDir, "worldinfo.dat" ), sInfo ) )
		return 2;
	std::vector<unsigned int> vecGroups;
	GroupFiles( strPEDir, vecGroups );
	if ( !a.vecGroups.empty() )
	{
		std::vector<unsigned int> vecSel;
		for ( size_t i = 0; i < vecGroups.size(); ++i )
			if ( std::find( a.vecGroups.begin(), a.vecGroups.end(), vecGroups[i] ) != a.vecGroups.end() )
				vecSel.push_back( vecGroups[i] );
		vecGroups.swap( vecSel );
	}

	NaviDt::SetLogger( []( const char* psz ) { fprintf( stderr, "%s\n", psz ); } );

	// --- PathEngine load (mesh + collision + pathfind preprocess, like CNtlNaviPE_*Group) ---
	size_t nMem0 = WorkingSetBytes();
	iPathEngine* pEngine = LoadPathEngine( a.strPE );
	if ( NULL == pEngine )
		return 3;
	size_t nMemDll = WorkingSetBytes();
	double t0 = NowSec();
	std::map<unsigned int, iMesh*> mapMesh;
	std::vector<iShape*> vecShapes;
	for ( size_t ri = 0; ri < sInfo.vecAgents.size(); ++ri )
		vecShapes.push_back( NewDiamond( pEngine, sInfo.vecAgents[ri] ) );
	for ( size_t gi = 0; gi < vecGroups.size(); ++gi )
	{
		std::string strF;
		std::vector<char> vecData;
		GroupPEFile( strPEDir, vecGroups[gi], -1, "mf", strF );
		if ( !ReadFileBytes( strF, vecData ) || vecData.empty() )
			return 4;
		iMesh* pMesh = pEngine->loadMeshFromBuffer( "tok", &vecData[0], (tUnsigned32)vecData.size(), NULL );
		if ( NULL == pMesh )
			return 4;
		for ( size_t ri = 0; ri < sInfo.vecAgents.size(); ++ri )
		{
			const int nCm = RadiusCm( sInfo.vecAgents[ri] );
			GroupPEFile( strPEDir, vecGroups[gi], nCm, "cf", strF );
			if ( ReadFileBytes( strF, vecData ) && !vecData.empty() )
				pMesh->loadCollisionPreprocessFor( vecShapes[ri], &vecData[0], (tUnsigned32)vecData.size() );
			GroupPEFile( strPEDir, vecGroups[gi], nCm, "pf", strF );
			if ( ReadFileBytes( strF, vecData ) && !vecData.empty() )
				pMesh->loadPathfindPreprocessFor( vecShapes[ri], &vecData[0], (tUnsigned32)vecData.size() );
		}
		mapMesh[vecGroups[gi]] = pMesh;
	}
	double dPELoad = NowSec() - t0;
	size_t nMemPE = WorkingSetBytes();

	// --- Detour load ---
	t0 = NowSec();
	NaviDt::WorldData clWorld;
	std::string strError;
	if ( !clWorld.Open( strOutDir, strError ) || !clWorld.LoadAll( strError ) )
	{
		fprintf( stderr, "detour: %s\n", strError.c_str() );
		return 5;
	}
	double dDTLoad = NowSec() - t0;
	size_t nMemDT = WorkingSetBytes();

	long long llPEDisk = 0;
	{
		WIN32_FIND_DATAA sFind;
		HANDLE hFind = FindFirstFileA( Join( strPEDir, "*" ).c_str(), &sFind );
		if ( hFind != INVALID_HANDLE_VALUE )
		{
			do
			{
				const char* pExt = strrchr( sFind.cFileName, '.' );
				if ( pExt && ( _stricmp( pExt, ".mf" ) == 0 || _stricmp( pExt, ".cf" ) == 0 || _stricmp( pExt, ".pf" ) == 0 ) )
					llPEDisk += ( (long long)sFind.nFileSizeHigh << 32 ) | sFind.nFileSizeLow;
			} while ( FindNextFileA( hFind, &sFind ) );
			FindClose( hFind );
		}
	}

	printf( "world %u %s: %u groups, %u radii\n", a.uiWorld, sInfo.strName.c_str(), (unsigned)vecGroups.size(), (unsigned)sInfo.vecAgents.size() );
	printf( "  disk      pathengine (.mf/.cf/.pf) %.1f KB   detour %.1f KB\n", llPEDisk / 1024.0, DirBytes( strOutDir ) / 1024.0 );
	printf( "  load      pathengine %.1f ms   detour %.1f ms\n", dPELoad * 1000.0, dDTLoad * 1000.0 );
	printf( "  memory    pathengine dll %.1f MB + data %.1f MB (PE totalMemoryAllocated %.1f MB)   detour data %.1f MB (process delta %.1f MB)\n",
			( nMemDll - nMem0 ) / 1048576.0, ( nMemPE - nMemDll ) / 1048576.0, pEngine->totalMemoryAllocated() / 1048576.0,
			clWorld.GetLoadedBytes() / 1048576.0, ( nMemDT - nMemPE ) / 1048576.0 );

	// --- random queries on the ground ---
	std::mt19937 rng( 20261208u );
	sTIMER tPEH, tDTH, tPEF, tDTF, tPEL, tDTL, tPEP, tDTP;
	sAGREE agH, agF, agL, agP;
	long long llPathBoth = 0;
	double dLenRatioSum = 0.0;
	std::vector<double> vecRatios;

	for ( size_t gi = 0; gi < vecGroups.size(); ++gi )
	{
		const unsigned int uiGroup = vecGroups[gi];
		iMesh* pMesh = mapMesh[uiGroup];
		const tSigned32 nFaces = pMesh->getNumberOf3DFaces();
		if ( nFaces <= 0 )
			continue;
		const int nSamples = std::max( 1, a.nSamples / (int)vecGroups.size() );
		std::uniform_int_distribution<tSigned32> faceDist( 0, nFaces - 1 );
		std::uniform_real_distribution<float> uni( 0.f, 1.f );
		auto RandomGround = [&]( NaviDt::Vec3& v )
		{
			tSigned32 f = faceDist( rng );
			float u = uni( rng ), w = uni( rng );
			if ( u + w > 1.f ) { u = 1.f - u; w = 1.f - w; }
			tSigned32 x[3], y[3]; float z[3];
			for ( int k = 0; k < 3; ++k ) pMesh->get3DFaceVertex( f, k, x[k], y[k], z[k] );
			v.x = ( x[0] + u * ( x[1] - x[0] ) + w * ( x[2] - x[0] ) ) / 100.f;
			v.z = ( y[0] + u * ( y[1] - y[0] ) + w * ( y[2] - y[0] ) ) / 100.f;
			v.y = ( z[0] + u * ( z[1] - z[0] ) + w * ( z[2] - z[0] ) ) / 100.f;
		};

		for ( int n = 0; n < nSamples; ++n )
		{
			const int ri = (int)( rng() % sInfo.vecAgents.size() );
			const int nRadius = clWorld.GetRadiusIndex( sInfo.vecAgents[ri] );
			iShape* pShape = vecShapes[ri];
			NaviDt::Vec3 vA, vB, vOut;
			RandomGround( vA );
			// query point: up to 1.5 m above the ground
			const float fQY = vA.y + uni( rng ) * 1.5f;

			// height (GetHeight: 20 m / 50 m)
			double t = NowSec();
			cPosition pA = PENear( pMesh, vA.x, fQY, vA.z, 2000, 5000 );
			float fPEH = pA.cell == -1 ? -1e9f : pMesh->heightAtPosition( pA ) / 100.f;
			tPEH.dSec += NowSec() - t; ++tPEH.llCount;
			t = NowSec();
			bool bDT = clWorld.GroundNear( uiGroup, NaviDt::Vec3( vA.x, fQY, vA.z ), 20.f, 50.f, vOut );
			tDTH.dSec += NowSec() - t; ++tDTH.llCount;
			agH.Add( ( pA.cell == -1 ) == !bDT && ( !bDT || fabsf( fPEH - vOut.y ) <= 0.05f ) );
			if ( pA.cell == -1 || nRadius < 0 )
				continue;

			// agent centre free
			t = NowSec();
			bool bPEFree = !pMesh->testPointCollision( pShape, NULL, pA );
			tPEF.dSec += NowSec() - t; ++tPEF.llCount;
			NaviDt::Vec3 vGA( pA.x / 100.f, fPEH, pA.y / 100.f );
			t = NowSec();
			bool bDTFree = clWorld.IsFree( uiGroup, nRadius, vGA );
			tDTF.dSec += NowSec() - t; ++tDTF.llCount;
			agF.Add( bPEFree == bDTFree );
			if ( !bPEFree )
				continue;

			// straight move up to 20 m
			const float fAng = uni( rng ) * 6.2831853f, fDist = 1.f + uni( rng ) * 19.f;
			const float fBX = vGA.x + cosf( fAng ) * fDist, fBZ = vGA.z + sinf( fAng ) * fDist;
			cPosition pB = PENear( pMesh, fBX, vGA.y, fBZ, 2000, 5000 );
			if ( pB.cell != -1 && !pMesh->testPointCollision( pShape, NULL, pB ) )
			{
				NaviDt::Vec3 vGB( pB.x / 100.f, pMesh->heightAtPosition( pB ) / 100.f, pB.y / 100.f );
				t = NowSec();
				bool bPEBlocked = pMesh->testLineCollision( pShape, NULL, pA, pB );
				tPEL.dSec += NowSec() - t; ++tPEL.llCount;
				t = NowSec();
				NaviDt::eRAY_RESULT eRay = clWorld.Raycast( uiGroup, nRadius, vGA, vGB, vOut );
				tDTL.dSec += NowSec() - t; ++tDTL.llCount;
				agL.Add( bPEBlocked == ( eRay != NaviDt::eRAY_NO_COL ) );
			}

			// path to another random free ground point within 60 m
			if ( ( n & 3 ) == 0 )
			{
				RandomGround( vB );
				const float dx = vB.x - vGA.x, dz = vB.z - vGA.z;
				if ( dx * dx + dz * dz > 3600.f )
				{
					const float k = 60.f / sqrtf( dx * dx + dz * dz );
					vB.x = vGA.x + dx * k; vB.z = vGA.z + dz * k;
				}
				cPosition pC = PENear( pMesh, vB.x, vB.y, vB.z, 2000, 5000 );
				if ( pC.cell != -1 && !pMesh->testPointCollision( pShape, NULL, pC ) )
				{
					NaviDt::Vec3 vGC( pC.x / 100.f, pMesh->heightAtPosition( pC ) / 100.f, pC.y / 100.f );
					t = NowSec();
					iPath* pPath = pMesh->findShortestPath( pShape, NULL, pA, pC );
					float fPELen = pPath ? pPath->getLength() / 100.f : 0.f;
					tPEP.dSec += NowSec() - t; ++tPEP.llCount;
					if ( pPath )
						pPath->destroy();
					std::vector<NaviDt::Vec3> vecPath;
					t = NowSec();
					bool bDTPath = clWorld.FindPath( uiGroup, nRadius, vGA, vGC, vecPath );
					tDTP.dSec += NowSec() - t; ++tDTP.llCount;
					agP.Add( ( pPath != NULL ) == bDTPath );
					if ( pPath && bDTPath && fPELen > 2.f )
					{
						++llPathBoth;
						double r = PathLen( vecPath ) / fPELen;
						dLenRatioSum += r;
						vecRatios.push_back( r );
					}
				}
			}
		}
	}

	std::sort( vecRatios.begin(), vecRatios.end() );
	printf( "  query (us, pathengine / detour)  agreement\n" );
	printf( "    height       %7.2f / %7.2f   %6.2f%% of %lld (|dy| <= 5 cm)\n", tPEH.Us(), tDTH.Us(), agH.Pct(), agH.llTotal );
	printf( "    point free   %7.2f / %7.2f   %6.2f%% of %lld\n", tPEF.Us(), tDTF.Us(), agF.Pct(), agF.llTotal );
	printf( "    line test    %7.2f / %7.2f   %6.2f%% of %lld\n", tPEL.Us(), tDTL.Us(), agL.Pct(), agL.llTotal );
	printf( "    path         %7.2f / %7.2f   %6.2f%% of %lld (found / not found)\n", tPEP.Us(), tDTP.Us(), agP.Pct(), agP.llTotal );
	if ( !vecRatios.empty() )
		printf( "    path length detour/pathengine: mean %.3f median %.3f p95 %.3f (%lld paths)\n", dLenRatioSum / llPathBoth,
				vecRatios[vecRatios.size() / 2], vecRatios[std::min( vecRatios.size() - 1, vecRatios.size() * 95 / 100 )], llPathBoth );
	printf( "  peak memory %.1f MB\n", PeakWorkingSetBytes() / 1048576.0 );
	pEngine->deleteAllObjects();
	return 0;
}


int main( int argc, char** argv )
{
	if ( argc >= 2 && strcmp( argv[1], "bake-mesh" ) == 0 )
		return BakeMeshMain( argc - 1, argv + 1 );

	sARGS a;
	if ( !ParseArgs( argc, argv, a ) )
	{
		fprintf( stderr,
				 "usage:\n"
				 "  NaviBake bake    --pe <PathEngine_x64.dll> --navi <path_navi_data> --out <path_navi_detour> --world <id>\n"
				 "                   [--cell 0.25] [--tile 128] [--threads 1] [--groups g1,g2] [--radii 30,50] [--rows z0-z1] [--no-ground] [--plan]\n"
				 "  NaviBake index   --navi <path_navi_data> --out <path_navi_detour> --world <id> [--cell 0.25] [--tile 128]\n"
				 "  NaviBake compare --pe <PathEngine_x64.dll> --navi <path_navi_data> --out <path_navi_detour> --world <id> [--samples 20000] [--groups g1,g2]\n"
				 "  NaviBake bake-mesh --mesh <map.obj> --out <path_navi_detour> --world <id> [...]   (no PathEngine; run without options for help)\n" );
		return 1;
	}
	if ( a.strMode == "bake" )
		return Bake( a );
	if ( a.strMode == "index" )
		return Index( a );
	return Compare( a );
}
