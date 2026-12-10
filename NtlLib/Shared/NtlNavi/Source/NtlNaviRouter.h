#ifndef _NTL_NAVI_ROUTER_H_
#define _NTL_NAVI_ROUTER_H_


#include <string>
#include <mutex>
#include <atomic>
#include <stdio.h>


//////////////////////////////////////////////////////////////////////////
//
// CNtlNaviRouter
//
// GetNaviEngine() returns this object. It picks a navigation backend per
// world ([Navigator] Backend / BackendOverride) and forwards every call to it.
// Instance handles it returns wrap the backend's own handle, so a call never
// needs a lookup or a lock to find its backend. With only PathEngine
// configured it returns PathEngine's handle itself.
//
//   pathengine  PathEngine (Windows only). Default, and the only backend used
//               when nothing is configured: then every call goes straight to
//               PathEngine exactly as before the router existed.
//   detour      Recast/Detour data from [Navigator] DetourDataPath. A world
//               without baked data falls back to PathEngine with a log line;
//               where PathEngine does not exist (Linux) it has no navigation
//               (same as a world listed in AllowWorldsWithoutNavigation).
//   shadow      PathEngine answers; 1 of every ShadowSampleRate calls is also
//               asked to Detour and differences go to ShadowLogPath.
//
//////////////////////////////////////////////////////////////////////////

class INtlNaviDetourBackend;

class CNtlNaviRouter : public INtlNavi
{
public:
	static CNtlNaviRouter*			GetInstance( void );

protected:
	struct sROUTED_HANDLE
	{
		INtlNavi*						pBackend;
		NAVI_INST_HANDLE				hInner;
		INtlNavi*						pShadow;		// shadow mode: Detour, compared on the same call (else NULL)
		NAVI_INST_HANDLE				hShadowInner;
		unsigned int					uiWorldID;
	};

	INtlNavi*						m_pPathEngine;	// NULL in builds without PathEngine (Linux)
	INtlNaviDetourBackend*			m_pDetour;		// NULL in builds without Recast/Detour
	INtlNavi*						m_pNone;		// answers like PathEngine does for a world it has not loaded

	eNAVI_BACKEND					m_eDefaultBackend;
	std::map< unsigned int, eNAVI_BACKEND >	m_defBackendOverride;
	std::map< unsigned int, eNAVI_BACKEND >	m_defActive;		// after LoadPathEngineData (eNAVI_BACKEND_COUNT = none)

	std::string						m_strDetourDataPath;
	unsigned int					m_uiShadowSampleRate;
	std::string						m_strShadowLogPath;

	bool							m_bLoggedFallback;
	bool							m_bDetourCreated;
	bool							m_bPlainPathEngine;	// IsPlainPathEngine() at configure time: handles are PathEngine's own

	// Shadow statistics
	FILE*							m_pShadowLog;
	std::mutex						m_mtxShadow;
	std::atomic<unsigned int>		m_uiShadowTick;
	std::atomic<unsigned int>		m_uiShadowSamples;
	std::atomic<unsigned int>		m_uiShadowDiverged;

public:
	CNtlNaviRouter( void );
	~CNtlNaviRouter( void );

	void							Configure( eNAVI_BACKEND eDefault, const std::map< unsigned int, eNAVI_BACKEND >& defOverride );
	void							ConfigureDetour( const char* pszDetourDataPath, unsigned int uiShadowSampleRate, const char* pszShadowLogPath );

	// Backend requested for the world (config), and the one actually used (available)
	eNAVI_BACKEND					GetRequestedBackend( unsigned int uiWorldID ) const;
	eNAVI_BACKEND					GetActiveBackend( unsigned int uiWorldID ) const;

protected:
	bool							IsPlainPathEngine( void ) const;
	INtlNavi*						GetBackendForWorld( unsigned int uiWorldID ) const;
	INtlNavi*						GetDefaultBackend( void ) const { return m_pPathEngine ? m_pPathEngine : m_pNone; }
	bool							EnsureDetourCreated( void );

	// A NULL handle (world without navigation) goes to the default backend with a NULL handle,
	// so it gets exactly the answer PathEngine gave before the router existed.
	// With plain PathEngine the handle is not wrapped (see CreateInstanceHandler).
	bool							IsRouted( NAVI_INST_HANDLE hHandle ) const	{ return !m_bPlainPathEngine && hHandle; }
	INtlNavi*						BackendOf( NAVI_INST_HANDLE hHandle ) const	{ return IsRouted( hHandle ) ? ((sROUTED_HANDLE*)hHandle)->pBackend : GetDefaultBackend(); }
	NAVI_INST_HANDLE				InnerOf( NAVI_INST_HANDLE hHandle ) const	{ return IsRouted( hHandle ) ? ((sROUTED_HANDLE*)hHandle)->hInner : hHandle; }
	sROUTED_HANDLE*					ShadowOf( NAVI_INST_HANDLE hHandle ) const	{ return ( IsRouted( hHandle ) && ((sROUTED_HANDLE*)hHandle)->pShadow ) ? (sROUTED_HANDLE*)hHandle : NULL; }

	void							LogBackendChoice( void );

	// Shadow: true when this call should also be asked to Detour
	bool							ShadowSample( sROUTED_HANDLE* pRouted );
	void							ShadowReport( sROUTED_HANDLE* pRouted, const char* pszFunc, const char* pszFormat, ... );
	void							ShadowSummary( const char* pszWhy );

public:
	virtual bool					Create( INtlNaviLog* pLog, const char* pPathDllName, bool bThreadLoading );
	virtual void					Delete( void );

	virtual bool					ImportWorldToolData( const char* pRootFolder );
	virtual void					GetListImportedWorldIDList( vecdef_WorldIDList& vecOut );
	virtual bool					ExportPathEngineData( const char* pRootFolder );
	virtual bool					ExportPathEngineDataSelect( const char* pRootFolder, mapdef_ExportList& list );
	virtual bool					UpdateToolData( void );
	virtual int						GetWorldVertexCount( NAVI_INST_HANDLE hHandle );
	virtual int						GetWorldVertexCount( unsigned int uiWorldID );
	virtual bool					GetWorldVertexToBuffer( NAVI_INST_HANDLE hHandle, sNAVI_VERTEX* pBuffer );
	virtual bool					GetWorldVertexToBuffer( unsigned int uiWorldID, sNAVI_VERTEX* pBuffer );
	virtual iMesh*					GetNearestMesh( NAVI_INST_HANDLE hHandle, sNAVI_POS& vPos );

	virtual bool					LoadPathEngineData( const char* pRootFolder, vecdef_WorldIDList& defWorldIDList, unsigned char byLoadFlags );
	virtual bool					WaitUntilLoadingFinish( unsigned int uiWaitTime, unsigned int& uiResult );
	virtual unsigned int			GetLoadingTime( void );
	virtual unsigned long			GetTotalMemory( void );
	virtual NAVI_INST_HANDLE		CreateInstanceHandler( unsigned int uiWorldID );
	virtual void					DeleteInstanceHandler( NAVI_INST_HANDLE hHandle );
	virtual bool					IsPropDataLoaded( unsigned int uiWorldID );
	virtual bool					IsPathDataLoaded( unsigned int uiWorldID );
	virtual bool					CanSupportAgent( NAVI_INST_HANDLE hHandle, float fAgentRadius );
	virtual unsigned int			GetTextAllIndex( NAVI_INST_HANDLE hHandle, float x, float z );
	virtual unsigned int			GetZoneIndex( NAVI_INST_HANDLE hHandle, float x, float z );
	virtual unsigned int			GetAttribute( NAVI_INST_HANDLE hHandle, float x, float z );
	virtual bool					IsBasicAttributeSet( NAVI_INST_HANDLE hHandle, float x, float z, eDBO_WORLD_ATTR_BASIC eAttrBasic );
	virtual float					GetHeight( NAVI_INST_HANDLE hHandle, float x, float y, float z );
	virtual float					GetGuaranteedHeight( NAVI_INST_HANDLE hHandle, float x, float y, float z );
	virtual bool					FindNearestPos( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos );
	virtual eCOL_TEST_RESULT		CollisionTest( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, sNAVI_POS& sDestPos );
	virtual eCOL_TEST_RESULT		CollisionTest( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, sNAVI_POS& sDestPos, int nHorizRange );
	virtual eCOL_TEST_RESULT		FirstCollisionTest( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, sNAVI_POS& sDestPos, sNAVI_POS& sFirstCollisionPos );
	virtual bool					FindPath( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, sNAVI_POS& sDestPos, vecdef_NaviPosList& defNaviPosList );
	virtual bool					FindNearestPos( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, int nHorizRange, int nClosestRange );
	virtual bool					IsValidPos( NAVI_INST_HANDLE hHandle, sNAVI_POS& sSrcPos );
};


#endif
