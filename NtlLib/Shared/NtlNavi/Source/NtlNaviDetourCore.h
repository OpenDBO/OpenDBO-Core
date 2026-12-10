#ifndef _NTL_NAVI_DETOUR_CORE_H_
#define _NTL_NAVI_DETOUR_CORE_H_

//////////////////////////////////////////////////////////////////////////
//
// Detour navigation data of one world, without any Windows/PathEngine/NtlNavi
// dependency (std + Detour only). Used by the GameServer backend
// (NtlNaviDetour.cpp), the bake tool and the offline test harness.
//
// Loading is lazy: Open() reads only the index; a group's ground mesh and each
// radius class navmesh are read from disk the first time a query needs them.
// Queries are thread-safe: data is immutable once published and every thread
// gets its own dtNavMeshQuery per navmesh (Detour queries are not shareable).
//
// Units: metres, x / y (height) / z, like sNAVI_POS.
//
//////////////////////////////////////////////////////////////////////////

#include <stdint.h>
#include <string>
#include <vector>
#include <map>
#include <mutex>
#include <atomic>

#include "NtlNaviDetourFormat.h"

class dtNavMesh;
class dtNavMeshQuery;

namespace NaviDt
{
	typedef void (*LogFn)( const char* pszMessage );

	// Process-wide log sink (NULL = silent). Set once at startup.
	void SetLogger( LogFn pfnLog );
	void Log( const char* pszFormat, ... );

	struct Vec3
	{
		float x, y, z;
		Vec3( void ) : x( 0.f ), y( 0.f ), z( 0.f ) {}
		Vec3( float ax, float ay, float az ) : x( ax ), y( ay ), z( az ) {}
	};

	//////////////////////////////////////////////////////////////////////////
	// Ground mesh: the PathEngine ground triangles, for height/valid queries
	//////////////////////////////////////////////////////////////////////////
	class GroundMesh
	{
	public:
		GroundMesh( void );

		bool			Load( const std::string& strFile, std::string& strError );
		bool			LoadFromMemory( const unsigned char* pData, size_t nSize, std::string& strError );

		// PathEngine iMesh::positionNear3DPoint(): a point of the ground within fHoriz (XZ square) of (x,z)
		// whose height is within fVert of y. Exact triangle containment wins; then the closest XZ distance,
		// then the smallest height difference. Returns the position on the ground.
		bool			PositionNear( float x, float y, float z, float fHoriz, float fVert, Vec3& vOut, uint32_t* puiTri = NULL ) const;

		uint32_t		GetTriCount( void ) const	{ return m_sHeader.uiTriCount; }
		size_t			GetMemoryBytes( void ) const;
		const sNAVI_DT_GROUND_HEADER& GetHeader( void ) const { return m_sHeader; }

		// Raw access (tools)
		const std::vector<float>&		GetVerts( void ) const	{ return m_vecVerts; }
		const std::vector<uint32_t>&	GetTris( void ) const	{ return m_vecTris; }

		// Build from triangles (bake tool): verts float[3*n], tris uint32[3*m]
		void			Build( uint32_t uiGroupID, const std::vector<float>& vecVerts, const std::vector<uint32_t>& vecTris, float fGridCellSize );
		bool			Save( const std::string& strFile, std::string& strError ) const;

	protected:
		sNAVI_DT_GROUND_HEADER	m_sHeader;
		std::vector<float>		m_vecVerts;
		std::vector<uint32_t>	m_vecTris;
		std::vector<uint32_t>	m_vecCellStart;
		std::vector<uint32_t>	m_vecCellTris;
	};

	//////////////////////////////////////////////////////////////////////////
	// One radius class navmesh of one group
	//////////////////////////////////////////////////////////////////////////
	class RadiusMesh
	{
	public:
		RadiusMesh( void );
		~RadiusMesh( void );

		bool			Load( const std::string& strFile, std::string& strError );
		dtNavMesh*		GetNavMesh( void ) const	{ return m_pNavMesh; }
		uint32_t		GetRadiusCm( void ) const	{ return m_uiRadiusCm; }
		size_t			GetMemoryBytes( void ) const { return m_nBytes; }

	protected:
		dtNavMesh*		m_pNavMesh;
		uint32_t		m_uiRadiusCm;
		size_t			m_nBytes;
	};

	// Per-thread query for a navmesh (created on first use by the calling thread).
	dtNavMeshQuery*		GetThreadQuery( const dtNavMesh* pNavMesh );

	//////////////////////////////////////////////////////////////////////////
	// Results
	//////////////////////////////////////////////////////////////////////////
	enum eRAY_RESULT
	{
		eRAY_FAILED,			// no data / query error
		eRAY_INVALID_SRC,		// source not on the ground
		eRAY_INVALID_DEST,		// destination not on the ground / no free position near it
		eRAY_COL,				// blocked
		eRAY_NO_COL				// free
	};

	//////////////////////////////////////////////////////////////////////////
	// World
	//////////////////////////////////////////////////////////////////////////
	class WorldData
	{
	public:
		WorldData( void );
		~WorldData( void );

		// Reads <strFolder>/navi_detour.idx. Nothing else is loaded until a query needs it.
		bool			Open( const std::string& strFolder, std::string& strError );

		const sNAVI_DT_INDEX_HEADER& GetHeader( void ) const	{ return m_sHeader; }
		bool			HasGroup( uint32_t uiGroupID ) const		{ return m_mapGroups.find( uiGroupID ) != m_mapGroups.end(); }
		size_t			GetGroupCount( void ) const					{ return m_mapGroups.size(); }
		void			GetGroupIDs( std::vector<uint32_t>& vecOut ) const;
		// Index entry of a group (source mesh CRC/size, bounds, tile counts). NULL = no such group.
		const sNAVI_DT_INDEX_GROUP* GetGroupInfo( uint32_t uiGroupID ) const;

		// Radius class index for an agent radius in metres (exact class, like PathEngine's agent list). -1 = none.
		int				GetRadiusIndex( float fRadius ) const;

		// Load everything now (tests / warm-up). Returns false if any file fails.
		bool			LoadAll( std::string& strError );

		// Bytes currently loaded (ground + navmesh data)
		size_t			GetLoadedBytes( void ) const				{ return m_nLoadedBytes.load(); }

		//////////////////////////////////////////////////////////////////////////
		// Queries (all positions metres). uiGroupID: PathEngine group id of the position.
		//////////////////////////////////////////////////////////////////////////

		// Ground position near a point (PathEngine positionNear3DPoint)
		bool			GroundNear( uint32_t uiGroupID, const Vec3& vPos, float fHoriz, float fVert, Vec3& vOut ) const;

		// Closest position where the agent centre is free (PathEngine findClosestUnobstructedPosition),
		// searched around a ground position. Output y is the ground height there.
		bool			ClosestFree( uint32_t uiGroupID, int nRadius, const Vec3& vGround, float fMaxDist, Vec3& vOut ) const;

		// Is the agent centre free at this ground position?
		bool			IsFree( uint32_t uiGroupID, int nRadius, const Vec3& vGround ) const;

		// Straight move of the agent centre from vSrc (ground) to vDest (only x/z used).
		// eRAY_COL fills vHit (on the ground). eRAY_NO_COL: vHit = vDest.
		eRAY_RESULT		Raycast( uint32_t uiGroupID, int nRadius, const Vec3& vSrc, const Vec3& vDest, Vec3& vHit ) const;

		// Shortest path between two ground positions. Points include both ends; y = ground height.
		// Returns false when the goal can not be reached (Detour partial result counts as failure).
		bool			FindPath( uint32_t uiGroupID, int nRadius, const Vec3& vSrc, const Vec3& vDest, std::vector<Vec3>& vecOut ) const;

	protected:
		struct sGROUP_SLOT
		{
			sNAVI_DT_INDEX_GROUP				sInfo;
			std::atomic<GroundMesh*>			pGround;
			std::atomic<RadiusMesh*>			apRadius[NAVI_DT_MAX_RADIUS_CLASSES];
			std::atomic<bool>					bGroundFailed;
			std::atomic<bool>					abRadiusFailed[NAVI_DT_MAX_RADIUS_CLASSES];

			sGROUP_SLOT( void );
		};

		const GroundMesh*	GetGround( uint32_t uiGroupID ) const;
		const RadiusMesh*	GetRadius( uint32_t uiGroupID, int nRadius ) const;

		// Height of the ground at (x,z) close to y, else fallback
		float			GroundHeightAt( const GroundMesh* pGround, float x, float y, float z, float fFallback ) const;

	protected:
		std::string							m_strFolder;
		sNAVI_DT_INDEX_HEADER				m_sHeader;
		std::map<uint32_t, sGROUP_SLOT*>	m_mapGroups;		// fixed after Open(): lookups need no lock
		mutable std::mutex					m_mtxLoad;
		mutable std::atomic<size_t>			m_nLoadedBytes;
	};

	std::string		GroundFileName( uint32_t uiGroupID );
	std::string		NavMeshFileName( uint32_t uiGroupID, uint32_t uiRadiusCm );
	std::string		JoinPath( const std::string& strDir, const std::string& strName );
}

#endif
