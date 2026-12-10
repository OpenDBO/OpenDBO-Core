#include "precomp_navi.h"
#include "NtlNaviDetour.h"
#include "NtlNaviLog.h"

#include <string.h>
#include <stdio.h>
#include <math.h>
#include <chrono>

#ifdef _WIN32
	// FindFirstFileA comes with precomp_navi.h (Windows.h)
#else
	#include <dirent.h>
	#include <sys/stat.h>
#endif


//////////////////////////////////////////////////////////////////////////
// Portable folder listing (also used by the router when Detour is absent)
//////////////////////////////////////////////////////////////////////////

static bool NaviParseWorldFolder( const char* pszName, unsigned int& uiOut )
{
	if ( NULL == pszName || pszName[0] < '0' || pszName[0] > '9' )
		return false;
	char* pEnd = NULL;
	unsigned long ul = strtoul( pszName, &pEnd, 10 );
	if ( NULL == pEnd || *pEnd )
		return false;
	uiOut = (unsigned int)ul;
	return true;
}

void NaviListNumericFolders( const char* pszRoot, vecdef_WorldIDList& vecOut )
{
	vecOut.clear();
	if ( NULL == pszRoot || 0 == pszRoot[0] )
		return;
	std::string strRoot = pszRoot;
	char cLast = strRoot[strRoot.size() - 1];
#ifdef _WIN32
	if ( cLast != '\\' && cLast != '/' )
		strRoot += "\\";
	WIN32_FIND_DATAA fd;
	HANDLE hFind = FindFirstFileA( ( strRoot + "*.*" ).c_str(), &fd );
	if ( hFind == INVALID_HANDLE_VALUE )
		return;
	do
	{
		unsigned int uiID;
		if ( ( fd.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY ) && NaviParseWorldFolder( fd.cFileName, uiID ) )
			vecOut.push_back( uiID );
	} while ( FindNextFileA( hFind, &fd ) );
	FindClose( hFind );
#else
	if ( cLast != '/' )
		strRoot += "/";
	DIR* pDir = opendir( strRoot.c_str() );
	if ( NULL == pDir )
		return;
	while ( struct dirent* pEnt = readdir( pDir ) )
	{
		unsigned int uiID;
		if ( !NaviParseWorldFolder( pEnt->d_name, uiID ) )
			continue;
		struct stat st;
		if ( stat( ( strRoot + pEnt->d_name ).c_str(), &st ) == 0 && S_ISDIR( st.st_mode ) )
			vecOut.push_back( uiID );
	}
	closedir( pDir );
#endif
	std::sort( vecOut.begin(), vecOut.end() );
}


#if defined(__has_include)
	#if __has_include("DetourNavMesh.h")
		#define NTL_NAVI_DETOUR_AVAILABLE 1
	#endif
#endif


#ifndef NTL_NAVI_DETOUR_AVAILABLE

INtlNaviDetourBackend* NaviGetDetourBackend( void )
{
	return NULL;
}

#else	// NTL_NAVI_DETOUR_AVAILABLE

#include "NtlNaviDetourCore.h"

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
//
// CNtlNaviDetour
//
//////////////////////////////////////////////////////////////////////////

namespace
{
	// PathEngine search ranges (NtlNaviDefine.h, path units = cm) in metres
	const float DT_HORIZ_RANGE		= PATH_COORD_TO_WORLD_COORD( (float)PATH_HORIZ_RANGE );		// 20 m
	const float DT_VERT_RANGE		= PATH_COORD_TO_WORLD_COORD( (float)PATH_VERT_RANGE );		// 50 m
	const float DT_CLOSEST_RANGE	= PATH_COORD_TO_WORLD_COORD( (float)PATH_CLOSEST_RANGE );		// 20 m
	const float DT_MAX_HEIGHT		= PATH_COORD_TO_WORLD_COORD( (float)MAX_PATH_HEIGHT );		// 15 km
	const float DT_FAST_HORIZ		= PATH_COORD_TO_WORLD_COORD( 10.f );							// IsValidPos search range (10 cm)

	void DetourLogSink( const char* pszMessage )
	{
		CNtlNaviLog::GetInstance()->Log( "%s", pszMessage );
	}
}


class CNtlNaviDetour : public INtlNaviDetourBackend
{
public:
	static CNtlNaviDetour* GetInstance( void )
	{
		static CNtlNaviDetour s_clDetour;
		return &s_clDetour;
	}

protected:
	struct sWORLD
	{
		unsigned int					uiWorldID;
		unsigned char					byLoadedFlags;
		CNtlNaviDataMng*				pDataMng;
		NaviDt::WorldData*				pData;		// NULL: properties only

		std::map< unsigned int, CNtlNaviPropOutDoorInfo* >	mapODProp;
		std::map< unsigned int, CNtlNaviPropInDoorInfo* >	mapIDProp;

		// Group grid (outdoor)
		bool							bOutdoor;
		float							fMinX, fMinZ, fMaxX, fMaxZ;
		float							fFieldSize, fGroupSize, fTileSize, fBlockSize;
		unsigned int					uiCrossFieldCnt, uiCrossGroupCnt, uiCrossBlockCnt;

		sWORLD( void ) : uiWorldID( 0 ), byLoadedFlags( 0 ), pDataMng( NULL ), pData( NULL ), bOutdoor( true ),
			fMinX( 0 ), fMinZ( 0 ), fMaxX( 0 ), fMaxZ( 0 ), fFieldSize( 1 ), fGroupSize( 1 ), fTileSize( 1 ), fBlockSize( 1 ),
			uiCrossFieldCnt( 0 ), uiCrossGroupCnt( 0 ), uiCrossBlockCnt( 0 ) {}
	};

	struct sINST
	{
		sWORLD*							pWorld;
	};

	std::string							m_strDataPath;
	std::map< unsigned int, sWORLD* >	m_mapWorlds;

	// [Navigator] ShareGroupData (world -> donor): a world without its own baked folder is served from the
	// donor's baked data when both have the same world info and pathengine meshes (6315/6316 <- 0).
	std::map< unsigned int, unsigned int >	m_mapShare;
	struct sDATA_REF
	{
		NaviDt::WorldData*				pData;
		int								nRefs;
	};
	std::map< unsigned int, sDATA_REF >	m_mapData;		// by baked folder id; shared between worlds
	unsigned int						m_aruiBasicAttributeCheckFlag[DBO_WORLD_ATTR_BASIC_COUNT];
	unsigned int						m_uiLoadingTime;

public:
	CNtlNaviDetour( void ) : m_uiLoadingTime( 0 )
	{
		memset( m_aruiBasicAttributeCheckFlag, 0, sizeof( m_aruiBasicAttributeCheckFlag ) );
	}

	~CNtlNaviDetour( void )
	{
		Delete();
	}

	//////////////////////////////////////////////////////////////////////////
	// INtlNaviDetourBackend
	//////////////////////////////////////////////////////////////////////////

	virtual void SetDataPath( const char* pszDetourRoot )
	{
		m_strDataPath = pszDetourRoot ? pszDetourRoot : "";
	}

	virtual bool HasWorldData( unsigned int uiWorldID )
	{
		return HasBakedFolder( uiWorldID ) || HasBakedFolder( ShareDonorOf( uiWorldID ) );
	}

	virtual void SetGroupDataShare( unsigned int uiWorldID, unsigned int uiDonorWorldID )
	{
		if ( uiWorldID != uiDonorWorldID )
			m_mapShare[uiWorldID] = uiDonorWorldID;
	}

	unsigned int ShareDonorOf( unsigned int uiWorldID ) const
	{
		std::map< unsigned int, unsigned int >::const_iterator it = m_mapShare.find( uiWorldID );
		return it == m_mapShare.end() ? 0xffffffffu : it->second;
	}

	// Baked folder that serves a world: its own, else its ShareGroupData donor's
	unsigned int BakedFolderFor( unsigned int uiWorldID )
	{
		if ( HasBakedFolder( uiWorldID ) )
			return uiWorldID;
		unsigned int uiDonor = ShareDonorOf( uiWorldID );
		return HasBakedFolder( uiDonor ) ? uiDonor : uiWorldID;
	}

	bool HasBakedFolder( unsigned int uiWorldID )
	{
		if ( m_strDataPath.empty() || uiWorldID == 0xffffffffu )
			return false;
		char szID[32];
		snprintf( szID, sizeof( szID ), "%u", uiWorldID );
		std::string strIndex = NaviDt::JoinPath( NaviDt::JoinPath( m_strDataPath, szID ), NAVI_DT_INDEX_FILE_NAME );
		FILE* pFile = NaviDtOpenFile( strIndex.c_str(), "rb" );
		if ( NULL == pFile )
			return false;
		fclose( pFile );
		return true;
	}

	virtual bool LoadWorlds( const char* pszNaviRoot, const vecdef_WorldIDList& defWorlds, unsigned char byLoadFlags )
	{
		uint64_t uiBegin = NowMs();
		bool bOk = true;
		for ( size_t i = 0; i < defWorlds.size(); ++i )
		{
			if ( !LoadWorld( pszNaviRoot, defWorlds[i], byLoadFlags ) )
				bOk = false;
		}
		m_uiLoadingTime = (unsigned int)( NowMs() - uiBegin );
		CNtlNaviLog::GetInstance()->Log( "[NAVI][DETOUR] %u world(s) opened in %u ms (tiles load on first use)", (unsigned int)defWorlds.size(), m_uiLoadingTime );
		return bOk;
	}

	//////////////////////////////////////////////////////////////////////////
	// INtlNavi: lifetime and loading
	//////////////////////////////////////////////////////////////////////////

	virtual bool Create( INtlNaviLog* pLog, const char* /*pPathDllName*/, bool /*bThreadLoading*/ )
	{
		if ( pLog )
			CNtlNaviLog::GetInstance()->SetLog( pLog );
		NaviDt::SetLogger( DetourLogSink );
		InitAttributeFlags();
		return true;
	}

	virtual void Delete( void )
	{
		for ( std::map< unsigned int, sWORLD* >::iterator it = m_mapWorlds.begin(); it != m_mapWorlds.end(); ++it )
			DestroyWorld( it->second );
		m_mapWorlds.clear();
	}

	virtual bool LoadPathEngineData( const char* pRootFolder, vecdef_WorldIDList& defWorldIDList, unsigned char byLoadFlags )
	{
		// Same contract as PathEngine: defWorldIDList = folders NOT to load
		vecdef_WorldIDList vecAll, vecLoad;
		NaviListNumericFolders( pRootFolder, vecAll );
		for ( size_t i = 0; i < vecAll.size(); ++i )
			if ( std::find( defWorldIDList.begin(), defWorldIDList.end(), vecAll[i] ) == defWorldIDList.end() )
				vecLoad.push_back( vecAll[i] );
		return LoadWorlds( pRootFolder, vecLoad, byLoadFlags );
	}

	virtual bool WaitUntilLoadingFinish( unsigned int /*uiWaitTime*/, unsigned int& uiResult )
	{
		uiResult = 0;
		return true;
	}

	virtual unsigned int GetLoadingTime( void )
	{
		return m_uiLoadingTime;
	}

	virtual unsigned long GetTotalMemory( void )
	{
		size_t nBytes = 0;
		for ( std::map< unsigned int, sDATA_REF >::iterator it = m_mapData.begin(); it != m_mapData.end(); ++it )
			nBytes += it->second.pData->GetLoadedBytes();
		return (unsigned long)nBytes;
	}

	virtual NAVI_INST_HANDLE CreateInstanceHandler( unsigned int uiWorldID )
	{
		sWORLD* pWorld = FindWorld( uiWorldID );
		if ( NULL == pWorld )
			return NULL;
		sINST* pInst = new sINST;
		pInst->pWorld = pWorld;
		return (NAVI_INST_HANDLE)pInst;
	}

	virtual void DeleteInstanceHandler( NAVI_INST_HANDLE hHandle )
	{
		delete (sINST*)hHandle;
	}

	virtual bool IsPropDataLoaded( unsigned int uiWorldID )
	{
		sWORLD* pWorld = FindWorld( uiWorldID );
		return pWorld && ( pWorld->byLoadedFlags & ePATH_DATA_LOAD_FLAG_LOAD_ONLY_PROPERTY );
	}

	virtual bool IsPathDataLoaded( unsigned int uiWorldID )
	{
		sWORLD* pWorld = FindWorld( uiWorldID );
		return pWorld && ( pWorld->byLoadedFlags & ePATH_DATA_LOAD_FLAG_LOAD_ONLY_WORLD );
	}

	//////////////////////////////////////////////////////////////////////////
	// INtlNavi: tools (PathEngine export format only)
	//////////////////////////////////////////////////////////////////////////

	virtual bool ImportWorldToolData( const char* ) { return false; }
	virtual void GetListImportedWorldIDList( vecdef_WorldIDList& vecOut ) { vecOut.clear(); }
	virtual bool ExportPathEngineData( const char* ) { return false; }
	virtual bool ExportPathEngineDataSelect( const char*, mapdef_ExportList& ) { return false; }
	virtual bool UpdateToolData( void ) { return true; }

	virtual int GetWorldVertexCount( NAVI_INST_HANDLE hHandle )
	{
		return hHandle ? GetWorldVertexCount( ( (sINST*)hHandle )->pWorld->uiWorldID ) : -1;
	}

	virtual int GetWorldVertexCount( unsigned int /*uiWorldID*/ )
	{
		return -1;	// render data is a PathEngine tool feature
	}

	virtual bool GetWorldVertexToBuffer( NAVI_INST_HANDLE hHandle, sNAVI_VERTEX* pBuffer )
	{
		return hHandle ? GetWorldVertexToBuffer( ( (sINST*)hHandle )->pWorld->uiWorldID, pBuffer ) : false;
	}

	virtual bool GetWorldVertexToBuffer( unsigned int /*uiWorldID*/, sNAVI_VERTEX* /*pBuffer*/ )
	{
		return false;	// render data is a PathEngine tool feature
	}

	virtual iMesh* GetNearestMesh( NAVI_INST_HANDLE hHandle, sNAVI_POS& vPos )
	{
		sWORLD* pWorld = WorldOf( hHandle );
		if ( NULL == pWorld || NULL == pWorld->pData )
			return NULL;
		unsigned int uiGroup = GetGroupID( pWorld, vPos.x, vPos.z );
		return pWorld->pData->HasGroup( uiGroup ) ? (iMesh*)pWorld : NULL;	// opaque: only PathEngine tools dereference it
	}

	//////////////////////////////////////////////////////////////////////////
	// INtlNavi: properties (same tables and arithmetic as CNtlNaviPEWorld)
	//////////////////////////////////////////////////////////////////////////

	virtual bool CanSupportAgent( NAVI_INST_HANDLE hHandle, float fAgentRadius )
	{
		sWORLD* pWorld = WorldOf( hHandle );
		if ( NULL == pWorld || NULL == pWorld->pData )
			return false;
		return pWorld->pData->GetRadiusIndex( fAgentRadius ) >= 0;
	}

	virtual unsigned int GetTextAllIndex( NAVI_INST_HANDLE hHandle, float x, float z )
	{
		sWORLD* pWorld = WorldOf( hHandle );
		if ( NULL == pWorld )
			return 0xffffffff;
		unsigned int uiProp = GetFieldOrBlockProp( pWorld, x, z );
		return uiProp == 0 ? 0xffffffff : uiProp;
	}

	virtual unsigned int GetZoneIndex( NAVI_INST_HANDLE hHandle, float x, float z )
	{
		sWORLD* pWorld = WorldOf( hHandle );
		if ( NULL == pWorld )
			return 0xffffffff;
		unsigned int uiProp = GetFieldOrBlockProp( pWorld, x, z );
		return uiProp == 0 ? 0xffffffff : uiProp / 1000;
	}

	virtual unsigned int GetAttribute( NAVI_INST_HANDLE hHandle, float x, float z )
	{
		sWORLD* pWorld = WorldOf( hHandle );
		if ( NULL == pWorld )
			return 0;

		if ( pWorld->bOutdoor )
		{
			unsigned int uiFieldX = (unsigned int)( ( x - pWorld->fMinX ) / pWorld->fFieldSize );
			unsigned int uiFieldZ = (unsigned int)( ( z - pWorld->fMinZ ) / pWorld->fFieldSize );
			unsigned int uiFieldID = uiFieldX + uiFieldZ * pWorld->uiCrossFieldCnt;
			std::map< unsigned int, CNtlNaviPropOutDoorInfo* >::iterator it = pWorld->mapODProp.find( uiFieldID );
			if ( it == pWorld->mapODProp.end() )
				return 0;
			unsigned int uiTileCrossCnt = (int)( pWorld->fFieldSize / pWorld->fTileSize );
			unsigned int uiTileX = (int)( ( ( x - pWorld->fMinX ) - uiFieldX * pWorld->fFieldSize ) / pWorld->fTileSize );
			unsigned int uiTileZ = (int)( ( ( z - pWorld->fMinZ ) - uiFieldZ * pWorld->fFieldSize ) / pWorld->fTileSize );
			unsigned int uiTileID = uiTileX + uiTileZ * uiTileCrossCnt;
			if ( uiTileID >= it->second->GetTileCntOfField() )
				return 0;	// (PathEngine indexes without this check)
			return it->second->GetTileProp()[uiTileID];
		}

		unsigned int uiBlockX = (unsigned int)( ( x - pWorld->fMinX ) / pWorld->fBlockSize );
		unsigned int uiBlockZ = (unsigned int)( ( z - pWorld->fMinZ ) / pWorld->fBlockSize );
		unsigned int uiBlockID = uiBlockX + uiBlockZ * pWorld->uiCrossBlockCnt;
		std::map< unsigned int, CNtlNaviPropInDoorInfo* >::iterator it = pWorld->mapIDProp.find( uiBlockID );
		if ( it == pWorld->mapIDProp.end() )
			return 0;

		CNtlNaviPropInDoorInfo* pIDPropInfo = it->second;
		unsigned int uiProperty = 0;
		int nEntityCnt = pIDPropInfo->GetEntityInfoCnt();
		for ( int i = 0; i < nEntityCnt; ++i )
		{
			CNtlNaviPropInDoorInfo::sENTITY_INFO* pEntityInfo = pIDPropInfo->GetEntityInfo( i );
			if ( CNtlNaviPropInDoorInfo::eENTITY_TYPE_SPHERE == pEntityInfo->eEntityType )
			{
				float dx = x - pEntityInfo->uEntityData.sSphere.fX;
				float dz = z - pEntityInfo->uEntityData.sSphere.fZ;
				float r = pEntityInfo->uEntityData.sSphere.fRadius;
				if ( dx * dx + dz * dz <= r * r )
					uiProperty |= pEntityInfo->uEntityData.sSphere.uiProperty;
			}
			else if ( CNtlNaviPropInDoorInfo::eENTITY_TYPE_PLANE == pEntityInfo->eEntityType )
			{
				float fPX = pEntityInfo->uEntityData.sPlane.fX, fPZ = pEntityInfo->uEntityData.sPlane.fZ;
				float fW = pEntityInfo->uEntityData.sPlane.fWidth, fD = pEntityInfo->uEntityData.sPlane.fDepth;
				if ( fPX - fW / 2.f <= x && fPX + fW / 2.f >= x && fPZ - fD / 2.f <= z && fPZ + fD / 2.f >= z )
					uiProperty |= pEntityInfo->uEntityData.sPlane.uiProperty;
			}
		}
		return uiProperty;
	}

	virtual bool IsBasicAttributeSet( NAVI_INST_HANDLE hHandle, float x, float z, eDBO_WORLD_ATTR_BASIC eAttrBasic )
	{
		if ( DBO_WORLD_ATTR_BASIC_FIRST > eAttrBasic || DBO_WORLD_ATTR_BASIC_LAST < eAttrBasic )
			return false;
		return 0 != ( GetAttribute( hHandle, x, z ) & m_aruiBasicAttributeCheckFlag[eAttrBasic] );
	}

	//////////////////////////////////////////////////////////////////////////
	// INtlNavi: heights (ground mesh, no agent)
	//////////////////////////////////////////////////////////////////////////

	virtual float GetHeight( NAVI_INST_HANDLE hHandle, float x, float y, float z )
	{
		NaviDt::Vec3 v;
		if ( !GroundNear( hHandle, x, y, z, DT_HORIZ_RANGE, DT_VERT_RANGE, v ) )
			return NAVI_FLT_MAX;
		return v.y;
	}

	virtual float GetGuaranteedHeight( NAVI_INST_HANDLE hHandle, float x, float y, float z )
	{
		NaviDt::Vec3 v;
		if ( !GroundNear( hHandle, x, y, z, DT_HORIZ_RANGE, DT_MAX_HEIGHT, v ) )
			return NAVI_FLT_MAX;
		return v.y;
	}

	virtual bool IsValidPos( NAVI_INST_HANDLE hHandle, sNAVI_POS& sSrcPos )
	{
		NaviDt::Vec3 v;
		return GroundNear( hHandle, sSrcPos.x, sSrcPos.y, sSrcPos.z, DT_FAST_HORIZ, DT_VERT_RANGE * 2.f, v );
	}

	//////////////////////////////////////////////////////////////////////////
	// INtlNavi: agent queries (radius class navmesh)
	//////////////////////////////////////////////////////////////////////////

	virtual bool FindNearestPos( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos )
	{
		sQUERY q;
		if ( !Prepare( hHandle, fAgentRadius, sSrcPos.x, sSrcPos.z, q ) )
			return false;
		NaviDt::Vec3 vNear, vFree;
		if ( !q.pData->GroundNear( q.uiGroup, NaviDt::Vec3( sSrcPos.x, sSrcPos.y, sSrcPos.z ), DT_HORIZ_RANGE, DT_VERT_RANGE, vNear ) )
			return false;
		if ( !q.pData->ClosestFree( q.uiGroup, q.nRadius, vNear, DT_CLOSEST_RANGE, vFree ) )
			return false;
		sSrcPos = sNAVI_POS( vFree.x, vFree.y, vFree.z );
		return true;
	}

	virtual bool FindNearestPos( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, int nHorizRange, int nClosestRange )
	{
		sQUERY q;
		if ( !Prepare( hHandle, fAgentRadius, sSrcPos.x, sSrcPos.z, q ) )
			return false;
		NaviDt::Vec3 vNear, vFree;
		if ( !q.pData->GroundNear( q.uiGroup, NaviDt::Vec3( sSrcPos.x, sSrcPos.y, sSrcPos.z ), PATH_COORD_TO_WORLD_COORD( (float)nHorizRange ), DT_VERT_RANGE * 2.f, vNear ) )
			return false;
		if ( !q.pData->ClosestFree( q.uiGroup, q.nRadius, vNear, PATH_COORD_TO_WORLD_COORD( (float)nClosestRange ), vFree ) )
			return false;
		sSrcPos = sNAVI_POS( vFree.x, vFree.y, vFree.z );
		return true;
	}

	virtual eCOL_TEST_RESULT CollisionTest( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, sNAVI_POS& sDestPos )
	{
		NaviDt::Vec3 vHit;
		return LineTest( hHandle, fAgentRadius, sSrcPos, sDestPos, DT_HORIZ_RANGE, DT_VERT_RANGE, true, vHit );
	}

	virtual eCOL_TEST_RESULT CollisionTest( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, sNAVI_POS& sDestPos, int nHorizRange )
	{
		NaviDt::Vec3 vHit;
		return LineTest( hHandle, fAgentRadius, sSrcPos, sDestPos, PATH_COORD_TO_WORLD_COORD( (float)nHorizRange ), DT_VERT_RANGE, true, vHit );
	}

	virtual eCOL_TEST_RESULT FirstCollisionTest( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, sNAVI_POS& sDestPos, sNAVI_POS& sFirstCollisionPos )
	{
		NaviDt::Vec3 vHit;
		eCOL_TEST_RESULT eResult = LineTest( hHandle, fAgentRadius, sSrcPos, sDestPos, DT_HORIZ_RANGE, DT_VERT_RANGE, false, vHit );
		if ( eResult == eCOL_TEST_RESULT_COL )
			sFirstCollisionPos = sNAVI_POS( vHit.x, vHit.y, vHit.z );
		return eResult;
	}

	virtual bool FindPath( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, sNAVI_POS& sDestPos, vecdef_NaviPosList& defNaviPosList )
	{
		// CNtlNaviPEWorld::FindPath: both ends taken on the ground within 20 m, no snapping to a free spot
		return PathQuery( hHandle, fAgentRadius, sSrcPos, sDestPos, DT_HORIZ_RANGE, DT_VERT_RANGE, false, defNaviPosList );
	}

protected:
	//////////////////////////////////////////////////////////////////////////
	// Helpers
	//////////////////////////////////////////////////////////////////////////

	struct sQUERY
	{
		sWORLD*					pWorld;
		const NaviDt::WorldData* pData;
		unsigned int			uiGroup;
		int						nRadius;
	};

	static uint64_t NowMs( void )
	{
		return (uint64_t)std::chrono::duration_cast<std::chrono::milliseconds>( std::chrono::steady_clock::now().time_since_epoch() ).count();
	}

	static sWORLD* WorldOf( NAVI_INST_HANDLE hHandle )
	{
		return hHandle ? ( (sINST*)hHandle )->pWorld : NULL;
	}

	sWORLD* FindWorld( unsigned int uiWorldID )
	{
		std::map< unsigned int, sWORLD* >::iterator it = m_mapWorlds.find( uiWorldID );
		return it == m_mapWorlds.end() ? NULL : it->second;
	}

	static unsigned int GetGroupID( const sWORLD* pWorld, float x, float z )
	{
		if ( NULL == pWorld || !pWorld->bOutdoor )
			return 0;
		unsigned int uiGroupX = (unsigned int)( ( x - pWorld->fMinX ) / pWorld->fGroupSize );
		unsigned int uiGroupZ = (unsigned int)( ( z - pWorld->fMinZ ) / pWorld->fGroupSize );
		return uiGroupX + uiGroupZ * pWorld->uiCrossGroupCnt;
	}

	bool GroundNear( NAVI_INST_HANDLE hHandle, float x, float y, float z, float fHoriz, float fVert, NaviDt::Vec3& vOut )
	{
		sWORLD* pWorld = WorldOf( hHandle );
		if ( NULL == pWorld || NULL == pWorld->pData )
			return false;
		return pWorld->pData->GroundNear( GetGroupID( pWorld, x, z ), NaviDt::Vec3( x, y, z ), fHoriz, fVert, vOut );
	}

	bool Prepare( NAVI_INST_HANDLE hHandle, float fAgentRadius, float x, float z, sQUERY& q )
	{
		q.pWorld = WorldOf( hHandle );
		if ( NULL == q.pWorld || NULL == q.pWorld->pData )
			return false;
		q.pData = q.pWorld->pData;
		q.nRadius = q.pData->GetRadiusIndex( fAgentRadius );
		if ( q.nRadius < 0 )
			return false;	// PathEngine: agent shape not in the world's agent list
		q.uiGroup = GetGroupID( q.pWorld, x, z );
		return q.pData->HasGroup( q.uiGroup );
	}

	eCOL_TEST_RESULT LineTest( NAVI_INST_HANDLE hHandle, float fAgentRadius, const sNAVI_POS& sSrcPos, const sNAVI_POS& sDestPos,
							   float fHoriz, float fVert, bool bSnapDest, NaviDt::Vec3& vHit )
	{
		sQUERY q;
		if ( !Prepare( hHandle, fAgentRadius, sSrcPos.x, sSrcPos.z, q ) )
			return eCOL_TEST_RESULT_FAILED;
		NaviDt::Vec3 vSrc, vDest;
		if ( !q.pData->GroundNear( q.uiGroup, NaviDt::Vec3( sSrcPos.x, sSrcPos.y, sSrcPos.z ), fHoriz, fVert, vSrc ) )
			return eCOL_TEST_RESULT_INVALID_SRC_POS;
		if ( !q.pData->GroundNear( q.uiGroup, NaviDt::Vec3( sDestPos.x, sDestPos.y, sDestPos.z ), fHoriz, fVert, vDest ) )
			return eCOL_TEST_RESULT_INVALID_DEST_POS;
		if ( bSnapDest )
		{
			NaviDt::Vec3 vFree;
			if ( !q.pData->ClosestFree( q.uiGroup, q.nRadius, vDest, fAgentRadius, vFree ) )
				return eCOL_TEST_RESULT_INVALID_DEST_POS;
			vDest = vFree;
		}
		NaviDt::eRAY_RESULT eRay = q.pData->Raycast( q.uiGroup, q.nRadius, vSrc, vDest, vHit );
		switch ( eRay )
		{
		case NaviDt::eRAY_NO_COL:		return eCOL_TEST_RESULT_NO_COL;
		case NaviDt::eRAY_COL:			return eCOL_TEST_RESULT_COL;
		case NaviDt::eRAY_INVALID_SRC:	return eCOL_TEST_RESULT_INVALID_SRC_POS;
		case NaviDt::eRAY_INVALID_DEST:	return eCOL_TEST_RESULT_INVALID_DEST_POS;
		default:						return eCOL_TEST_RESULT_FAILED;
		}
	}

	bool PathQuery( NAVI_INST_HANDLE hHandle, float fAgentRadius, const sNAVI_POS& sSrcPos, const sNAVI_POS& sDestPos,
					float fHoriz, float fVert, bool bSnapDest, vecdef_NaviPosList& defNaviPosList )
	{
		sQUERY q;
		if ( !Prepare( hHandle, fAgentRadius, sSrcPos.x, sSrcPos.z, q ) )
			return false;
		NaviDt::Vec3 vSrc, vDest;
		if ( !q.pData->GroundNear( q.uiGroup, NaviDt::Vec3( sSrcPos.x, sSrcPos.y, sSrcPos.z ), fHoriz, fVert, vSrc ) )
			return false;
		if ( !q.pData->GroundNear( q.uiGroup, NaviDt::Vec3( sDestPos.x, sDestPos.y, sDestPos.z ), fHoriz, fVert, vDest ) )
			return false;
		if ( bSnapDest )
		{
			NaviDt::Vec3 vFree;
			if ( !q.pData->ClosestFree( q.uiGroup, q.nRadius, vDest, fAgentRadius, vFree ) )
				return false;
			vDest = vFree;
		}
		std::vector<NaviDt::Vec3> vecPath;
		if ( !q.pData->FindPath( q.uiGroup, q.nRadius, vSrc, vDest, vecPath ) )
			return false;
		defNaviPosList.clear();
		defNaviPosList.reserve( vecPath.size() );
		for ( size_t i = 0; i < vecPath.size(); ++i )
			defNaviPosList.push_back( sNAVI_POS( vecPath[i].x, vecPath[i].y, vecPath[i].z ) );
		return true;
	}

	unsigned int GetFieldOrBlockProp( sWORLD* pWorld, float x, float z )
	{
		if ( pWorld->bOutdoor )
		{
			unsigned int uiFieldX = (unsigned int)( ( x - pWorld->fMinX ) / pWorld->fFieldSize );
			unsigned int uiFieldZ = (unsigned int)( ( z - pWorld->fMinZ ) / pWorld->fFieldSize );
			std::map< unsigned int, CNtlNaviPropOutDoorInfo* >::iterator it = pWorld->mapODProp.find( uiFieldX + uiFieldZ * pWorld->uiCrossFieldCnt );
			return it == pWorld->mapODProp.end() ? 0 : it->second->GetFieldProp();
		}
		unsigned int uiBlockX = (unsigned int)( ( x - pWorld->fMinX ) / pWorld->fBlockSize );
		unsigned int uiBlockZ = (unsigned int)( ( z - pWorld->fMinZ ) / pWorld->fBlockSize );
		std::map< unsigned int, CNtlNaviPropInDoorInfo* >::iterator it = pWorld->mapIDProp.find( uiBlockX + uiBlockZ * pWorld->uiCrossBlockCnt );
		return it == pWorld->mapIDProp.end() ? 0 : it->second->GetBlockProp();
	}

	bool LoadWorld( const char* pszNaviRoot, unsigned int uiWorldID, unsigned char byLoadFlags )
	{
		if ( FindWorld( uiWorldID ) )
			return true;

		char szID[32];
		snprintf( szID, sizeof( szID ), "%u", uiWorldID );
		std::string strWorldPath = NaviDt::JoinPath( pszNaviRoot ? pszNaviRoot : "", szID );

		sWORLD* pWorld = new sWORLD;
		pWorld->uiWorldID = uiWorldID;
		pWorld->pDataMng = new CNtlNaviDataMng;

		if ( !pWorld->pDataMng->Create( strWorldPath.c_str() ) || NULL == pWorld->pDataMng->Load_World() )
		{
			CNtlNaviLog::GetInstance()->Log( "[NAVI][DETOUR] Can not import world info data. [%s]", strWorldPath.c_str() );
			DestroyWorld( pWorld );
			return false;
		}

		CNtlNaviWorldInfo* pInfo = pWorld->pDataMng->GetLoadedWorld();
		pInfo->GetWorldMinPos( pWorld->fMinX, pWorld->fMinZ );
		pInfo->GetWorldMaxPos( pWorld->fMaxX, pWorld->fMaxZ );
		pWorld->bOutdoor = pInfo->GetType() == eNAVI_INFO_WORLD_OUTDOOR;
		if ( pWorld->bOutdoor )
		{
			CNtlNaviWorldOutDoorInfo* pOD = (CNtlNaviWorldOutDoorInfo*)pInfo;
			pWorld->fFieldSize = pOD->GetFieldSize();
			pWorld->fTileSize = pOD->GetTileSize();
			pWorld->fGroupSize = pWorld->fFieldSize * pOD->GetCrossFieldCntOfGroup();
			pWorld->uiCrossFieldCnt = (unsigned int)( ( pWorld->fMaxX - pWorld->fMinX ) / pWorld->fFieldSize );
			pWorld->uiCrossGroupCnt = (unsigned int)( ( pWorld->fMaxX - pWorld->fMinX ) / pWorld->fGroupSize );
		}
		else
		{
			CNtlNaviWorldInDoorInfo* pID = (CNtlNaviWorldInDoorInfo*)pInfo;
			pWorld->fBlockSize = pID->GetBlockSize();
			pWorld->uiCrossBlockCnt = (unsigned int)( ( pWorld->fMaxX - pWorld->fMinX ) / pWorld->fBlockSize );
		}

		std::string strProp = NaviDt::JoinPath( strWorldPath, PE_PROPERTY_FOLDER );
		if ( byLoadFlags & ePATH_DATA_LOAD_FLAG_LOAD_ONLY_PROPERTY )
		{
			if ( pWorld->bOutdoor )
			{
				for ( float fZ = pWorld->fMinZ; fZ < pWorld->fMaxZ; fZ += pWorld->fFieldSize )
					for ( float fX = pWorld->fMinX; fX < pWorld->fMaxX; fX += pWorld->fFieldSize )
					{
						unsigned int uiFieldID = (unsigned int)( ( fX - pWorld->fMinX ) / pWorld->fFieldSize + ( fZ - pWorld->fMinZ ) / pWorld->fFieldSize * pWorld->uiCrossFieldCnt );
						CNtlNaviPropOutDoorInfo* pProp = pWorld->pDataMng->Load_PropOutDoor( uiFieldID, strProp.c_str() );
						if ( pProp )
							pWorld->mapODProp[uiFieldID] = pProp;
					}
			}
			else
			{
				for ( float fZ = pWorld->fMinZ; fZ < pWorld->fMaxZ; fZ += pWorld->fBlockSize )
					for ( float fX = pWorld->fMinX; fX < pWorld->fMaxX; fX += pWorld->fBlockSize )
					{
						unsigned int uiBlockID = (unsigned int)( ( fX - pWorld->fMinX ) / pWorld->fBlockSize + ( fZ - pWorld->fMinZ ) / pWorld->fBlockSize * pWorld->uiCrossBlockCnt );
						CNtlNaviPropInDoorInfo* pProp = pWorld->pDataMng->Load_PropInDoor( uiBlockID, strProp.c_str() );
						if ( pProp )
							pWorld->mapIDProp[uiBlockID] = pProp;
					}
			}
			pWorld->byLoadedFlags |= ePATH_DATA_LOAD_FLAG_LOAD_ONLY_PROPERTY;
		}

		if ( byLoadFlags & ePATH_DATA_LOAD_FLAG_LOAD_ONLY_WORLD )
		{
			const unsigned int uiFolder = BakedFolderFor( uiWorldID );
			std::string strError;
			NaviDt::WorldData* pData = AcquireData( uiFolder, strError );
			if ( pData && uiFolder != uiWorldID && !CanShareData( pszNaviRoot, uiWorldID, uiFolder, pInfo, pData ) )
			{
				ReleaseData( pData );
				pData = NULL;
				strError = "ShareGroupData donor differs";
			}
			if ( pData )
			{
				if ( pData->GetHeader().uiWorldType != ( pWorld->bOutdoor ? (uint32_t)eNAVI_DT_WORLD_OUTDOOR : (uint32_t)eNAVI_DT_WORLD_INDOOR ) )
				{
					CNtlNaviLog::GetInstance()->Log( "[NAVI][DETOUR] World %u: baked data is for another world type, ignored (re-bake it)", uiWorldID );
					ReleaseData( pData );
				}
				else
				{
					pWorld->pData = pData;
					pWorld->byLoadedFlags |= ePATH_DATA_LOAD_FLAG_LOAD_ONLY_WORLD;
					if ( uiFolder != uiWorldID )
						CNtlNaviLog::GetInstance()->Log( "[NAVI][DETOUR] World %u: served from the baked data of world %u (ShareGroupData)", uiWorldID, uiFolder );
					CheckAgentList( pWorld, pInfo );
				}
			}
			else
			{
				CNtlNaviLog::GetInstance()->Log( "[NAVI][DETOUR] World %u: no baked data (%s)", uiWorldID, strError.c_str() );
			}
		}

		m_mapWorlds[uiWorldID] = pWorld;
		return true;
	}

	// Baked data of a folder, opened once and shared by every world it serves
	NaviDt::WorldData* AcquireData( unsigned int uiFolder, std::string& strError )
	{
		std::map< unsigned int, sDATA_REF >::iterator it = m_mapData.find( uiFolder );
		if ( it != m_mapData.end() )
		{
			++it->second.nRefs;
			return it->second.pData;
		}
		char szID[32];
		snprintf( szID, sizeof( szID ), "%u", uiFolder );
		NaviDt::WorldData* pData = new NaviDt::WorldData;
		if ( !pData->Open( NaviDt::JoinPath( m_strDataPath, szID ), strError ) )
		{
			delete pData;
			return NULL;
		}
		sDATA_REF sRef;
		sRef.pData = pData;
		sRef.nRefs = 1;
		m_mapData[uiFolder] = sRef;
		return pData;
	}

	void ReleaseData( NaviDt::WorldData* pData )
	{
		if ( NULL == pData )
			return;
		for ( std::map< unsigned int, sDATA_REF >::iterator it = m_mapData.begin(); it != m_mapData.end(); ++it )
		{
			if ( it->second.pData != pData )
				continue;
			if ( --it->second.nRefs <= 0 )
			{
				delete it->second.pData;
				m_mapData.erase( it );
			}
			return;
		}
		delete pData;	// not registered (should not happen)
	}

	static long long NaviFileSize( const std::string& strFile )
	{
		FILE* pFile = NaviDtOpenFile( strFile.c_str(), "rb" );
		if ( NULL == pFile )
			return -1;
		fseek( pFile, 0, SEEK_END );
		long lSize = ftell( pFile );
		fclose( pFile );
		return (long long)lSize;
	}

	// Same checks as CNtlNaviPEWorld::ShareWorldGroup: identical world info, and the world's own pathengine
	// meshes (when present on disk) have the sizes the donor's data was baked from.
	bool CanShareData( const char* pszNaviRoot, unsigned int uiWorldID, unsigned int uiDonor, CNtlNaviWorldInfo* pMine, const NaviDt::WorldData* pData )
	{
		char szDonor[32];
		snprintf( szDonor, sizeof( szDonor ), "%u", uiDonor );
		CNtlNaviDataMng clDonorMng;
		CNtlNaviWorldInfo* pTheirs = NULL;
		if ( clDonorMng.Create( NaviDt::JoinPath( pszNaviRoot ? pszNaviRoot : "", szDonor ).c_str() ) )
			pTheirs = clDonorMng.Load_World();

		bool bSame = pMine && pTheirs && pMine->GetType() == pTheirs->GetType() && pMine->GetAgencyCnt() == pTheirs->GetAgencyCnt();
		if ( bSame )
		{
			float fMinX1, fMinZ1, fMaxX1, fMaxZ1, fMinX2, fMinZ2, fMaxX2, fMaxZ2;
			pMine->GetWorldMinPos( fMinX1, fMinZ1 ); pMine->GetWorldMaxPos( fMaxX1, fMaxZ1 );
			pTheirs->GetWorldMinPos( fMinX2, fMinZ2 ); pTheirs->GetWorldMaxPos( fMaxX2, fMaxZ2 );
			bSame = fMinX1 == fMinX2 && fMinZ1 == fMinZ2 && fMaxX1 == fMaxX2 && fMaxZ1 == fMaxZ2;
			for ( int i = 0; bSame && i < pMine->GetAgencyCnt(); ++i )
				bSame = pMine->GetAgency( i ) == pTheirs->GetAgency( i );
			if ( bSame && pMine->GetType() == eNAVI_INFO_WORLD_OUTDOOR )
			{
				CNtlNaviWorldOutDoorInfo* pOD1 = (CNtlNaviWorldOutDoorInfo*)pMine;
				CNtlNaviWorldOutDoorInfo* pOD2 = (CNtlNaviWorldOutDoorInfo*)pTheirs;
				bSame = pOD1->GetTileSize() == pOD2->GetTileSize() && pOD1->GetFieldSize() == pOD2->GetFieldSize() &&
						pOD1->GetCrossFieldCntOfGroup() == pOD2->GetCrossFieldCntOfGroup() && pOD1->GetOverlapSize() == pOD2->GetOverlapSize();
			}
			else if ( bSame && pMine->GetType() == eNAVI_INFO_WORLD_INDOOR )
			{
				bSame = ( (CNtlNaviWorldInDoorInfo*)pMine )->GetBlockSize() == ( (CNtlNaviWorldInDoorInfo*)pTheirs )->GetBlockSize();
			}
		}
		clDonorMng.Delete();
		if ( !bSame )
		{
			CNtlNaviLog::GetInstance()->Log( "[NAVI][DETOUR] World %u: ShareGroupData skipped, world info differs from world %u", uiWorldID, uiDonor );
			return false;
		}

		char szID[32];
		snprintf( szID, sizeof( szID ), "%u", uiWorldID );
		const std::string strPE = NaviDt::JoinPath( NaviDt::JoinPath( pszNaviRoot ? pszNaviRoot : "", szID ), PE_PATHENGINE_FOLDER );
		std::vector<uint32_t> vecGroups;
		pData->GetGroupIDs( vecGroups );
		unsigned int uiChecked = 0;
		for ( size_t i = 0; i < vecGroups.size(); ++i )
		{
			char szMf[32];
			snprintf( szMf, sizeof( szMf ), "%u.mf", vecGroups[i] );
			long long llSize = NaviFileSize( NaviDt::JoinPath( strPE, szMf ) );
			if ( llSize < 0 )
				continue;
			const sNAVI_DT_INDEX_GROUP* pGroup = pData->GetGroupInfo( vecGroups[i] );
			if ( NULL == pGroup || (unsigned long long)llSize != pGroup->uiSourceMeshSize )
			{
				CNtlNaviLog::GetInstance()->Log( "[NAVI][DETOUR] World %u: ShareGroupData skipped, pathengine/%s differs from what world %u was baked from", uiWorldID, szMf, uiDonor );
				return false;
			}
			++uiChecked;
		}
		if ( uiChecked == 0 )
			CNtlNaviLog::GetInstance()->Log( "[NAVI][DETOUR] World %u: no pathengine meshes on disk to verify ShareGroupData against world %u (world info matches)", uiWorldID, uiDonor );
		return true;
	}

	void CheckAgentList( sWORLD* pWorld, CNtlNaviWorldInfo* pInfo )
	{
		for ( int i = 0; i < pInfo->GetAgencyCnt(); ++i )
			if ( pWorld->pData->GetRadiusIndex( pInfo->GetAgency( i ) ) < 0 )
				CNtlNaviLog::GetInstance()->Log( "[NAVI][DETOUR] World %u: agent radius %.2f is in worldinfo but was not baked", pWorld->uiWorldID, pInfo->GetAgency( i ) );
	}

	void DestroyWorld( sWORLD* pWorld )
	{
		if ( NULL == pWorld )
			return;
		if ( pWorld->pDataMng )
		{
			for ( std::map< unsigned int, CNtlNaviPropOutDoorInfo* >::iterator it = pWorld->mapODProp.begin(); it != pWorld->mapODProp.end(); ++it )
			{
				CNtlNaviInfo* p = it->second;
				pWorld->pDataMng->Unload_NaviInfo( p );
			}
			for ( std::map< unsigned int, CNtlNaviPropInDoorInfo* >::iterator it = pWorld->mapIDProp.begin(); it != pWorld->mapIDProp.end(); ++it )
			{
				CNtlNaviInfo* p = it->second;
				pWorld->pDataMng->Unload_NaviInfo( p );
			}
			pWorld->pDataMng->Delete();
			delete pWorld->pDataMng;
		}
		ReleaseData( pWorld->pData );
		delete pWorld;
	}

	void InitAttributeFlags( void )
	{
		// Same table as CNtlNaviImp::Create
		memset( m_aruiBasicAttributeCheckFlag, 0, sizeof( m_aruiBasicAttributeCheckFlag ) );
#define DT_ATTR_FLAG( group, basic ) m_aruiBasicAttributeCheckFlag[basic] |= 0x00000001 << group
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_TOWN, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_TOWN, DBO_WORLD_ATTR_BASIC_FORBID_VEHICLE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_TOWN, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_TOWN, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE );

		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_ENABLE_SWIM );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE );

		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FORBID_PC_BATTLE, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FORBID_PC_BATTLE, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FORBID_PC_BATTLE, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE );

		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FORBID_PC_SHOP, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP );

		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FORBID_ALL_MOVE, DBO_WORLD_ATTR_BASIC_FORBID_PC_MOVE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FORBID_ALL_MOVE, DBO_WORLD_ATTR_BASIC_FORBID_NPC_MOVE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FORBID_ALL_MOVE, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE );

		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FORBID_MOB_MOVE, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE );

		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_DAMAGE_SMALL );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_ENABLE_SWIM );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_DAMAGE_LARGE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE );

		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_DRAGONBALL_SCRAMBLE_SAFE_ZONE, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE );

		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FREE_PVP_ZONE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FORBID_VEHICLE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE );

		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_MINI_INDOOR_TILE, DBO_WORLD_ATTR_BASIC_MINI_INDOOR );
		DT_ATTR_FLAG( DBO_WORLD_ATTR_GROUP_MINI_INDOOR_GATE, DBO_WORLD_ATTR_BASIC_MINI_INDOOR );
#undef DT_ATTR_FLAG
	}
};


INtlNaviDetourBackend* NaviGetDetourBackend( void )
{
	return CNtlNaviDetour::GetInstance();
}

#endif	// NTL_NAVI_DETOUR_AVAILABLE
