//////////////////////////////////////////////////////////////////////////
//
// NaviDtCheck - offline test harness of the Detour navigation data, without
// PathEngine, Windows or the GameServer (std + Detour + NtlNaviDetourCore only).
// Builds on Windows (build.cmd) and Linux (build-linux.sh).
//
//   NaviDtCheck <path_navi_detour> <worldId> [samples] [threads]
//
// Loads a baked world, checks invariants and measures load time, loaded bytes
// and microseconds per query (also from several threads at once, which
// exercises the per-thread dtNavMeshQuery and the lazy loading lock).
// Exit code 0 = every check passed.
//
//////////////////////////////////////////////////////////////////////////

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <string>
#include <vector>
#include <chrono>
#include <random>
#include <thread>
#include <atomic>
#include <algorithm>

#include "NtlNaviDetourCore.h"

static double NowSec( void )
{
	return std::chrono::duration<double>( std::chrono::steady_clock::now().time_since_epoch() ).count();
}

static int g_nFailures = 0;
#define CHECK( cond, ... ) do { if ( !( cond ) ) { ++g_nFailures; fprintf( stderr, "FAIL %s:%d: ", __FILE__, __LINE__ ); fprintf( stderr, __VA_ARGS__ ); fprintf( stderr, "\n" ); } } while ( 0 )

struct sSTATS
{
	double		dHeight, dFree, dRay, dPath;
	long long	nHeight, nFree, nRay, nPath;
	long long	nHeightOk, nFreeYes, nRayFree, nPathOk;
	sSTATS( void ) { memset( this, 0, sizeof( *this ) ); }
	void Add( const sSTATS& o )
	{
		dHeight += o.dHeight; dFree += o.dFree; dRay += o.dRay; dPath += o.dPath;
		nHeight += o.nHeight; nFree += o.nFree; nRay += o.nRay; nPath += o.nPath;
		nHeightOk += o.nHeightOk; nFreeYes += o.nFreeYes; nRayFree += o.nRayFree; nPathOk += o.nPathOk;
	}
};

// Samples on ground triangles of one group; returns local stats
static void RunQueries( const NaviDt::WorldData& clWorld, uint32_t uiGroup, const std::vector<float>& vecVerts,
						const std::vector<uint32_t>& vecTris, int nSamples, unsigned int uiSeed, sSTATS& st, int& nLocalFailures )
{
	std::mt19937 rng( uiSeed );
	std::uniform_real_distribution<float> uni( 0.f, 1.f );
	const size_t nTris = vecTris.size() / 3;
	const int nRadii = (int)clWorld.GetHeader().uiRadiusCount;
	if ( nTris == 0 || nRadii == 0 )
		return;

	auto RandomGround = [&]( NaviDt::Vec3& v )
	{
		size_t t = rng() % nTris;
		float u = uni( rng ), w = uni( rng );
		if ( u + w > 1.f ) { u = 1.f - u; w = 1.f - w; }
		const float* a = &vecVerts[vecTris[t * 3 + 0] * 3];
		const float* b = &vecVerts[vecTris[t * 3 + 1] * 3];
		const float* c = &vecVerts[vecTris[t * 3 + 2] * 3];
		v.x = a[0] + u * ( b[0] - a[0] ) + w * ( c[0] - a[0] );
		v.y = a[1] + u * ( b[1] - a[1] ) + w * ( c[1] - a[1] );
		v.z = a[2] + u * ( b[2] - a[2] ) + w * ( c[2] - a[2] );
	};

	for ( int n = 0; n < nSamples; ++n )
	{
		NaviDt::Vec3 vA, vB, vOut;
		RandomGround( vA );
		const int nRadius = (int)( rng() % (unsigned)nRadii );

		// A point sampled on a ground triangle, asked from up to 1 m above, must come back on
		// the ground at (almost) the same height: the ground file is the PathEngine mesh itself.
		double t = NowSec();
		bool bOk = clWorld.GroundNear( uiGroup, NaviDt::Vec3( vA.x, vA.y + uni( rng ), vA.z ), 20.f, 50.f, vOut );
		st.dHeight += NowSec() - t; ++st.nHeight;
		if ( bOk && fabsf( vOut.y - vA.y ) <= 0.05f )
			++st.nHeightOk;
		else if ( bOk && fabsf( vOut.y - vA.y ) > 2.f )
		{
			// Another layer can be closer only when it is above the sample (we asked from above)
			if ( !( vOut.y > vA.y && vOut.y <= vA.y + 1.f + 0.05f ) )
			{
				++nLocalFailures;
				if ( nLocalFailures < 10 )
					fprintf( stderr, "FAIL height: ground (%.2f %.2f %.2f) answered y=%.2f\n", vA.x, vA.y, vA.z, vOut.y );
			}
		}

		t = NowSec();
		bool bFree = clWorld.IsFree( uiGroup, nRadius, vA );
		st.dFree += NowSec() - t; ++st.nFree;
		if ( !bFree )
		{
			// ClosestFree must give a free point, close by
			if ( clWorld.ClosestFree( uiGroup, nRadius, vA, 20.f, vOut ) )
			{
				const float dx = vOut.x - vA.x, dz = vOut.z - vA.z;
				if ( dx * dx + dz * dz > 20.f * 20.f * 2.f + 1.f )
				{
					++nLocalFailures;
					if ( nLocalFailures < 10 )
						fprintf( stderr, "FAIL ClosestFree moved %.1f m\n", sqrtf( dx * dx + dz * dz ) );
				}
				vA = vOut;
			}
			else
			{
				continue;
			}
		}
		else
		{
			++st.nFreeYes;
		}

		// Straight move: hit point lies on the segment
		const float fAng = uni( rng ) * 6.2831853f, fDist = 1.f + uni( rng ) * 19.f;
		vB = NaviDt::Vec3( vA.x + cosf( fAng ) * fDist, vA.y, vA.z + sinf( fAng ) * fDist );
		t = NowSec();
		NaviDt::eRAY_RESULT eRay = clWorld.Raycast( uiGroup, nRadius, vA, vB, vOut );
		st.dRay += NowSec() - t; ++st.nRay;
		if ( eRay == NaviDt::eRAY_NO_COL )
			++st.nRayFree;
		if ( eRay == NaviDt::eRAY_COL )
		{
			const float dx = vOut.x - vA.x, dz = vOut.z - vA.z;
			if ( sqrtf( dx * dx + dz * dz ) > fDist + 0.1f )
			{
				++nLocalFailures;
				if ( nLocalFailures < 10 )
					fprintf( stderr, "FAIL raycast hit beyond the end\n" );
			}
		}

		// Path between two free ground points: ends must match the request
		if ( ( n & 3 ) == 0 )
		{
			RandomGround( vB );
			if ( clWorld.ClosestFree( uiGroup, nRadius, vB, 5.f, vB ) )
			{
				std::vector<NaviDt::Vec3> vecPath;
				t = NowSec();
				bool bPath = clWorld.FindPath( uiGroup, nRadius, vA, vB, vecPath );
				st.dPath += NowSec() - t; ++st.nPath;
				if ( bPath )
				{
					++st.nPathOk;
					if ( vecPath.size() < 2 || fabsf( vecPath.back().x - vB.x ) > 0.5f || fabsf( vecPath.back().z - vB.z ) > 0.5f )
					{
						++nLocalFailures;
						if ( nLocalFailures < 10 )
							fprintf( stderr, "FAIL path end (%u points)\n", (unsigned)vecPath.size() );
					}
				}
			}
		}
	}
}

int main( int argc, char** argv )
{
	if ( argc < 3 )
	{
		fprintf( stderr, "usage: NaviDtCheck <path_navi_detour> <worldId> [samples=20000] [threads=4]\n" );
		return 1;
	}
	const std::string strFolder = NaviDt::JoinPath( argv[1], argv[2] );
	const int nSamples = argc > 3 ? atoi( argv[3] ) : 20000;
	const int nThreads = argc > 4 ? std::max( 1, atoi( argv[4] ) ) : 4;
	NaviDt::SetLogger( []( const char* psz ) { fprintf( stderr, "%s\n", psz ); } );

	// 1. index only (what the GameServer does at start)
	double t0 = NowSec();
	NaviDt::WorldData clWorld;
	std::string strError;
	if ( !clWorld.Open( strFolder, strError ) )
	{
		fprintf( stderr, "open: %s\n", strError.c_str() );
		return 2;
	}
	const double dOpen = NowSec() - t0;
	CHECK( clWorld.GetLoadedBytes() == 0, "Open() must not load tiles" );
	CHECK( clWorld.GetRadiusIndex( 9.99f ) == -1, "unknown radius must not map to a class" );
	for ( uint32_t i = 0; i < clWorld.GetHeader().uiRadiusCount; ++i )
		CHECK( clWorld.GetRadiusIndex( clWorld.GetHeader().auiRadiusCm[i] / 100.f ) == (int)i, "radius class %u", i );

	// 2. lazy load from several threads at once (first queries race on the loader)
	std::vector<uint32_t> vecGroups;
	clWorld.GetGroupIDs( vecGroups );
	CHECK( !vecGroups.empty(), "no groups" );

	// ground triangles for sampling (read through the same file format)
	std::vector< std::vector<float> > vecGroupVerts( vecGroups.size() );
	std::vector< std::vector<uint32_t> > vecGroupTris( vecGroups.size() );
	for ( size_t g = 0; g < vecGroups.size(); ++g )
	{
		NaviDt::GroundMesh clGround;
		if ( !clGround.Load( NaviDt::JoinPath( strFolder, NaviDt::GroundFileName( vecGroups[g] ) ), strError ) )
		{
			CHECK( false, "ground %u: %s", vecGroups[g], strError.c_str() );
			continue;
		}
		vecGroupVerts[g] = clGround.GetVerts();
		vecGroupTris[g] = clGround.GetTris();
	}

	t0 = NowSec();
	std::vector<sSTATS> vecStats( (size_t)nThreads );
	std::vector<int> vecFail( (size_t)nThreads, 0 );
	{
		std::vector<std::thread> vecThreads;
		for ( int th = 0; th < nThreads; ++th )
		{
			vecThreads.push_back( std::thread( [&, th]()
			{
				const int nPer = std::max( 1, nSamples / nThreads / (int)std::max<size_t>( 1, vecGroups.size() ) );
				for ( size_t g = 0; g < vecGroups.size(); ++g )
					RunQueries( clWorld, vecGroups[g], vecGroupVerts[g], vecGroupTris[g], nPer, 1000u + (unsigned)th * 7919u + (unsigned)g, vecStats[th], vecFail[th] );
			} ) );
		}
		for ( size_t i = 0; i < vecThreads.size(); ++i )
			vecThreads[i].join();
	}
	const double dWall = NowSec() - t0;
	sSTATS st;
	for ( int th = 0; th < nThreads; ++th )
	{
		st.Add( vecStats[th] );
		g_nFailures += vecFail[th];
	}

	// 3. everything loaded now; a full LoadAll must agree
	t0 = NowSec();
	NaviDt::WorldData clWorld2;
	bool bAll = clWorld2.Open( strFolder, strError ) && clWorld2.LoadAll( strError );
	const double dLoadAll = NowSec() - t0;
	CHECK( bAll, "LoadAll: %s", strError.c_str() );

	CHECK( st.nHeight > 0 && st.nHeightOk * 100 >= st.nHeight * 95, "height agreement %lld/%lld", st.nHeightOk, st.nHeight );

	printf( "world %s: %u groups, %u radius classes\n", argv[2], (unsigned)vecGroups.size(), clWorld.GetHeader().uiRadiusCount );
	printf( "  open index %.2f ms, LoadAll %.2f ms, loaded %.2f MB\n", dOpen * 1000.0, dLoadAll * 1000.0, clWorld2.GetLoadedBytes() / 1048576.0 );
	printf( "  %d threads, %.2f s wall (includes lazy loading)\n", nThreads, dWall );
	printf( "  height  %7.2f us  %lld queries, %.2f%% exact (|dy|<=5cm)\n", st.nHeight ? st.dHeight * 1e6 / st.nHeight : 0.0, st.nHeight, st.nHeight ? 100.0 * st.nHeightOk / st.nHeight : 0.0 );
	printf( "  free    %7.2f us  %lld queries, %.2f%% free\n", st.nFree ? st.dFree * 1e6 / st.nFree : 0.0, st.nFree, st.nFree ? 100.0 * st.nFreeYes / st.nFree : 0.0 );
	printf( "  ray     %7.2f us  %lld queries, %.2f%% unobstructed\n", st.nRay ? st.dRay * 1e6 / st.nRay : 0.0, st.nRay, st.nRay ? 100.0 * st.nRayFree / st.nRay : 0.0 );
	printf( "  path    %7.2f us  %lld queries, %.2f%% found\n", st.nPath ? st.dPath * 1e6 / st.nPath : 0.0, st.nPath, st.nPath ? 100.0 * st.nPathOk / st.nPath : 0.0 );
	printf( "%s (%d failures)\n", g_nFailures ? "FAILED" : "OK", g_nFailures );
	return g_nFailures ? 3 : 0;
}
