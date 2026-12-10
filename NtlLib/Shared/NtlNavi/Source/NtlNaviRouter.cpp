#include "precomp_navi.h"
#include "NtlNaviRouter.h"
#include "NtlNaviDetour.h"
#include "NtlNaviLog.h"

#include <string.h>
#include <stdarg.h>
#include <math.h>

// PathEngine is a closed Windows-only DLL: builds without it (Linux) define NTL_NAVI_NO_PATHENGINE
// (cmake/DboDetour.cmake) and do not compile CNtlNaviImp at all.
#if !defined(_WIN32) && !defined(NTL_NAVI_NO_PATHENGINE)
	#define NTL_NAVI_NO_PATHENGINE 1
#endif

#ifndef NTL_NAVI_NO_PATHENGINE
	#include "NtlNaviImp.h"
#endif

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
// Backend for worlds nobody serves: the answers PathEngine gives for a world it has not loaded
//////////////////////////////////////////////////////////////////////////

class CNtlNaviNone : public INtlNavi
{
public:
	virtual bool					Create( INtlNaviLog* pLog, const char*, bool )	{ if ( pLog ) CNtlNaviLog::GetInstance()->SetLog( pLog ); return true; }
	virtual void					Delete( void )										{}
	virtual bool					ImportWorldToolData( const char* )					{ return false; }
	virtual void					GetListImportedWorldIDList( vecdef_WorldIDList& v )	{ v.clear(); }
	virtual bool					ExportPathEngineData( const char* )					{ return false; }
	virtual bool					ExportPathEngineDataSelect( const char*, mapdef_ExportList& ) { return false; }
	virtual bool					UpdateToolData( void )								{ return true; }
	virtual int						GetWorldVertexCount( NAVI_INST_HANDLE )				{ return -1; }
	virtual int						GetWorldVertexCount( unsigned int )					{ return -1; }
	virtual bool					GetWorldVertexToBuffer( NAVI_INST_HANDLE, sNAVI_VERTEX* )	{ return false; }
	virtual bool					GetWorldVertexToBuffer( unsigned int, sNAVI_VERTEX* )		{ return false; }
	virtual iMesh*					GetNearestMesh( NAVI_INST_HANDLE, sNAVI_POS& )		{ return NULL; }
	virtual bool					LoadPathEngineData( const char*, vecdef_WorldIDList&, unsigned char ) { return true; }
	virtual bool					WaitUntilLoadingFinish( unsigned int, unsigned int& uiResult ) { uiResult = 0; return true; }
	virtual unsigned int			GetLoadingTime( void )								{ return 0; }
	virtual unsigned long			GetTotalMemory( void )								{ return 0; }
	virtual NAVI_INST_HANDLE		CreateInstanceHandler( unsigned int )				{ return NULL; }
	virtual void					DeleteInstanceHandler( NAVI_INST_HANDLE )			{}
	virtual bool					IsPropDataLoaded( unsigned int )					{ return false; }
	virtual bool					IsPathDataLoaded( unsigned int )					{ return false; }
	virtual bool					CanSupportAgent( NAVI_INST_HANDLE, float )			{ return false; }
	virtual unsigned int			GetTextAllIndex( NAVI_INST_HANDLE, float, float )	{ return 0xffffffff; }
	virtual unsigned int			GetZoneIndex( NAVI_INST_HANDLE, float, float )		{ return 0xffffffff; }
	virtual unsigned int			GetAttribute( NAVI_INST_HANDLE, float, float )		{ return 0; }
	virtual bool					IsBasicAttributeSet( NAVI_INST_HANDLE, float, float, eDBO_WORLD_ATTR_BASIC ) { return false; }
	virtual float					GetHeight( NAVI_INST_HANDLE, float, float, float )	{ return NAVI_FLT_MAX; }
	virtual float					GetGuaranteedHeight( NAVI_INST_HANDLE, float, float, float ) { return NAVI_FLT_MAX; }
	virtual bool					FindNearestPos( NAVI_INST_HANDLE, float, sNAVI_POS& ) { return false; }
	virtual eCOL_TEST_RESULT		CollisionTest( NAVI_INST_HANDLE, float, sNAVI_POS&, sNAVI_POS& ) { return eCOL_TEST_RESULT_FAILED; }
	virtual eCOL_TEST_RESULT		CollisionTest( NAVI_INST_HANDLE, float, sNAVI_POS&, sNAVI_POS&, int ) { return eCOL_TEST_RESULT_FAILED; }
	virtual eCOL_TEST_RESULT		FirstCollisionTest( NAVI_INST_HANDLE, float, sNAVI_POS&, sNAVI_POS&, sNAVI_POS& ) { return eCOL_TEST_RESULT_FAILED; }
	virtual bool					FindPath( NAVI_INST_HANDLE, float, sNAVI_POS&, sNAVI_POS&, vecdef_NaviPosList& ) { return false; }
	virtual bool					FindNearestPos( NAVI_INST_HANDLE, float, sNAVI_POS&, int, int ) { return false; }
	virtual bool					IsValidPos( NAVI_INST_HANDLE, sNAVI_POS& )			{ return false; }
};

static CNtlNaviNone g_clNaviNone;


//////////////////////////////////////////////////////////////////////////
// Public entry points (NtlNavi.h)
//////////////////////////////////////////////////////////////////////////

INtlNavi* GetNaviEngine( void )
{
	return CNtlNaviRouter::GetInstance();
}

void NaviConfigureBackend( eNAVI_BACKEND eDefault, const std::map< unsigned int, eNAVI_BACKEND >& defOverride )
{
	CNtlNaviRouter::GetInstance()->Configure( eDefault, defOverride );
}

void NaviConfigureDetour( const char* pszDetourDataPath, unsigned int uiShadowSampleRate, const char* pszShadowLogPath )
{
	CNtlNaviRouter::GetInstance()->ConfigureDetour( pszDetourDataPath, uiShadowSampleRate, pszShadowLogPath );
}

bool NaviIsPathEngineBuilt( void )
{
#ifdef NTL_NAVI_NO_PATHENGINE
	return false;
#else
	return true;
#endif
}

bool NaviIsDetourBuilt( void )
{
	return NULL != NaviGetDetourBackend();
}

static bool NaviNameEquals( const char* a, const char* b )
{
	for ( ; *a && *b; ++a, ++b )
	{
		char ca = ( *a >= 'A' && *a <= 'Z' ) ? (char)( *a - 'A' + 'a' ) : *a;
		if ( ca != *b )
			return false;
	}
	return *a == *b;
}

bool NaviParseBackendName( const char* pszName, eNAVI_BACKEND& eOut )
{
	if ( NULL == pszName )
		return false;

	// trim spaces/tabs
	while ( *pszName == ' ' || *pszName == '\t' ) ++pszName;
	char szBuf[32];
	size_t len = strlen( pszName );
	while ( len > 0 && ( pszName[len - 1] == ' ' || pszName[len - 1] == '\t' || pszName[len - 1] == '\r' || pszName[len - 1] == '\n' ) ) --len;
	if ( len == 0 || len >= sizeof( szBuf ) )
		return false;
	memcpy( szBuf, pszName, len );
	szBuf[len] = '\0';

	if ( NaviNameEquals( szBuf, "pathengine" ) )	{ eOut = eNAVI_BACKEND_PATHENGINE; return true; }
	if ( NaviNameEquals( szBuf, "detour" ) )		{ eOut = eNAVI_BACKEND_DETOUR; return true; }
	if ( NaviNameEquals( szBuf, "shadow" ) )		{ eOut = eNAVI_BACKEND_SHADOW; return true; }
	return false;
}

const char* NaviBackendName( eNAVI_BACKEND eBackend )
{
	switch ( eBackend )
	{
	case eNAVI_BACKEND_PATHENGINE:	return "pathengine";
	case eNAVI_BACKEND_DETOUR:		return "detour";
	case eNAVI_BACKEND_SHADOW:		return "shadow";
	case eNAVI_BACKEND_COUNT:		return "none";
	default:						return "unknown";
	}
}

eNAVI_BACKEND NaviGetActiveBackend( unsigned int uiWorldID )
{
	return CNtlNaviRouter::GetInstance()->GetActiveBackend( uiWorldID );
}


//////////////////////////////////////////////////////////////////////////
// CNtlNaviRouter
//////////////////////////////////////////////////////////////////////////

CNtlNaviRouter* CNtlNaviRouter::GetInstance( void )
{
	static CNtlNaviRouter g_clNaviRouter;
	return &g_clNaviRouter;
}

CNtlNaviRouter::CNtlNaviRouter( void )
#ifdef NTL_NAVI_NO_PATHENGINE
	: m_pPathEngine( NULL )
#else
	: m_pPathEngine( CNtlNaviImp::GetInstance() )
#endif
	, m_pDetour( NaviGetDetourBackend() )
	, m_pNone( &g_clNaviNone )
	, m_eDefaultBackend( eNAVI_BACKEND_PATHENGINE )
	, m_uiShadowSampleRate( 100 )
	, m_bLoggedFallback( false )
	, m_bDetourCreated( false )
	, m_pShadowLog( NULL )
	, m_uiShadowTick( 0 )
	, m_uiShadowSamples( 0 )
	, m_uiShadowDiverged( 0 )
{
	m_bPlainPathEngine = IsPlainPathEngine();
}

CNtlNaviRouter::~CNtlNaviRouter( void )
{
	if ( m_pShadowLog )
	{
		fclose( m_pShadowLog );
		m_pShadowLog = NULL;
	}
}

void CNtlNaviRouter::Configure( eNAVI_BACKEND eDefault, const std::map< unsigned int, eNAVI_BACKEND >& defOverride )
{
	m_eDefaultBackend = eDefault;
	m_defBackendOverride = defOverride;
	m_bLoggedFallback = false;
	m_bPlainPathEngine = IsPlainPathEngine();
}

void CNtlNaviRouter::ConfigureDetour( const char* pszDetourDataPath, unsigned int uiShadowSampleRate, const char* pszShadowLogPath )
{
	m_strDetourDataPath = pszDetourDataPath ? pszDetourDataPath : "";
	m_uiShadowSampleRate = uiShadowSampleRate ? uiShadowSampleRate : 100;
	m_strShadowLogPath = pszShadowLogPath ? pszShadowLogPath : "";
}

bool CNtlNaviRouter::IsPlainPathEngine( void ) const
{
	// Nothing but PathEngine configured: forward everything untouched (behaviour of the build before the router).
	if ( NULL == m_pPathEngine || m_eDefaultBackend != eNAVI_BACKEND_PATHENGINE )
		return false;
	for ( std::map< unsigned int, eNAVI_BACKEND >::const_iterator it = m_defBackendOverride.begin(); it != m_defBackendOverride.end(); ++it )
		if ( it->second != eNAVI_BACKEND_PATHENGINE )
			return false;
	return true;
}

eNAVI_BACKEND CNtlNaviRouter::GetRequestedBackend( unsigned int uiWorldID ) const
{
	std::map< unsigned int, eNAVI_BACKEND >::const_iterator it = m_defBackendOverride.find( uiWorldID );
	return it == m_defBackendOverride.end() ? m_eDefaultBackend : it->second;
}

eNAVI_BACKEND CNtlNaviRouter::GetActiveBackend( unsigned int uiWorldID ) const
{
	std::map< unsigned int, eNAVI_BACKEND >::const_iterator it = m_defActive.find( uiWorldID );
	if ( it != m_defActive.end() )
		return it->second;
	return m_pPathEngine ? eNAVI_BACKEND_PATHENGINE : eNAVI_BACKEND_COUNT;
}

INtlNavi* CNtlNaviRouter::GetBackendForWorld( unsigned int uiWorldID ) const
{
	switch ( GetActiveBackend( uiWorldID ) )
	{
	case eNAVI_BACKEND_DETOUR:		return m_pDetour ? (INtlNavi*)m_pDetour : m_pNone;
	case eNAVI_BACKEND_PATHENGINE:
	case eNAVI_BACKEND_SHADOW:		return m_pPathEngine ? m_pPathEngine : m_pNone;
	default:						return m_pNone;
	}
}

bool CNtlNaviRouter::EnsureDetourCreated( void )
{
	if ( NULL == m_pDetour )
		return false;
	if ( !m_bDetourCreated )
	{
		m_pDetour->Create( NULL, NULL, false );	// the log is installed by Create() already
		m_pDetour->SetDataPath( m_strDetourDataPath.c_str() );
		m_bDetourCreated = true;
	}
	return true;
}

void CNtlNaviRouter::LogBackendChoice( void )
{
	if ( m_bLoggedFallback )
		return;
	m_bLoggedFallback = true;

	CNtlNaviLog::GetInstance()->Log( "[NAVI] Backend default=%s, %u world override(s), pathengine %s, detour %s",
		NaviBackendName( m_eDefaultBackend ), (unsigned int)m_defBackendOverride.size(),
		m_pPathEngine ? "built" : "NOT built", m_pDetour ? "built" : "NOT built" );

	if ( m_eDefaultBackend != eNAVI_BACKEND_PATHENGINE || !m_defBackendOverride.empty() )
		CNtlNaviLog::GetInstance()->Log( "[NAVI] DetourDataPath=%s ShadowSampleRate=%u ShadowLogPath=%s",
			m_strDetourDataPath.c_str(), m_uiShadowSampleRate, m_strShadowLogPath.c_str() );

	if ( NULL == m_pPathEngine && ( m_eDefaultBackend == eNAVI_BACKEND_PATHENGINE || m_eDefaultBackend == eNAVI_BACKEND_SHADOW ) )
		CNtlNaviLog::GetInstance()->Log( "[NAVI] WARNING: Backend=%s needs PathEngine, which this build does not have: worlds use detour where baked, otherwise NO navigation",
			NaviBackendName( m_eDefaultBackend ) );
	if ( NULL == m_pDetour && ( m_eDefaultBackend != eNAVI_BACKEND_PATHENGINE ) )
		CNtlNaviLog::GetInstance()->Log( "[NAVI] WARNING: Backend=%s but this build has no Recast/Detour (third_party/recastnavigation-1.6.0 missing at build time)",
			NaviBackendName( m_eDefaultBackend ) );
}


//////////////////////////////////////////////////////////////////////////
// Engine lifetime and loading: every backend
//////////////////////////////////////////////////////////////////////////

bool CNtlNaviRouter::Create( INtlNaviLog* pLog, const char* pPathDllName, bool bThreadLoading )
{
	if ( IsPlainPathEngine() )
	{
		bool bResult = m_pPathEngine->Create( pLog, pPathDllName, bThreadLoading );	// also installs the log
		LogBackendChoice();
		return bResult;
	}

	bool bResult = true;
	if ( m_pPathEngine )
	{
		bResult = m_pPathEngine->Create( pLog, pPathDllName, bThreadLoading );
		if ( !bResult && m_eDefaultBackend == eNAVI_BACKEND_DETOUR && m_pDetour )
		{
			// Detour does not need the DLL. Worlds without baked data will have no navigation.
			CNtlNaviLog::GetInstance()->Log( "[NAVI] WARNING: PathEngine could not start (%s); continuing with detour only", pPathDllName ? pPathDllName : "(null)" );
			m_pPathEngine = NULL;
			bResult = true;
		}
	}
	else
	{
		m_pNone->Create( pLog, pPathDllName, bThreadLoading );	// installs the log
	}

	LogBackendChoice();
	if ( m_eDefaultBackend != eNAVI_BACKEND_PATHENGINE || !m_defBackendOverride.empty() )
		EnsureDetourCreated();
	return bResult;
}

void CNtlNaviRouter::Delete( void )
{
	if ( m_uiShadowSamples.load() )
		ShadowSummary( "shutdown" );
	if ( m_pPathEngine )
		m_pPathEngine->Delete();
	if ( m_pDetour && m_bDetourCreated )
		m_pDetour->Delete();
	m_defActive.clear();
}

bool CNtlNaviRouter::LoadPathEngineData( const char* pRootFolder, vecdef_WorldIDList& defWorldIDList, unsigned char byLoadFlags )
{
	if ( IsPlainPathEngine() )
		return m_pPathEngine->LoadPathEngineData( pRootFolder, defWorldIDList, byLoadFlags );

	// Decide every world folder before loading anything
	vecdef_WorldIDList vecAll;
	NaviListNumericFolders( pRootFolder, vecAll );

	vecdef_WorldIDList vecPESkip = defWorldIDList;	// PathEngine contract: folders NOT to load
	vecdef_WorldIDList vecDetour;
	unsigned int uiCnt[eNAVI_BACKEND_COUNT + 1] = { 0 };
	bool bDetour = EnsureDetourCreated();

	m_defActive.clear();
	for ( size_t i = 0; i < vecAll.size(); ++i )
	{
		unsigned int uiWorld = vecAll[i];
		if ( std::find( defWorldIDList.begin(), defWorldIDList.end(), uiWorld ) != defWorldIDList.end() )
			continue;

		eNAVI_BACKEND eWant = GetRequestedBackend( uiWorld );
		bool bHasDetour = bDetour && ( eWant != eNAVI_BACKEND_PATHENGINE || NULL == m_pPathEngine ) && m_pDetour->HasWorldData( uiWorld );
		eNAVI_BACKEND eActive;

		if ( eWant == eNAVI_BACKEND_PATHENGINE && m_pPathEngine )
			eActive = eNAVI_BACKEND_PATHENGINE;
		else if ( eWant == eNAVI_BACKEND_SHADOW && m_pPathEngine )
		{
			eActive = eNAVI_BACKEND_SHADOW;
			if ( !bHasDetour )
				CNtlNaviLog::GetInstance()->Log( "[NAVI] World %u: shadow without baked Detour data, nothing to compare (pathengine only)", uiWorld );
		}
		else if ( bHasDetour )
			eActive = eNAVI_BACKEND_DETOUR;
		else if ( m_pPathEngine )
		{
			eActive = eNAVI_BACKEND_PATHENGINE;
			CNtlNaviLog::GetInstance()->Log( "[NAVI] WARNING: world %u asks for %s but has no Detour data under %s: using pathengine",
				uiWorld, NaviBackendName( eWant ), m_strDetourDataPath.c_str() );
		}
		else
		{
			eActive = eNAVI_BACKEND_COUNT;
			CNtlNaviLog::GetInstance()->Log( "[NAVI] WARNING: world %u has NO NAVIGATION: no Detour data under %s and no PathEngine in this build (list it in AllowWorldsWithoutNavigation or bake it)",
				uiWorld, m_strDetourDataPath.c_str() );
		}

		m_defActive[uiWorld] = eActive;
		uiCnt[eActive]++;

		if ( eActive == eNAVI_BACKEND_DETOUR || eActive == eNAVI_BACKEND_COUNT )
			vecPESkip.push_back( uiWorld );
		if ( eActive == eNAVI_BACKEND_DETOUR || ( eActive == eNAVI_BACKEND_SHADOW && bHasDetour ) )
			vecDetour.push_back( uiWorld );
	}

	CNtlNaviLog::GetInstance()->Log( "[NAVI] Worlds: pathengine=%u detour=%u shadow=%u none=%u",
		uiCnt[eNAVI_BACKEND_PATHENGINE], uiCnt[eNAVI_BACKEND_DETOUR], uiCnt[eNAVI_BACKEND_SHADOW], uiCnt[eNAVI_BACKEND_COUNT] );

	bool bResult = true;
	if ( m_pPathEngine )
		bResult = m_pPathEngine->LoadPathEngineData( pRootFolder, vecPESkip, byLoadFlags );

	if ( bDetour && !vecDetour.empty() )
	{
		if ( !m_pDetour->LoadWorlds( pRootFolder, vecDetour, byLoadFlags ) )
		{
			// A world whose world info can not be read is not usable: same outcome as a PathEngine import failure
			CNtlNaviLog::GetInstance()->Log( "[NAVI] Detour: some worlds failed to load (see above)" );
			bResult = false;
		}
	}
	return bResult;
}

bool CNtlNaviRouter::WaitUntilLoadingFinish( unsigned int uiWaitTime, unsigned int& uiResult )
{
	return GetDefaultBackend()->WaitUntilLoadingFinish( uiWaitTime, uiResult );
}

unsigned int CNtlNaviRouter::GetLoadingTime( void )
{
	unsigned int uiTime = GetDefaultBackend()->GetLoadingTime();
	if ( m_pDetour && m_bDetourCreated && uiTime != 0xffffffff )
		uiTime += m_pDetour->GetLoadingTime();
	return uiTime;
}

unsigned long CNtlNaviRouter::GetTotalMemory( void )
{
	unsigned long ulBytes = GetDefaultBackend()->GetTotalMemory();
	if ( m_pDetour && m_bDetourCreated )
		ulBytes += m_pDetour->GetTotalMemory();
	return ulBytes;
}


//////////////////////////////////////////////////////////////////////////
// Tools: PathEngine only (the export format is PathEngine's)
//////////////////////////////////////////////////////////////////////////

bool CNtlNaviRouter::ImportWorldToolData( const char* pRootFolder )
{
	return GetDefaultBackend()->ImportWorldToolData( pRootFolder );
}

void CNtlNaviRouter::GetListImportedWorldIDList( vecdef_WorldIDList& vecOut )
{
	GetDefaultBackend()->GetListImportedWorldIDList( vecOut );
}

bool CNtlNaviRouter::ExportPathEngineData( const char* pRootFolder )
{
	return GetDefaultBackend()->ExportPathEngineData( pRootFolder );
}

bool CNtlNaviRouter::ExportPathEngineDataSelect( const char* pRootFolder, mapdef_ExportList& list )
{
	return GetDefaultBackend()->ExportPathEngineDataSelect( pRootFolder, list );
}

bool CNtlNaviRouter::UpdateToolData( void )
{
	return GetDefaultBackend()->UpdateToolData();
}


//////////////////////////////////////////////////////////////////////////
// Per world (by world id)
//////////////////////////////////////////////////////////////////////////

int CNtlNaviRouter::GetWorldVertexCount( unsigned int uiWorldID )
{
	return GetBackendForWorld( uiWorldID )->GetWorldVertexCount( uiWorldID );
}

bool CNtlNaviRouter::GetWorldVertexToBuffer( unsigned int uiWorldID, sNAVI_VERTEX* pBuffer )
{
	return GetBackendForWorld( uiWorldID )->GetWorldVertexToBuffer( uiWorldID, pBuffer );
}

bool CNtlNaviRouter::IsPropDataLoaded( unsigned int uiWorldID )
{
	return GetBackendForWorld( uiWorldID )->IsPropDataLoaded( uiWorldID );
}

bool CNtlNaviRouter::IsPathDataLoaded( unsigned int uiWorldID )
{
	return GetBackendForWorld( uiWorldID )->IsPathDataLoaded( uiWorldID );
}

NAVI_INST_HANDLE CNtlNaviRouter::CreateInstanceHandler( unsigned int uiWorldID )
{
	if ( m_bPlainPathEngine )
		return m_pPathEngine->CreateInstanceHandler( uiWorldID );	// no wrapper

	INtlNavi* pBackend = GetBackendForWorld( uiWorldID );
	NAVI_INST_HANDLE hInner = pBackend->CreateInstanceHandler( uiWorldID );
	if ( NULL == hInner )
		return NULL;

	sROUTED_HANDLE* pRouted = new sROUTED_HANDLE;
	pRouted->pBackend = pBackend;
	pRouted->hInner = hInner;
	pRouted->pShadow = NULL;
	pRouted->hShadowInner = NULL;
	pRouted->uiWorldID = uiWorldID;

	if ( GetActiveBackend( uiWorldID ) == eNAVI_BACKEND_SHADOW && m_pDetour && m_bDetourCreated )
	{
		pRouted->hShadowInner = m_pDetour->CreateInstanceHandler( uiWorldID );
		if ( pRouted->hShadowInner )
			pRouted->pShadow = m_pDetour;
	}
	return (NAVI_INST_HANDLE)pRouted;
}

void CNtlNaviRouter::DeleteInstanceHandler( NAVI_INST_HANDLE hHandle )
{
	if ( m_bPlainPathEngine || NULL == hHandle )
	{
		GetDefaultBackend()->DeleteInstanceHandler( hHandle );
		return;
	}

	sROUTED_HANDLE* pRouted = (sROUTED_HANDLE*)hHandle;
	pRouted->pBackend->DeleteInstanceHandler( pRouted->hInner );
	if ( pRouted->pShadow )
		pRouted->pShadow->DeleteInstanceHandler( pRouted->hShadowInner );
	delete pRouted;
}


//////////////////////////////////////////////////////////////////////////
// Shadow comparison
//////////////////////////////////////////////////////////////////////////

namespace
{
	const float SHADOW_HEIGHT_TOLERANCE = 0.5f;		// m
	const float SHADOW_POS_TOLERANCE = 1.0f;		// m (XZ)
	const float SHADOW_PATH_LENGTH_RATIO = 1.25f;

	inline float Dist2D( const sNAVI_POS& a, const sNAVI_POS& b )
	{
		float dx = a.x - b.x, dz = a.z - b.z;
		return sqrtf( dx * dx + dz * dz );
	}

	float PathLength( const vecdef_NaviPosList& v )
	{
		float f = 0.f;
		for ( size_t i = 1; i < v.size(); ++i )
			f += Dist2D( v[i - 1], v[i] );
		return f;
	}

	bool PathLengthsDiffer( const vecdef_NaviPosList& a, const vecdef_NaviPosList& b )
	{
		float la = PathLength( a ), lb = PathLength( b );
		float lo = la < lb ? la : lb, hi = la < lb ? lb : la;
		return hi > 2.f && hi > lo * SHADOW_PATH_LENGTH_RATIO;
	}
}

bool CNtlNaviRouter::ShadowSample( sROUTED_HANDLE* pRouted )
{
	if ( NULL == pRouted )
		return false;
	return ( m_uiShadowTick.fetch_add( 1 ) % m_uiShadowSampleRate ) == 0;
}

void CNtlNaviRouter::ShadowReport( sROUTED_HANDLE* pRouted, const char* pszFunc, const char* pszFormat, ... )
{
	unsigned int uiSamples = ++m_uiShadowSamples;
	bool bDiverged = pszFormat != NULL;
	if ( bDiverged )
		++m_uiShadowDiverged;

	if ( bDiverged )
	{
		char szBuf[768];
		va_list args;
		va_start( args, pszFormat );
		vsnprintf( szBuf, sizeof( szBuf ), pszFormat, args );
		va_end( args );
		szBuf[sizeof( szBuf ) - 1] = '\0';

		std::lock_guard<std::mutex> lock( m_mtxShadow );
		if ( NULL == m_pShadowLog && !m_strShadowLogPath.empty() )
			m_pShadowLog = NaviDtOpenFile( m_strShadowLogPath.c_str(), "a" );
		if ( m_pShadowLog )
		{
			fprintf( m_pShadowLog, "world=%u fn=%s %s\n", pRouted->uiWorldID, pszFunc, szBuf );
			fflush( m_pShadowLog );
		}
		else
			CNtlNaviLog::GetInstance()->Log( "[NAVI][SHADOW] world=%u fn=%s %s", pRouted->uiWorldID, pszFunc, szBuf );
	}

	if ( uiSamples % 10000 == 0 )
		ShadowSummary( "periodic" );
}

void CNtlNaviRouter::ShadowSummary( const char* pszWhy )
{
	unsigned int uiSamples = m_uiShadowSamples.load(), uiDiverged = m_uiShadowDiverged.load();
	CNtlNaviLog::GetInstance()->Log( "[NAVI][SHADOW] %s: %u compared, %u diverged (%.3f%%)", pszWhy, uiSamples, uiDiverged,
		uiSamples ? 100.0 * uiDiverged / uiSamples : 0.0 );
}


//////////////////////////////////////////////////////////////////////////
// Per instance handle: forwarded to the backend that created the handle
//////////////////////////////////////////////////////////////////////////

int CNtlNaviRouter::GetWorldVertexCount( NAVI_INST_HANDLE hHandle )
{
	return BackendOf( hHandle )->GetWorldVertexCount( InnerOf( hHandle ) );
}

bool CNtlNaviRouter::GetWorldVertexToBuffer( NAVI_INST_HANDLE hHandle, sNAVI_VERTEX* pBuffer )
{
	return BackendOf( hHandle )->GetWorldVertexToBuffer( InnerOf( hHandle ), pBuffer );
}

iMesh* CNtlNaviRouter::GetNearestMesh( NAVI_INST_HANDLE hHandle, sNAVI_POS& vPos )
{
	return BackendOf( hHandle )->GetNearestMesh( InnerOf( hHandle ), vPos );
}

bool CNtlNaviRouter::CanSupportAgent( NAVI_INST_HANDLE hHandle, float fAgentRadius )
{
	return BackendOf( hHandle )->CanSupportAgent( InnerOf( hHandle ), fAgentRadius );
}

unsigned int CNtlNaviRouter::GetTextAllIndex( NAVI_INST_HANDLE hHandle, float x, float z )
{
	return BackendOf( hHandle )->GetTextAllIndex( InnerOf( hHandle ), x, z );
}

unsigned int CNtlNaviRouter::GetZoneIndex( NAVI_INST_HANDLE hHandle, float x, float z )
{
	return BackendOf( hHandle )->GetZoneIndex( InnerOf( hHandle ), x, z );
}

unsigned int CNtlNaviRouter::GetAttribute( NAVI_INST_HANDLE hHandle, float x, float z )
{
	return BackendOf( hHandle )->GetAttribute( InnerOf( hHandle ), x, z );
}

bool CNtlNaviRouter::IsBasicAttributeSet( NAVI_INST_HANDLE hHandle, float x, float z, eDBO_WORLD_ATTR_BASIC eAttrBasic )
{
	return BackendOf( hHandle )->IsBasicAttributeSet( InnerOf( hHandle ), x, z, eAttrBasic );
}

float CNtlNaviRouter::GetHeight( NAVI_INST_HANDLE hHandle, float x, float y, float z )
{
	return BackendOf( hHandle )->GetHeight( InnerOf( hHandle ), x, y, z );
}

float CNtlNaviRouter::GetGuaranteedHeight( NAVI_INST_HANDLE hHandle, float x, float y, float z )
{
	float fResult = BackendOf( hHandle )->GetGuaranteedHeight( InnerOf( hHandle ), x, y, z );
	sROUTED_HANDLE* pShadow = ShadowOf( hHandle );
	if ( pShadow && ShadowSample( pShadow ) )
	{
		float fDt = pShadow->pShadow->GetGuaranteedHeight( pShadow->hShadowInner, x, y, z );
		bool bPe = fResult != NAVI_FLT_MAX, bDt = fDt != NAVI_FLT_MAX;
		if ( bPe != bDt || ( bPe && fabsf( fResult - fDt ) > SHADOW_HEIGHT_TOLERANCE ) )
			ShadowReport( pShadow, "GetGuaranteedHeight", "in=(%.2f,%.2f,%.2f) pe=%d/%.2f dt=%d/%.2f", x, y, z, bPe, bPe ? fResult : 0.f, bDt, bDt ? fDt : 0.f );
		else
			ShadowReport( pShadow, "GetGuaranteedHeight", NULL );
	}
	return fResult;
}

bool CNtlNaviRouter::FindNearestPos( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos )
{
	sNAVI_POS sIn = sSrcPos;
	bool bResult = BackendOf( hHandle )->FindNearestPos( InnerOf( hHandle ), fAgentRadius, sSrcPos );
	sROUTED_HANDLE* pShadow = ShadowOf( hHandle );
	if ( pShadow && ShadowSample( pShadow ) )
	{
		sNAVI_POS sDt = sIn;
		bool bDt = pShadow->pShadow->FindNearestPos( pShadow->hShadowInner, fAgentRadius, sDt );
		if ( bResult != bDt || ( bResult && ( Dist2D( sSrcPos, sDt ) > SHADOW_POS_TOLERANCE || fabsf( sSrcPos.y - sDt.y ) > SHADOW_HEIGHT_TOLERANCE ) ) )
			ShadowReport( pShadow, "FindNearestPos", "r=%.2f in=(%.2f,%.2f,%.2f) pe=%d/(%.2f,%.2f,%.2f) dt=%d/(%.2f,%.2f,%.2f)", fAgentRadius, sIn.x, sIn.y, sIn.z,
				bResult, sSrcPos.x, sSrcPos.y, sSrcPos.z, bDt, sDt.x, sDt.y, sDt.z );
		else
			ShadowReport( pShadow, "FindNearestPos", NULL );
	}
	return bResult;
}

eCOL_TEST_RESULT CNtlNaviRouter::CollisionTest( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, sNAVI_POS& sDestPos )
{
	return BackendOf( hHandle )->CollisionTest( InnerOf( hHandle ), fAgentRadius, sSrcPos, sDestPos );
}

eCOL_TEST_RESULT CNtlNaviRouter::CollisionTest( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, sNAVI_POS& sDestPos, int nHorizRange )
{
	return BackendOf( hHandle )->CollisionTest( InnerOf( hHandle ), fAgentRadius, sSrcPos, sDestPos, nHorizRange );
}

eCOL_TEST_RESULT CNtlNaviRouter::FirstCollisionTest( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, sNAVI_POS& sDestPos, sNAVI_POS& sFirstCollisionPos )
{
	return BackendOf( hHandle )->FirstCollisionTest( InnerOf( hHandle ), fAgentRadius, sSrcPos, sDestPos, sFirstCollisionPos );
}

bool CNtlNaviRouter::FindPath( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, sNAVI_POS& sDestPos, vecdef_NaviPosList& defNaviPosList )
{
	sNAVI_POS sSrcIn = sSrcPos, sDestIn = sDestPos;
	bool bResult = BackendOf( hHandle )->FindPath( InnerOf( hHandle ), fAgentRadius, sSrcPos, sDestPos, defNaviPosList );
	sROUTED_HANDLE* pShadow = ShadowOf( hHandle );
	if ( pShadow && ShadowSample( pShadow ) )
	{
		vecdef_NaviPosList vecDt;
		bool bDt = pShadow->pShadow->FindPath( pShadow->hShadowInner, fAgentRadius, sSrcIn, sDestIn, vecDt );
		if ( bResult != bDt || ( bResult && PathLengthsDiffer( defNaviPosList, vecDt ) ) )
			ShadowReport( pShadow, "FindPath", "r=%.2f src=(%.2f,%.2f,%.2f) dst=(%.2f,%.2f,%.2f) pe=%d/%u/%.1fm dt=%d/%u/%.1fm", fAgentRadius,
				sSrcIn.x, sSrcIn.y, sSrcIn.z, sDestIn.x, sDestIn.y, sDestIn.z,
				bResult, (unsigned int)defNaviPosList.size(), PathLength( defNaviPosList ), bDt, (unsigned int)vecDt.size(), PathLength( vecDt ) );
		else
			ShadowReport( pShadow, "FindPath", NULL );
	}
	return bResult;
}

bool CNtlNaviRouter::FindNearestPos( NAVI_INST_HANDLE hHandle, float fAgentRadius, sNAVI_POS& sSrcPos, int nHorizRange, int nClosestRange )
{
	sNAVI_POS sIn = sSrcPos;
	bool bResult = BackendOf( hHandle )->FindNearestPos( InnerOf( hHandle ), fAgentRadius, sSrcPos, nHorizRange, nClosestRange );
	sROUTED_HANDLE* pShadow = ShadowOf( hHandle );
	if ( pShadow && ShadowSample( pShadow ) )
	{
		sNAVI_POS sDt = sIn;
		bool bDt = pShadow->pShadow->FindNearestPos( pShadow->hShadowInner, fAgentRadius, sDt, nHorizRange, nClosestRange );
		if ( bResult != bDt || ( bResult && Dist2D( sSrcPos, sDt ) > SHADOW_POS_TOLERANCE ) )
			ShadowReport( pShadow, "FindNearestPos", "r=%.2f in=(%.2f,%.2f,%.2f) h=%d c=%d pe=%d/(%.2f,%.2f,%.2f) dt=%d/(%.2f,%.2f,%.2f)", fAgentRadius, sIn.x, sIn.y, sIn.z,
				nHorizRange, nClosestRange, bResult, sSrcPos.x, sSrcPos.y, sSrcPos.z, bDt, sDt.x, sDt.y, sDt.z );
		else
			ShadowReport( pShadow, "FindNearestPos", NULL );
	}
	return bResult;
}

bool CNtlNaviRouter::IsValidPos( NAVI_INST_HANDLE hHandle, sNAVI_POS& sSrcPos )
{
	sNAVI_POS sIn = sSrcPos;
	bool bResult = BackendOf( hHandle )->IsValidPos( InnerOf( hHandle ), sSrcPos );
	sROUTED_HANDLE* pShadow = ShadowOf( hHandle );
	if ( pShadow && ShadowSample( pShadow ) )
	{
		bool bDt = pShadow->pShadow->IsValidPos( pShadow->hShadowInner, sIn );
		if ( bResult != bDt )
			ShadowReport( pShadow, "IsValidPos", "in=(%.2f,%.2f,%.2f) pe=%d dt=%d", sIn.x, sIn.y, sIn.z, bResult, bDt );
		else
			ShadowReport( pShadow, "IsValidPos", NULL );
	}
	return bResult;
}
