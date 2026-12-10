//////////////////////////////////////////////////////////////////////////
//
// NaviBake bake-mesh - Detour data for a NEW map straight from its triangle mesh
// (OBJ), without PathEngine. Portable (std + Recast/Detour + NtlNaviDetourCore):
// built into NaviBake.exe on Windows and as NaviMeshBake on Linux (build-linux.sh).
//
//   NaviBake bake-mesh --mesh <map.obj> --out <path_navi_detour> --world <id>
//        [--scale 1] [--up y|z] [--mirror-half <WorldSizeHalf>] [--mirror-x] [--mirror-z]
//        [--offset x,y,z] [--winding auto|keep|flip]
//        [--radii 30,50,100,200,300] [--slope 50] [--climb 0.9] [--height 1.0]
//        [--cell 0.25] [--tile 128] [--threads 4]
//        [--worldinfo <dir> --name <name>]   (writes <dir>/worldinfo.dat for an indoor world; never overwrites)
//
// Output (same format as the PathEngine-derived bake, NtlNaviDetourFormat.h), world type
// INDOOR (one group, id 0):
//   <out>/<world>/0.dtground          walkable triangles of the mesh (slope <= --slope)
//   <out>/<world>/0_<radiusCm>.dtnav  Recast navmesh per radius class: walkable slope, climb,
//                                     clearance height, ledge filter, eroded by the radius
//                                     (the navmesh is the area of the agent CENTRE, like the
//                                     PathEngine bake)
//   <out>/<world>/navi_detour.idx
//
// Coordinates: the server works in DBO native coordinates, metres, Y up, x/z on the ground.
// --mirror-half <half> converts a mesh authored in a centred, X-mirrored editor space:
//   native.x = half - x, native.y = y, native.z = z - half   (half = WorldSizeHalf)
// Transform order: scale -> up axis (z-up: (x,y,z) -> (x,z,-y)) -> mirror-half/mirror -> offset.
//
//////////////////////////////////////////////////////////////////////////

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <string>
#include <vector>
#include <chrono>
#include <thread>
#include <atomic>
#include <algorithm>

#ifdef _WIN32
	#include <direct.h>
	#define NAVI_MKDIR( p ) _mkdir( p )
#else
	#include <sys/stat.h>
	#define NAVI_MKDIR( p ) mkdir( p, 0755 )
#endif

#include "Recast.h"
#include "DetourNavMesh.h"
#include "DetourNavMeshBuilder.h"

#include "NtlNaviDetourFormat.h"
#include "NtlNaviDetourCore.h"

namespace
{

double NowSec( void )
{
	return std::chrono::duration<double>( std::chrono::steady_clock::now().time_since_epoch() ).count();
}

FILE* OpenFile( const std::string& strFile, const char* pszMode )
{
#ifdef _MSC_VER
	FILE* pFile = NULL;
	return fopen_s( &pFile, strFile.c_str(), pszMode ) == 0 ? pFile : NULL;
#else
	return fopen( strFile.c_str(), pszMode );
#endif
}

// mkdir -p
void MakeDirs( const std::string& strDir )
{
	for ( size_t i = 1; i <= strDir.size(); ++i )
	{
		if ( i == strDir.size() || strDir[i] == '/' || strDir[i] == '\\' )
		{
			std::string strPart = strDir.substr( 0, i );
			if ( !strPart.empty() && strPart[strPart.size() - 1] != ':' )
				NAVI_MKDIR( strPart.c_str() );
		}
	}
}

bool ReadAll( const std::string& strFile, std::vector<char>& vecOut )
{
	vecOut.clear();
	FILE* pFile = OpenFile( strFile, "rb" );
	if ( NULL == pFile )
		return false;
	char szBuf[65536];
	size_t n;
	while ( ( n = fread( szBuf, 1, sizeof( szBuf ), pFile ) ) > 0 )
		vecOut.insert( vecOut.end(), szBuf, szBuf + n );
	fclose( pFile );
	return true;
}

//////////////////////////////////////////////////////////////////////////
// OBJ (v / f only; polygons fan-triangulated; v/vt/vn and negative indices accepted)
//////////////////////////////////////////////////////////////////////////

bool LoadObj( const std::string& strFile, std::vector<float>& vecVerts, std::vector<int>& vecTris, std::string& strError )
{
	std::vector<char> vecData;
	if ( !ReadAll( strFile, vecData ) )
	{
		strError = "can not read " + strFile;
		return false;
	}
	vecData.push_back( '\0' );
	const char* p = &vecData[0];
	std::vector<int> vecFace;
	int nLine = 0;
	while ( *p )
	{
		const char* pEnd = p;
		while ( *pEnd && *pEnd != '\n' ) ++pEnd;
		std::string strLine( p, pEnd );
		p = *pEnd ? pEnd + 1 : pEnd;
		++nLine;
		if ( !strLine.empty() && strLine[strLine.size() - 1] == '\r' )
			strLine.erase( strLine.size() - 1 );
		const char* s = strLine.c_str();
		while ( *s == ' ' || *s == '\t' ) ++s;
		if ( s[0] == 'v' && ( s[1] == ' ' || s[1] == '\t' ) )
		{
			float x = 0, y = 0, z = 0;
			char* e = NULL;
			x = strtof( s + 2, &e ); y = strtof( e, &e ); z = strtof( e, &e );
			vecVerts.push_back( x ); vecVerts.push_back( y ); vecVerts.push_back( z );
		}
		else if ( s[0] == 'f' && ( s[1] == ' ' || s[1] == '\t' ) )
		{
			vecFace.clear();
			const char* q = s + 2;
			const int nVerts = (int)( vecVerts.size() / 3 );
			while ( *q )
			{
				while ( *q == ' ' || *q == '\t' ) ++q;
				if ( !*q ) break;
				char* e = NULL;
				long l = strtol( q, &e, 10 );
				if ( e == q ) { strError = "bad face at line " + std::to_string( nLine ); return false; }
				int nIdx = l < 0 ? nVerts + (int)l : (int)l - 1;
				if ( nIdx < 0 || nIdx >= nVerts ) { strError = "face index out of range at line " + std::to_string( nLine ); return false; }
				vecFace.push_back( nIdx );
				q = e;
				while ( *q && *q != ' ' && *q != '\t' ) ++q;	// skip /vt/vn
			}
			for ( size_t i = 2; i < vecFace.size(); ++i )
			{
				vecTris.push_back( vecFace[0] );
				vecTris.push_back( vecFace[i - 1] );
				vecTris.push_back( vecFace[i] );
			}
		}
	}
	if ( vecTris.empty() )
	{
		strError = "no triangles in " + strFile;
		return false;
	}
	return true;
}

//////////////////////////////////////////////////////////////////////////
// Options
//////////////////////////////////////////////////////////////////////////

struct sMESH_ARGS
{
	std::string		strMesh, strOut, strWorldInfoDir, strName, strWinding;
	unsigned int	uiWorld;
	float			fScale;
	bool			bZUp, bMirrorX, bMirrorZ, bMirrorHalf;
	float			fMirrorHalf;
	float			afOffset[3];
	std::vector<int> vecRadiiCm;
	float			fSlope, fClimb, fHeight, fCell;
	int				nTile, nThreads;
	sMESH_ARGS( void ) : strWinding( "auto" ), uiWorld( 0xffffffffu ), fScale( 1.f ), bZUp( false ), bMirrorX( false ), bMirrorZ( false ),
		bMirrorHalf( false ), fMirrorHalf( 0.f ), fSlope( 50.f ), fClimb( 0.9f ), fHeight( 1.0f ), fCell( 0.25f ), nTile( 128 ), nThreads( 4 )
	{
		afOffset[0] = afOffset[1] = afOffset[2] = 0.f;
	}
};

void Usage( void )
{
	fprintf( stderr,
		"usage: NaviBake bake-mesh --mesh <map.obj> --out <path_navi_detour> --world <id>\n"
		"         [--scale 1] [--up y|z] [--mirror-half <WorldSizeHalf>] [--mirror-x] [--mirror-z] [--offset x,y,z]\n"
		"         [--winding auto|keep|flip] [--radii 30,50,100,200,300] [--slope 50] [--climb 0.9] [--height 1.0]\n"
		"         [--cell 0.25] [--tile 128] [--threads 4] [--worldinfo <dir> --name <name>]\n" );
}

bool ParseMeshArgs( int argc, char** argv, sMESH_ARGS& a )
{
	for ( int i = 1; i < argc; ++i )
	{
		std::string k = argv[i];
		if ( k == "--mirror-x" ) { a.bMirrorX = true; continue; }
		if ( k == "--mirror-z" ) { a.bMirrorZ = true; continue; }
		if ( i + 1 >= argc ) { fprintf( stderr, "option %s needs a value\n", k.c_str() ); return false; }
		std::string v = argv[++i];
		if ( k == "--mesh" ) a.strMesh = v;
		else if ( k == "--out" ) a.strOut = v;
		else if ( k == "--world" ) a.uiWorld = (unsigned int)strtoul( v.c_str(), NULL, 10 );
		else if ( k == "--scale" ) a.fScale = (float)atof( v.c_str() );
		else if ( k == "--up" ) a.bZUp = ( v == "z" || v == "Z" );
		else if ( k == "--mirror-half" ) { a.bMirrorHalf = true; a.fMirrorHalf = (float)atof( v.c_str() ); }
		else if ( k == "--offset" )
		{
			if ( sscanf( v.c_str(), "%f,%f,%f", &a.afOffset[0], &a.afOffset[1], &a.afOffset[2] ) != 3 ) { fprintf( stderr, "--offset x,y,z\n" ); return false; }
		}
		else if ( k == "--winding" ) a.strWinding = v;
		else if ( k == "--radii" )
		{
			const char* p = v.c_str();
			while ( *p )
			{
				char* e = NULL;
				long l = strtol( p, &e, 10 );
				if ( e == p ) { ++p; continue; }
				a.vecRadiiCm.push_back( (int)l );
				p = e;
			}
		}
		else if ( k == "--slope" ) a.fSlope = (float)atof( v.c_str() );
		else if ( k == "--climb" ) a.fClimb = (float)atof( v.c_str() );
		else if ( k == "--height" ) a.fHeight = (float)atof( v.c_str() );
		else if ( k == "--cell" ) a.fCell = (float)atof( v.c_str() );
		else if ( k == "--tile" ) a.nTile = atoi( v.c_str() );
		else if ( k == "--threads" ) a.nThreads = std::max( 1, atoi( v.c_str() ) );
		else if ( k == "--worldinfo" ) a.strWorldInfoDir = v;
		else if ( k == "--name" ) a.strName = v;
		else { fprintf( stderr, "unknown option %s\n", k.c_str() ); return false; }
	}
	if ( a.vecRadiiCm.empty() )
	{
		const int arDefault[5] = { 30, 50, 100, 200, 300 };
		a.vecRadiiCm.assign( arDefault, arDefault + 5 );
	}
	std::sort( a.vecRadiiCm.begin(), a.vecRadiiCm.end() );
	a.vecRadiiCm.erase( std::unique( a.vecRadiiCm.begin(), a.vecRadiiCm.end() ), a.vecRadiiCm.end() );
	if ( a.strWinding != "auto" && a.strWinding != "keep" && a.strWinding != "flip" )
		return false;
	return !a.strMesh.empty() && !a.strOut.empty() && a.uiWorld != 0xffffffffu && a.fScale > 0.f && a.fCell > 0.f && a.nTile >= 16 &&
		   (int)a.vecRadiiCm.size() <= NAVI_DT_MAX_RADIUS_CLASSES;
}

class CMeshContext : public rcContext
{
public:
	CMeshContext( void ) : rcContext( true ) {}
protected:
	virtual void doLog( const rcLogCategory category, const char* msg, const int /*len*/ )
	{
		if ( category >= RC_LOG_WARNING )
			fprintf( stderr, "[Recast] %s\n", msg );
	}
};

unsigned int NextPow2( unsigned int v )
{
	v--;
	v |= v >> 1; v |= v >> 2; v |= v >> 4; v |= v >> 8; v |= v >> 16;
	return v + 1;
}

unsigned int ILog2( unsigned int v )
{
	unsigned int r = 0;
	while ( v > 1 ) { v >>= 1; ++r; }
	return r;
}

struct sTILE_RESULT
{
	std::vector< std::pair<unsigned char*, int> > vecData;	// per radius
};

} // namespace


int BakeMeshMain( int argc, char** argv )
{
	sMESH_ARGS a;
	if ( argc < 2 || !ParseMeshArgs( argc, argv, a ) )
	{
		Usage();
		return 1;
	}
	const double dStart = NowSec();

	// 1. mesh + transform to DBO native (metres, Y up)
	std::vector<float> vecVerts;
	std::vector<int> vecTris;
	std::string strError;
	if ( !LoadObj( a.strMesh, vecVerts, vecTris, strError ) )
	{
		fprintf( stderr, "%s\n", strError.c_str() );
		return 2;
	}
	int nMirrors = ( a.bMirrorHalf ? 1 : 0 ) + ( a.bMirrorX ? 1 : 0 ) + ( a.bMirrorZ ? 1 : 0 );
	for ( size_t i = 0; i < vecVerts.size(); i += 3 )
	{
		float x = vecVerts[i] * a.fScale, y = vecVerts[i + 1] * a.fScale, z = vecVerts[i + 2] * a.fScale;
		if ( a.bZUp ) { float fy = z; z = -y; y = fy; }
		if ( a.bMirrorHalf ) { x = a.fMirrorHalf - x; z = z - a.fMirrorHalf; }
		if ( a.bMirrorX ) x = -x;
		if ( a.bMirrorZ ) z = -z;
		vecVerts[i] = x + a.afOffset[0];
		vecVerts[i + 1] = y + a.afOffset[1];
		vecVerts[i + 2] = z + a.afOffset[2];
	}
	const size_t nTris = vecTris.size() / 3;
	if ( nMirrors & 1 )		// a mirror turns the faces inside out: restore their orientation
		for ( size_t t = 0; t < nTris; ++t )
			std::swap( vecTris[t * 3 + 1], vecTris[t * 3 + 2] );

	// Winding: Recast wants the normal (v1-v0)x(v2-v0) pointing up on floors.
	double dUp = 0.0, dDown = 0.0;
	for ( size_t t = 0; t < nTris; ++t )
	{
		const float* v0 = &vecVerts[(size_t)vecTris[t * 3] * 3];
		const float* v1 = &vecVerts[(size_t)vecTris[t * 3 + 1] * 3];
		const float* v2 = &vecVerts[(size_t)vecTris[t * 3 + 2] * 3];
		float e0[3], e1[3], n[3];
		rcVsub( e0, v1, v0 ); rcVsub( e1, v2, v0 ); rcVcross( n, e0, e1 );
		const float fLen = sqrtf( rcVdot( n, n ) );
		if ( fLen <= 0.f ) continue;
		if ( n[1] / fLen > 0.5f ) dUp += fLen;
		else if ( n[1] / fLen < -0.5f ) dDown += fLen;
	}
	bool bFlip = a.strWinding == "flip" || ( a.strWinding == "auto" && dDown > dUp );
	if ( bFlip )
		for ( size_t t = 0; t < nTris; ++t )
			std::swap( vecTris[t * 3 + 1], vecTris[t * 3 + 2] );
	printf( "mesh %s: %u verts, %u tris, floor area facing up %.0f / down %.0f m2 -> winding %s\n", a.strMesh.c_str(),
			(unsigned)( vecVerts.size() / 3 ), (unsigned)nTris, ( bFlip ? dDown : dUp ) / 2.0, ( bFlip ? dUp : dDown ) / 2.0, bFlip ? "flipped" : "kept" );

	// 2. walkable triangles -> ground file (height queries)
	std::vector<unsigned char> vecAreas( nTris, RC_NULL_AREA );
	{
		CMeshContext ctx;
		rcMarkWalkableTriangles( &ctx, a.fSlope, &vecVerts[0], (int)( vecVerts.size() / 3 ), &vecTris[0], (int)nTris, &vecAreas[0] );
	}
	std::vector<uint32_t> vecGroundTris;
	for ( size_t t = 0; t < nTris; ++t )
		if ( vecAreas[t] == RC_WALKABLE_AREA )
			for ( int k = 0; k < 3; ++k )
				vecGroundTris.push_back( (uint32_t)vecTris[t * 3 + k] );
	if ( vecGroundTris.empty() )
	{
		fprintf( stderr, "no walkable triangle (slope <= %.0f deg): wrong --up / --winding?\n", a.fSlope );
		return 3;
	}
	// compact the vertex list to the walkable triangles
	std::vector<float> vecGroundVerts;
	{
		std::vector<int> vecRemap( vecVerts.size() / 3, -1 );
		for ( size_t i = 0; i < vecGroundTris.size(); ++i )
		{
			int& r = vecRemap[vecGroundTris[i]];
			if ( r < 0 )
			{
				r = (int)( vecGroundVerts.size() / 3 );
				vecGroundVerts.insert( vecGroundVerts.end(), &vecVerts[(size_t)vecGroundTris[i] * 3], &vecVerts[(size_t)vecGroundTris[i] * 3] + 3 );
			}
			vecGroundTris[i] = (uint32_t)r;
		}
	}

	char szWorld[32];
	snprintf( szWorld, sizeof( szWorld ), "%u", a.uiWorld );
	const std::string strOutDir = NaviDt::JoinPath( a.strOut, szWorld );
	MakeDirs( strOutDir );

	NaviDt::GroundMesh clGround;
	clGround.Build( 0, vecGroundVerts, vecGroundTris, 4.f );
	if ( !clGround.Save( NaviDt::JoinPath( strOutDir, NaviDt::GroundFileName( 0 ) ), strError ) )
	{
		fprintf( stderr, "%s\n", strError.c_str() );
		return 4;
	}

	// 3. tile grid over the whole mesh (walls and ceilings matter for clearance)
	float afBMin[3], afBMax[3];
	rcCalcBounds( &vecVerts[0], (int)( vecVerts.size() / 3 ), afBMin, afBMax );
	const float fTileWorld = a.nTile * a.fCell;
	const int nTilesX = std::max( 1, (int)ceilf( ( afBMax[0] - afBMin[0] ) / fTileWorld ) );
	const int nTilesZ = std::max( 1, (int)ceilf( ( afBMax[2] - afBMin[2] ) / fTileWorld ) );
	const unsigned int uiTiles = (unsigned int)( nTilesX * nTilesZ );
	const unsigned int uiTileBits = ILog2( NextPow2( std::max( 1u, uiTiles ) ) );
	if ( uiTileBits > 12 )
	{
		fprintf( stderr, "%u tiles do not fit a 32-bit dtPolyRef with >= 1024 polys per tile: raise --tile (e.g. 256)\n", uiTiles );
		return 5;
	}
	const unsigned int uiPolyBits = std::min( 16u, 22u - uiTileBits );
	float fCellHeight = 0.1f;
	const float fRange = ( afBMax[1] - afBMin[1] ) + 2.f;
	if ( fRange / fCellHeight > RC_SPAN_MAX_HEIGHT - 16 )
		fCellHeight = fRange / ( RC_SPAN_MAX_HEIGHT - 16 );

	const size_t nRadii = a.vecRadiiCm.size();
	std::vector<int> vecErodeCells( nRadii );
	int nMaxErode = 0;
	for ( size_t r = 0; r < nRadii; ++r )
	{
		vecErodeCells[r] = (int)floorf( a.vecRadiiCm[r] / 100.f / a.fCell + 0.5f );
		nMaxErode = std::max( nMaxErode, vecErodeCells[r] );
	}
	const int nBorder = nMaxErode + 3;

	printf( "world %u: bounds (%.1f %.1f %.1f)-(%.1f %.1f %.1f), %d walkable tris, %dx%d tiles, cell %.2f ch %.3f, slope %.0f climb %.2f height %.2f\n",
			a.uiWorld, afBMin[0], afBMin[1], afBMin[2], afBMax[0], afBMax[1], afBMax[2], (int)( vecGroundTris.size() / 3 ), nTilesX, nTilesZ,
			a.fCell, fCellHeight, a.fSlope, a.fClimb, a.fHeight );

	// triangles per tile
	std::vector< std::vector<int> > vecTileTris( uiTiles );
	const float fBorderWorld = nBorder * a.fCell;
	for ( size_t t = 0; t < nTris; ++t )
	{
		float fMinX = 1e30f, fMinZ = 1e30f, fMaxX = -1e30f, fMaxZ = -1e30f;
		for ( int k = 0; k < 3; ++k )
		{
			const float* v = &vecVerts[(size_t)vecTris[t * 3 + k] * 3];
			fMinX = std::min( fMinX, v[0] ); fMaxX = std::max( fMaxX, v[0] );
			fMinZ = std::min( fMinZ, v[2] ); fMaxZ = std::max( fMaxZ, v[2] );
		}
		int x0 = std::max( 0, (int)floorf( ( fMinX - fBorderWorld - afBMin[0] ) / fTileWorld ) );
		int x1 = std::min( nTilesX - 1, (int)floorf( ( fMaxX + fBorderWorld - afBMin[0] ) / fTileWorld ) );
		int z0 = std::max( 0, (int)floorf( ( fMinZ - fBorderWorld - afBMin[2] ) / fTileWorld ) );
		int z1 = std::min( nTilesZ - 1, (int)floorf( ( fMaxZ + fBorderWorld - afBMin[2] ) / fTileWorld ) );
		for ( int z = z0; z <= z1; ++z )
			for ( int x = x0; x <= x1; ++x )
				vecTileTris[(size_t)z * nTilesX + x].push_back( (int)t );
	}

	// 4. tiles (thread pool), one rasterization per tile, one erosion per radius
	std::vector<sTILE_RESULT> vecResults( uiTiles );
	std::atomic<unsigned int> uiNext( 0 );
	auto Worker = [&]( void )
	{
		CMeshContext ctx;
		for ( ;; )
		{
			const unsigned int j = uiNext.fetch_add( 1 );
			if ( j >= uiTiles )
				break;
			const int tx = (int)( j % (unsigned)nTilesX ), tz = (int)( j / (unsigned)nTilesX );
			sTILE_RESULT& res = vecResults[j];
			res.vecData.assign( nRadii, std::make_pair( (unsigned char*)NULL, 0 ) );
			const std::vector<int>& vecTT = vecTileTris[j];
			if ( vecTT.empty() )
				continue;

			rcConfig cfg;
			memset( &cfg, 0, sizeof( cfg ) );
			cfg.cs = a.fCell;
			cfg.ch = fCellHeight;
			cfg.walkableSlopeAngle = a.fSlope;
			cfg.walkableHeight = std::max( 1, (int)ceilf( a.fHeight / cfg.ch ) );
			cfg.walkableClimb = std::max( 1, (int)floorf( a.fClimb / cfg.ch ) );
			cfg.maxEdgeLen = (int)( 12.f / cfg.cs );
			cfg.maxSimplificationError = 1.1f;
			cfg.minRegionArea = 0;
			cfg.mergeRegionArea = 20;
			cfg.maxVertsPerPoly = 6;
			cfg.tileSize = a.nTile;
			cfg.borderSize = nBorder;
			cfg.width = cfg.tileSize + cfg.borderSize * 2;
			cfg.height = cfg.tileSize + cfg.borderSize * 2;
			cfg.detailSampleDist = 1.5f;
			cfg.detailSampleMaxError = 0.25f;
			cfg.bmin[0] = afBMin[0] + tx * fTileWorld - cfg.borderSize * cfg.cs;
			cfg.bmin[1] = afBMin[1] - 1.f;
			cfg.bmin[2] = afBMin[2] + tz * fTileWorld - cfg.borderSize * cfg.cs;
			cfg.bmax[0] = afBMin[0] + ( tx + 1 ) * fTileWorld + cfg.borderSize * cfg.cs;
			cfg.bmax[1] = afBMax[1] + 1.f;
			cfg.bmax[2] = afBMin[2] + ( tz + 1 ) * fTileWorld + cfg.borderSize * cfg.cs;

			rcHeightfield* pHf = rcAllocHeightfield();
			bool bOk = rcCreateHeightfield( &ctx, *pHf, cfg.width, cfg.height, cfg.bmin, cfg.bmax, cfg.cs, cfg.ch );
			if ( bOk )
			{
				std::vector<int> vecT;
				std::vector<unsigned char> vecA;
				vecT.reserve( vecTT.size() * 3 );
				for ( size_t i = 0; i < vecTT.size(); ++i )
				{
					for ( int k = 0; k < 3; ++k )
						vecT.push_back( vecTris[(size_t)vecTT[i] * 3 + k] );
					vecA.push_back( vecAreas[vecTT[i]] );
				}
				bOk = rcRasterizeTriangles( &ctx, &vecVerts[0], (int)( vecVerts.size() / 3 ), &vecT[0], &vecA[0], (int)vecTT.size(), *pHf, cfg.walkableClimb );
			}
			if ( bOk )
			{
				rcFilterLowHangingWalkableObstacles( &ctx, cfg.walkableClimb, *pHf );
				rcFilterLedgeSpans( &ctx, cfg.walkableHeight, cfg.walkableClimb, *pHf );
				rcFilterWalkableLowHeightSpans( &ctx, cfg.walkableHeight, *pHf );
			}
			for ( size_t r = 0; bOk && r < nRadii; ++r )
			{
				rcCompactHeightfield* pChf = rcAllocCompactHeightfield();
				rcContourSet* pCset = rcAllocContourSet();
				rcPolyMesh* pPm = rcAllocPolyMesh();
				rcPolyMeshDetail* pDm = rcAllocPolyMeshDetail();
				do
				{
					if ( !rcBuildCompactHeightfield( &ctx, cfg.walkableHeight, cfg.walkableClimb, *pHf, *pChf ) )
						break;
					if ( vecErodeCells[r] > 0 && !rcErodeWalkableArea( &ctx, vecErodeCells[r], *pChf ) )
						break;
					if ( !rcBuildDistanceField( &ctx, *pChf ) )
						break;
					if ( !rcBuildRegions( &ctx, *pChf, cfg.borderSize, cfg.minRegionArea, cfg.mergeRegionArea ) )
						break;
					if ( !rcBuildContours( &ctx, *pChf, cfg.maxSimplificationError, cfg.maxEdgeLen, *pCset ) || pCset->nconts == 0 )
						break;
					if ( !rcBuildPolyMesh( &ctx, *pCset, cfg.maxVertsPerPoly, *pPm ) )
						break;
					if ( !rcBuildPolyMeshDetail( &ctx, *pPm, *pChf, cfg.detailSampleDist, cfg.detailSampleMaxError, *pDm ) )
						break;
					if ( pPm->npolys == 0 || pPm->nverts >= 0xffff )
						break;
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
					p.verts = pPm->verts; p.vertCount = pPm->nverts;
					p.polys = pPm->polys; p.polyAreas = pPm->areas; p.polyFlags = pPm->flags; p.polyCount = pPm->npolys; p.nvp = pPm->nvp;
					p.detailMeshes = pDm->meshes; p.detailVerts = pDm->verts; p.detailVertsCount = pDm->nverts;
					p.detailTris = pDm->tris; p.detailTriCount = pDm->ntris;
					p.walkableHeight = a.fHeight;
					p.walkableRadius = a.vecRadiiCm[r] / 100.f;
					p.walkableClimb = a.fClimb;
					p.tileX = tx; p.tileY = tz; p.tileLayer = 0;
					rcVcopy( p.bmin, pPm->bmin );
					rcVcopy( p.bmax, pPm->bmax );
					p.cs = cfg.cs; p.ch = cfg.ch;
					p.buildBvTree = true;
					unsigned char* pData = NULL;
					int nSize = 0;
					if ( dtCreateNavMeshData( &p, &pData, &nSize ) )
						res.vecData[r] = std::make_pair( pData, nSize );
				} while ( false );
				rcFreeCompactHeightfield( pChf );
				rcFreeContourSet( pCset );
				rcFreePolyMesh( pPm );
				rcFreePolyMeshDetail( pDm );
			}
			rcFreeHeightField( pHf );
		}
	};
	{
		std::vector<std::thread> vecT;
		for ( int i = 0; i < a.nThreads; ++i )
			vecT.push_back( std::thread( Worker ) );
		for ( size_t i = 0; i < vecT.size(); ++i )
			vecT[i].join();
	}

	// 5. files
	sNAVI_DT_INDEX_GROUP sIdx;
	memset( &sIdx, 0, sizeof( sIdx ) );
	sIdx.uiGroupID = 0;
	{
		std::vector<char> vecSrc;
		ReadAll( a.strMesh, vecSrc );
		sIdx.uiSourceMeshCrc = vecSrc.empty() ? 0 : NaviDtCrc32( &vecSrc[0], vecSrc.size() );
		sIdx.uiSourceMeshSize = (uint32_t)vecSrc.size();
	}
	sIdx.uiGroundTriCount = clGround.GetTriCount();
	memcpy( sIdx.afBMin, afBMin, sizeof( afBMin ) );
	memcpy( sIdx.afBMax, afBMax, sizeof( afBMax ) );

	for ( size_t r = 0; r < nRadii; ++r )
	{
		sNAVI_DT_NAVMESH_HEADER sHdr;
		memset( &sHdr, 0, sizeof( sHdr ) );
		sHdr.uiMagic = NAVI_DT_MAGIC_NAVMESH;
		sHdr.uiVersion = NAVI_DT_FORMAT_VERSION;
		sHdr.uiGroupID = 0;
		sHdr.uiRadiusCm = (uint32_t)a.vecRadiiCm[r];
		memcpy( sHdr.afOrig, afBMin, sizeof( afBMin ) );
		sHdr.fTileWidth = fTileWorld;
		sHdr.fTileHeight = fTileWorld;
		sHdr.nMaxTiles = (int32_t)NextPow2( std::max( 1u, uiTiles ) );
		sHdr.nMaxPolys = (int32_t)( 1u << uiPolyBits );
		for ( unsigned int j = 0; j < uiTiles; ++j )
			if ( vecResults[j].vecData.size() > r && vecResults[j].vecData[r].first )
				++sHdr.uiTileCount;
		const std::string strNav = NaviDt::JoinPath( strOutDir, NaviDt::NavMeshFileName( 0, sHdr.uiRadiusCm ) );
		FILE* pOut = OpenFile( strNav, "wb" );
		if ( NULL == pOut )
		{
			fprintf( stderr, "can not write %s\n", strNav.c_str() );
			return 6;
		}
		fwrite( &sHdr, sizeof( sHdr ), 1, pOut );
		long long llBytes = 0;
		for ( unsigned int j = 0; j < uiTiles; ++j )
		{
			if ( vecResults[j].vecData.size() <= r || NULL == vecResults[j].vecData[r].first )
				continue;
			sNAVI_DT_NAVMESH_TILE sTile;
			sTile.nTileX = (int32_t)( j % (unsigned)nTilesX );
			sTile.nTileY = (int32_t)( j / (unsigned)nTilesX );
			sTile.uiDataSize = (uint32_t)vecResults[j].vecData[r].second;
			fwrite( &sTile, sizeof( sTile ), 1, pOut );
			fwrite( vecResults[j].vecData[r].first, 1, sTile.uiDataSize, pOut );
			llBytes += sTile.uiDataSize;
			dtFree( vecResults[j].vecData[r].first );
		}
		fclose( pOut );
		sIdx.auiTileCount[r] = sHdr.uiTileCount;
		printf( "  r=%3dcm (erode %d cells): %4u tiles %8.1f KB\n", a.vecRadiiCm[r], vecErodeCells[r], sHdr.uiTileCount, llBytes / 1024.0 );
	}

	sNAVI_DT_INDEX_HEADER sHeader;
	memset( &sHeader, 0, sizeof( sHeader ) );
	sHeader.uiMagic = NAVI_DT_MAGIC_INDEX;
	sHeader.uiVersion = NAVI_DT_FORMAT_VERSION;
	sHeader.uiWorldID = a.uiWorld;
	sHeader.uiWorldType = eNAVI_DT_WORLD_INDOOR;
	sHeader.uiRadiusCount = (uint32_t)nRadii;
	for ( size_t r = 0; r < nRadii; ++r )
		sHeader.auiRadiusCm[r] = (uint32_t)a.vecRadiiCm[r];
	sHeader.uiGroupCount = 1;
	sHeader.sParams.fCellSize = a.fCell;
	sHeader.sParams.fCellHeight = fCellHeight;
	sHeader.sParams.fWalkableClimb = a.fClimb;
	sHeader.sParams.fWalkableHeight = a.fHeight;
	sHeader.sParams.nTileSizeCells = a.nTile;
	sHeader.sParams.fMaxEdgeLen = 12.f;
	sHeader.sParams.fMaxSimplificationError = 1.1f;
	sHeader.sParams.fDetailSampleDist = 1.5f;
	sHeader.sParams.fDetailSampleMaxError = 0.25f;
	sHeader.sParams.uiReserved[0] = 0x4D455348u;		// "MESH": baked from a mesh, no PathEngine
	sHeader.uiBakeTimeUtc = (uint32_t)time( NULL );
	const std::string strIdx = NaviDt::JoinPath( strOutDir, NAVI_DT_INDEX_FILE_NAME );
	FILE* pIdx = OpenFile( strIdx, "wb" );
	if ( NULL == pIdx )
	{
		fprintf( stderr, "can not write %s\n", strIdx.c_str() );
		return 6;
	}
	fwrite( &sHeader, sizeof( sHeader ), 1, pIdx );
	fwrite( &sIdx, sizeof( sIdx ), 1, pIdx );
	fclose( pIdx );

	// 6. optional worldinfo.dat (indoor world: the server reads world bounds, agent list and block size from it)
	if ( !a.strWorldInfoDir.empty() )
	{
		const std::string strInfo = NaviDt::JoinPath( a.strWorldInfoDir, "worldinfo.dat" );
		FILE* pExist = OpenFile( strInfo, "rb" );
		if ( pExist )
		{
			fclose( pExist );
			printf( "  %s exists, left untouched\n", strInfo.c_str() );
		}
		else
		{
			MakeDirs( a.strWorldInfoDir );
			const float fBlock = 64.f;
			float afMin[2] = { floorf( afBMin[0] / fBlock ) * fBlock, floorf( afBMin[2] / fBlock ) * fBlock };
			float afMax[2] = { ceilf( afBMax[0] / fBlock ) * fBlock, ceilf( afBMax[2] / fBlock ) * fBlock };
			if ( afMax[0] <= afMin[0] ) afMax[0] = afMin[0] + fBlock;
			if ( afMax[1] <= afMin[1] ) afMax[1] = afMin[1] + fBlock;
			FILE* pInfo = OpenFile( strInfo, "wb" );
			if ( NULL == pInfo )
			{
				fprintf( stderr, "can not write %s\n", strInfo.c_str() );
				return 7;
			}
			const std::string strName = a.strName.empty() ? ( "world_" + std::string( szWorld ) ) : a.strName;
			const uint32_t uiVersion = 0, uiNameLen = (uint32_t)strName.size(), uiAgents = (uint32_t)nRadii;
			const unsigned char byType = 1;	// indoor
			fwrite( "NVWI", 1, 4, pInfo );
			fwrite( &uiVersion, 4, 1, pInfo );
			fwrite( &byType, 1, 1, pInfo );
			fwrite( &a.uiWorld, 4, 1, pInfo );
			fwrite( &uiNameLen, 4, 1, pInfo );
			fwrite( strName.c_str(), 1, uiNameLen, pInfo );
			fwrite( &afMin[0], 4, 1, pInfo ); fwrite( &afMin[1], 4, 1, pInfo );
			fwrite( &afMax[0], 4, 1, pInfo ); fwrite( &afMax[1], 4, 1, pInfo );
			fwrite( &uiAgents, 4, 1, pInfo );
			for ( size_t r = 0; r < nRadii; ++r )
			{
				const float fR = a.vecRadiiCm[r] / 100.f;
				fwrite( &fR, 4, 1, pInfo );
			}
			fwrite( &fBlock, 4, 1, pInfo );
			fclose( pInfo );
			printf( "  wrote %s (indoor, x %.0f..%.0f z %.0f..%.0f)\n", strInfo.c_str(), afMin[0], afMax[0], afMin[1], afMax[1] );
		}
	}

	printf( "baked mesh world %u in %.1fs into %s\n", a.uiWorld, NowSec() - dStart, strOutDir.c_str() );
	return 0;
}

#ifdef NAVI_BAKE_MESH_STANDALONE
int main( int argc, char** argv )
{
	return BakeMeshMain( argc, argv );
}
#endif
