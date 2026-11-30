// LegacyToolShim.cpp
//
// Source replacement for the prebuilt x86 debug libraries ToolD.lib (CLogMessageManager) and
// WorldMonitorD.lib (CWorldMonitor) that the editor used to link. They shipped without sources and cannot be
// linked into an x64 build, so the parts the editor really uses are rebuilt here from the headers.
//
// The log message queue (CBaseQueue) of the old library is not reproduced: messages are written straight to the file.

#include "stdafx.h"

#include <stdio.h>
#include <string.h>

#include "CLogMessageManager.h"
#include "WorldMonitor.h"

//-----------------------------------------------------------------------------
// CLogMessageManager
//-----------------------------------------------------------------------------

CLogMessageManager * CLogMessageManager::m_lpcGlobalLogMessageManager = NULL;
CLogMessageManager * CLogMessageManager::m_lpcGlobalTraceMessageManager = NULL;
CLogMessageManager * CLogMessageManager::m_lpcGlobalErrorMessageManager = NULL;

TCHAR CLogMessageManager::m_atGlobalLogFilePath[MAX_PATH_LENGTH] = LMM_FILEPATH_GLOBAL_LOG;
TCHAR CLogMessageManager::m_atGlobalTraceFilePath[MAX_PATH_LENGTH] = LMM_FILEPATH_GLOBAL_TRACE;
TCHAR CLogMessageManager::m_atGlobalErrorFilePath[MAX_PATH_LENGTH] = LMM_FILEPATH_GLOBAL_ERROR;

DWORD CLogMessageManager::m_dwGlobalLogMaxLineLength = LMM_GLOBAL_LOG_BUFFER_MAX;
DWORD CLogMessageManager::m_dwGlobalTraceMaxLineLength = LMM_GLOBAL_LOG_BUFFER_MAX;
DWORD CLogMessageManager::m_dwGlobalErrorMaxLineLength = LMM_GLOBAL_LOG_BUFFER_MAX;

bool CLogMessageManager::m_bStopAllLogMessage = false;

TCHAR CLogMessageManager::TAB_FORMAT[FORMAT_SIZE_MAX] = "\t";
TCHAR CLogMessageManager::LINE_FEED_FORMAT[FORMAT_SIZE_MAX] = "\r\n";
TCHAR CLogMessageManager::DATE_STAMP_FORMAT[FORMAT_SIZE_MAX] = "[%04d-%02d-%02d] ";
TCHAR CLogMessageManager::TIME_STAMP_FORMAT[FORMAT_SIZE_MAX] = "[%02d:%02d:%02d] ";

const TCHAR CLogMessageManager::FILEPATH_DEFAULT[MAX_PATH_LENGTH] = LMM_FILEPATH_DEFAULT;

const WORD CLogMessageManager::PRIORITY_CRITICAL = LMM_PRIORITY_CRITICAL;
const WORD CLogMessageManager::PRIORITY_ERROR = LMM_PRIORITY_ERROR;
const WORD CLogMessageManager::PRIORITY_WARNING = LMM_PRIORITY_WARNING;
const WORD CLogMessageManager::PRIORITY_IMPORTANT = LMM_PRIORITY_IMPORTANT;
const WORD CLogMessageManager::PRIORITY_COMMON = LMM_PRIORITY_COMMON;
const WORD CLogMessageManager::PRIORITY_DEFAULT = LMM_PRIORITY_DEFAULT;

const WORD CLogMessageManager::FILTER_MAX = LMM_FILTER_MAX;
const WORD CLogMessageManager::FILTER_MIN = LMM_FILTER_MIN;
const WORD CLogMessageManager::FILTER_DEFAULT = LMM_FILTER_DEFAULT;

const DWORD CLogMessageManager::QUEUESIZE_INITIAL = LMM_QUEUESIZE_INITIAL;

const WORD CLogMessageManager::STATE_INVALID = LMM_STATE_INVALID;
const WORD CLogMessageManager::STATE_BUSY = LMM_STATE_BUSY;
const WORD CLogMessageManager::STATE_IDLE = LMM_STATE_IDLE;

CLogMessageManager::CLogMessageManager( void )
{
	Initialize();
}

CLogMessageManager::~CLogMessageManager( void )
{
	Destroy();
}

void CLogMessageManager::Initialize( void )
{
	m_bIsValid = false;
	m_nState = STATE_INVALID;
	m_atFilePath[0] = '\0';
	m_wFilter = FILTER_DEFAULT;
	m_hLogFile = INVALID_HANDLE_VALUE;
	m_atLastLogMessage[0] = '\0';
	m_bUseMessageQueue = false;
	m_pcLogMessageQueue = NULL;
}

bool CLogMessageManager::Create( const TCHAR * lptFilePath, WORD wFilter, bool bUseMessageQueue )
{
	Destroy();

	const TCHAR * ptPath = ( lptFilePath != NULL && lptFilePath[0] != '\0' ) ? lptFilePath : FILEPATH_DEFAULT;
	strncpy_s( m_atFilePath, MAX_PATH_LENGTH, ptPath, _TRUNCATE );

	m_hLogFile = CreateFileSafe( m_atFilePath, false );
	if( m_hLogFile == INVALID_HANDLE_VALUE )
		return false;

	m_wFilter = wFilter;
	m_bUseMessageQueue = false;		// no queue, see the file header
	m_bIsValid = true;
	m_nState = STATE_IDLE;
	return true;
}

bool CLogMessageManager::Destroy( void )
{
	if( m_hLogFile != INVALID_HANDLE_VALUE )
	{
		CloseHandle( m_hLogFile );
		m_hLogFile = INVALID_HANDLE_VALUE;
	}
	Initialize();
	return true;
}

HANDLE CLogMessageManager::CreateFileSafe( LPCTSTR lpctstrFileName, bool bForRead )
{
	if( bForRead )
		return CreateFile( lpctstrFileName, GENERIC_READ, FILE_SHARE_READ, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL );

	return CreateFile( lpctstrFileName, GENERIC_WRITE, FILE_SHARE_READ, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL );
}

bool CLogMessageManager::SendLogMessage( TCHAR * lptLogMessage, WORD wPriority )
{
	if( m_bStopAllLogMessage || !m_bIsValid || lptLogMessage == NULL )
		return false;

	if( wPriority < m_wFilter )
		return false;

	DWORD dwWritten = 0;
	DWORD dwLength = (DWORD)strlen( lptLogMessage );
	if( !WriteFile( m_hLogFile, lptLogMessage, dwLength, &dwWritten, NULL ) )
		return false;
	WriteFile( m_hLogFile, LINE_FEED_FORMAT, (DWORD)strlen( LINE_FEED_FORMAT ), &dwWritten, NULL );
	return true;
}

bool CLogMessageManager::SetLastLogMessage( TCHAR * lptLogMessage, WORD wFilter, bool bWriteToFile )
{
	if( lptLogMessage == NULL )
		return false;

	strncpy_s( m_atLastLogMessage, MESSAGESIZE_MAX, lptLogMessage, _TRUNCATE );
	return bWriteToFile ? SendLogMessage( m_atLastLogMessage, wFilter ) : true;
}

bool CLogMessageManager::GetLastLogMessage( TCHAR * lptLogMessage )
{
	if( lptLogMessage == NULL )
		return false;

	strcpy_s( lptLogMessage, MESSAGESIZE_MAX, m_atLastLogMessage );
	return true;
}

bool CLogMessageManager::SetLastLogMessageWithTime( TCHAR * lptLogMessage, WORD wFilter, bool bWriteToFile )
{
	if( lptLogMessage == NULL )
		return false;

	TCHAR atMessage[MESSAGESIZE_MAX];
	SYSTEMTIME sTime;
	GetLocalTime( &sTime );
	MakeTimeStamp( atMessage, &sTime );
	strncat_s( atMessage, MESSAGESIZE_MAX, lptLogMessage, _TRUNCATE );
	return SetLastLogMessage( atMessage, wFilter, bWriteToFile );
}

bool CLogMessageManager::SetLastLogMessageWithTab( TCHAR * lptLogMessage, UINT nTabLevel, WORD wFilter, bool bWriteToFile )
{
	if( lptLogMessage == NULL )
		return false;

	TCHAR atMessage[MESSAGESIZE_MAX];
	atMessage[0] = '\0';
	for( UINT i = 0; i < nTabLevel && strlen( atMessage ) + strlen( TAB_FORMAT ) < MESSAGESIZE_MAX; ++i )
		strcat_s( atMessage, MESSAGESIZE_MAX, TAB_FORMAT );
	strncat_s( atMessage, MESSAGESIZE_MAX, lptLogMessage, _TRUNCATE );
	return SetLastLogMessage( atMessage, wFilter, bWriteToFile );
}

bool CLogMessageManager::SetLastLogMessageWithLine( TCHAR * lptLogMessage, UINT nLineLevel, WORD wFilter, bool bWriteToFile )
{
	if( lptLogMessage == NULL )
		return false;

	bool bResult = SetLastLogMessage( lptLogMessage, wFilter, bWriteToFile );
	for( UINT i = 0; bWriteToFile && i < nLineLevel && m_bIsValid; ++i )
	{
		DWORD dwWritten = 0;
		WriteFile( m_hLogFile, LINE_FEED_FORMAT, (DWORD)strlen( LINE_FEED_FORMAT ), &dwWritten, NULL );
	}
	return bResult;
}

UINT CLogMessageManager::Refresh( bool bWriteToFile )
{
	// nothing is queued
	return 0;
}

WORD CLogMessageManager::SetFilter( WORD wNewFilter )
{
	WORD wOld = m_wFilter;
	m_wFilter = wNewFilter;
	return wOld;
}

void CLogMessageManager::SetTab( TCHAR * lptTab )
{
	if( lptTab != NULL )
		strncpy_s( TAB_FORMAT, FORMAT_SIZE_MAX, lptTab, _TRUNCATE );
}

void CLogMessageManager::MakeDateStamp( TCHAR * lptString, SYSTEMTIME * lpsTime )
{
	sprintf_s( lptString, FORMAT_SIZE_MAX, DATE_STAMP_FORMAT, lpsTime->wYear, lpsTime->wMonth, lpsTime->wDay );
}

void CLogMessageManager::MakeTimeStamp( TCHAR * lptString, SYSTEMTIME * lpsTime )
{
	sprintf_s( lptString, FORMAT_SIZE_MAX, TIME_STAMP_FORMAT, lpsTime->wHour, lpsTime->wMinute, lpsTime->wSecond );
}

void CLogMessageManager::AppendDateStamp( TCHAR * lptString, SYSTEMTIME * lpsTime )
{
	TCHAR atStamp[FORMAT_SIZE_MAX];
	MakeDateStamp( atStamp, lpsTime );
	strcat_s( lptString, MESSAGESIZE_MAX, atStamp );
}

void CLogMessageManager::AppendTimeStamp( TCHAR * lptString, SYSTEMTIME * lpsTime )
{
	TCHAR atStamp[FORMAT_SIZE_MAX];
	MakeTimeStamp( atStamp, lpsTime );
	strcat_s( lptString, MESSAGESIZE_MAX, atStamp );
}

// global managers: one file each, created on first use

#define LMM_DEFINE_GLOBAL( Name, Manager, Path, MaxLen )												\
CLogMessageManager * CLogMessageManager::CreateGlobal##Name##MessageManager( TCHAR * lptFilePath, WORD wFilter )	\
{																											\
	if( Manager == NULL )																					\
	{																										\
		Manager = new CLogMessageManager;																	\
		if( lptFilePath != NULL )																			\
			strncpy_s( Path, MAX_PATH_LENGTH, lptFilePath, _TRUNCATE );										\
		if( !Manager->Create( Path, wFilter ) )																\
		{																									\
			delete Manager;																					\
			Manager = NULL;																					\
		}																									\
	}																										\
	return Manager;																							\
}																											\
void CLogMessageManager::DestroyGlobal##Name##MessageManager( void )										\
{																											\
	delete Manager;																							\
	Manager = NULL;																							\
}																											\
void CLogMessageManager::SetGlobal##Name##FilePath( TCHAR * lptFilePath )									\
{																											\
	if( lptFilePath != NULL )																				\
		strncpy_s( Path, MAX_PATH_LENGTH, lptFilePath, _TRUNCATE );											\
}																											\
void CLogMessageManager::SetGlobal##Name##MaxLineLength( DWORD dwLineLength )								\
{																											\
	MaxLen = dwLineLength;																					\
}

LMM_DEFINE_GLOBAL( Log, m_lpcGlobalLogMessageManager, m_atGlobalLogFilePath, m_dwGlobalLogMaxLineLength )
LMM_DEFINE_GLOBAL( Trace, m_lpcGlobalTraceMessageManager, m_atGlobalTraceFilePath, m_dwGlobalTraceMaxLineLength )
LMM_DEFINE_GLOBAL( Error, m_lpcGlobalErrorMessageManager, m_atGlobalErrorFilePath, m_dwGlobalErrorMaxLineLength )

void CLogMessageManager::GlobalLog( TCHAR * lptLogMessage )
{
	if( CreateGlobalLogMessageManager() != NULL )
		m_lpcGlobalLogMessageManager->SetLastLogMessageWithTime( lptLogMessage, PRIORITY_DEFAULT );
}

void CLogMessageManager::GlobalError( TCHAR * lptErrorMessage )
{
	if( CreateGlobalErrorMessageManager() != NULL )
		m_lpcGlobalErrorMessageManager->SetLastLogMessageWithTime( lptErrorMessage, PRIORITY_ERROR );
}

void CLogMessageManager::GlobalTrace( TCHAR * lptFile, int nLine )
{
	if( CreateGlobalTraceMessageManager() == NULL )
		return;

	TCHAR atMessage[MESSAGESIZE_MAX];
	sprintf_s( atMessage, MESSAGESIZE_MAX, "%s, Line %d", lptFile ? lptFile : "", nLine );
	m_lpcGlobalTraceMessageManager->SetLastLogMessageWithTime( atMessage, PRIORITY_DEFAULT );
}

//-----------------------------------------------------------------------------
// CWorldMonitor
//-----------------------------------------------------------------------------
// The old library analysed an atomic into a monitor report. The report is a debugging aid only, so the monitor
// just writes the basic counts of the object it is given.

namespace
{
	class CBasicWorldMonitor : public CWorldMonitor
	{
	public:
		CBasicWorldMonitor( void ) : m_pcLog( NULL ), m_bOwnLog( false ) {}
		virtual ~CBasicWorldMonitor( void )
		{
			if( m_bOwnLog )
				delete m_pcLog;
		}

		bool Open( const TCHAR * ptName )
		{
			m_pcLog = new CLogMessageManager;
			m_bOwnLog = true;
			if( ptName == NULL || !m_pcLog->Create( ptName ) )
			{
				delete m_pcLog;
				m_pcLog = NULL;
				m_bOwnLog = false;
				return false;
			}
			return true;
		}

		void Attach( CLogMessageManager * pcLog ) { m_pcLog = pcLog; m_bOwnLog = false; }

		virtual bool AnalysisInstance( void * pInstance ) { return pInstance != NULL; }
		virtual bool AnalysisSector( void * pSector ) { return pSector != NULL; }

		virtual bool AnalysisObject( void * pObject )
		{
			if( pObject == NULL || m_pcLog == NULL )
				return false;

			RpAtomic * pAtomic = static_cast<RpAtomic *>( pObject );
			RpGeometry * pGeometry = RpAtomicGetGeometry( pAtomic );
			TCHAR atMessage[CLogMessageManager::MESSAGESIZE_MAX];
			if( pGeometry != NULL )
				sprintf_s( atMessage, sizeof( atMessage ), "Atomic: %d vertices, %d triangles, %d morph targets, %d materials",
					RpGeometryGetNumVertices( pGeometry ), RpGeometryGetNumTriangles( pGeometry ),
					RpGeometryGetNumMorphTargets( pGeometry ), RpGeometryGetNumMaterials( pGeometry ) );
			else
				sprintf_s( atMessage, sizeof( atMessage ), "Atomic: no geometry" );
			return m_pcLog->SetLastLogMessage( atMessage );
		}

	private:
		CLogMessageManager * m_pcLog;
		bool m_bOwnLog;
	};

	CBasicWorldMonitor * s_pcWorldMonitor = NULL;
}

CWorldMonitor::CWorldMonitor( const CWorldMonitor & ) {}

const CWorldMonitor & CWorldMonitor::operator=( const CWorldMonitor & rcMonitor ) { return rcMonitor; }

bool CWorldMonitor::CreateInstance( const TCHAR * ptMonitorName )
{
	DestroyInstance();
	CBasicWorldMonitor * pcMonitor = new CBasicWorldMonitor;
	if( !pcMonitor->Open( ptMonitorName ) )
	{
		delete pcMonitor;
		return false;
	}
	s_pcWorldMonitor = pcMonitor;
	return true;
}

bool CWorldMonitor::CreateInstance( CLogMessageManager * pcMonitor )
{
	DestroyInstance();
	if( pcMonitor == NULL )
		return false;
	s_pcWorldMonitor = new CBasicWorldMonitor;
	s_pcWorldMonitor->Attach( pcMonitor );
	return true;
}

void CWorldMonitor::DestroyInstance( void )
{
	delete s_pcWorldMonitor;
	s_pcWorldMonitor = NULL;
}

CWorldMonitor * CWorldMonitor::GetInstance( void )
{
	return s_pcWorldMonitor;
}

RwInt32 GetLinkCountFromLinkedList( RwLinkList * pLinkedList )
{
	RwInt32 iCount = 0;
	if( pLinkedList == NULL )
		return 0;
	for( RwLLLink * pLink = rwLinkListGetFirstLLLink( pLinkedList ); pLink != rwLinkListGetTerminator( pLinkedList ); pLink = rwLLLinkGetNext( pLink ) )
		++iCount;
	return iCount;
}

RwLLLink * GetLinkFromLinkedList( RwLinkList * pLinkedList, RwInt32 iIndex )
{
	if( pLinkedList == NULL )
		return NULL;
	RwInt32 iCurrent = 0;
	for( RwLLLink * pLink = rwLinkListGetFirstLLLink( pLinkedList ); pLink != rwLinkListGetTerminator( pLinkedList ); pLink = rwLLLinkGetNext( pLink ), ++iCurrent )
	{
		if( iCurrent == iIndex )
			return pLink;
	}
	return NULL;
}

RpClump * GetClumpFromLink( RwLLLink * pLink )
{
	return pLink ? rwLLLinkGetData( pLink, RpClump, inWorldLink ) : NULL;
}

RpAtomic * GetAtomicFromLinkByTie( RwLLLink * pLink )
{
	return pLink ? rwLLLinkGetData( pLink, RpTie, lAtomicInWorldSector )->apAtom : NULL;
}

RpLight * GetLightFromLink( RwLLLink * pLink )
{
	return pLink ? rwLLLinkGetData( pLink, RpLight, inWorld ) : NULL;
}

RpLight * GetLightFromLinkByTie( RwLLLink * pLink )
{
	return pLink ? rwLLLinkGetData( pLink, RpLightTie, lightInWorldSector )->light : NULL;
}

RpLight * GetLightFromLinkByExt( RwLLLink * pLink )
{
	return pLink ? rwLLLinkGetData( pLink, RpLight, inWorld ) : NULL;
}

RwCamera * GetCameraFromLinkByExt( RwLLLink * pLink )
{
	return NULL;	// the camera link member is private to the RenderWare camera
}

DWORD GetElapsedTickCount( void )
{
	static DWORD s_dwLast = GetTickCount();
	DWORD dwNow = GetTickCount();
	DWORD dwElapsed = dwNow - s_dwLast;
	s_dwLast = dwNow;
	return dwElapsed;
}
