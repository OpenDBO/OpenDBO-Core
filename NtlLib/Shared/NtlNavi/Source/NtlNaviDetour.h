#ifndef _NTL_NAVI_DETOUR_H_
#define _NTL_NAVI_DETOUR_H_

//////////////////////////////////////////////////////////////////////////
//
// Detour navigation backend ([Navigator] Backend=detour|shadow).
//
// Answers the INtlNavi calls from baked Recast/Detour data
// (DetourDataPath/<world>/, see NtlNaviDetourFormat.h) and takes world info and
// properties (attribute / zone / text index) from the same path_navi_data
// folder PathEngine uses, through CNtlNaviDataMng (no PathEngine involved).
//
// Built only when Recast/Detour is present (third_party/recastnavigation-1.6.0,
// scripts/deps/fetch-deps.py). Otherwise NaviGetDetourBackend() returns NULL and
// the router keeps every world on PathEngine.
//
//////////////////////////////////////////////////////////////////////////

class INtlNaviDetourBackend : public INtlNavi
{
public:
	virtual ~INtlNaviDetourBackend( void ) {}

	// Root of the baked data (one folder per world id). Call before LoadWorlds().
	virtual void					SetDataPath( const char* pszDetourRoot )						= 0;

	// Baked data exists (and its index is readable) for this world
	virtual bool					HasWorldData( unsigned int uiWorldID )						= 0;

	// Loads world info + properties from pszNaviRoot/<world>/ and opens the baked data of each world.
	// Navmesh tiles themselves load lazily on first use.
	virtual bool					LoadWorlds( const char* pszNaviRoot, const vecdef_WorldIDList& defWorlds, unsigned char byLoadFlags ) = 0;
};

// NULL when this build has no Recast/Detour
INtlNaviDetourBackend* NaviGetDetourBackend( void );

// Folder names under a directory that are plain numbers (world ids). Portable (Windows / Linux).
void NaviListNumericFolders( const char* pszRoot, vecdef_WorldIDList& vecOut );

#endif
