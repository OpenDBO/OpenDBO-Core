//***********************************************************************************
//
//	File		:	ServerApp.cpp
//
//	Begin		:	2007-01-04
//
//	Copyright	:	ⓒ NTL-Inc Co., Ltd
//
//	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
//
//	Desc		:	
//
//***********************************************************************************

#include "stdafx.h"
#include "../../Shared/NtlPlatform/NtlWide.h"
#include "NtlServerApp.h"

#include "NtlSessionFactory.h"
#include "NtlServerLog.h"

#include "NtlString.h"
#include "NtlError.h"
#include "NtlMiniDump.h"

#include <iostream>
#include <stdlib.h>


#if defined(_WIN32)
namespace
{
	// a CRT function got a bad argument, such as wcscpy_s with an unterminated string from a client.
	// Returning from here makes that call fail with an error code instead of ending the whole server.
	void __cdecl OnInvalidParameter(const wchar_t* /*expression*/, const wchar_t* /*function*/, const wchar_t* /*file*/, unsigned int /*line*/, uintptr_t /*reserved*/)
	{
		ERR_LOG(LOG_SYSTEM, "CRT invalid parameter: the call was refused and returned an error");
	}
}
#endif


//-----------------------------------------------------------------------------------
//
//-----------------------------------------------------------------------------------
CNtlMiniDump					s_miniDump;	// 프로그램 예외발생시의 메모리 덤프 오브젝트
//-----------------------------------------------------------------------------------


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CNtlServerApp::CNtlServerApp()
{
	Init();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CNtlServerApp::~CNtlServerApp()
{
	Destroy();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlServerApp::Init()
{
	m_pSessionFactory = NULL;
	m_pServerLog = NULL;
	m_nMaxSessionCount = 0;
	m_pAppThread = NULL;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlServerApp::Destroy()
{
	m_network.Destroy();
	Terminate();

	SAFE_DELETE( m_pSessionFactory );
	SAFE_DELETE( m_pServerLog );
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlServerApp::Create(int argc, _TCHAR* argv[], const char * lpszConfigFile /* = NULL */)
{
	int rc = 0;

#if defined(_WIN32)
	_set_invalid_parameter_handler(OnInvalidParameter);
#endif

	SetConfigFileName(argv[0], lpszConfigFile);

	rc = OnConfiguration( m_strConfigFile.c_str() );
	if( NTL_SUCCESS !=  rc )
	{
		return rc;
	}

	rc = OnCommandArgument( argc, argv );
	if( NTL_SUCCESS != rc )
	{
		return rc;
	}

	rc = OnInitApp();
	if( NTL_SUCCESS != rc )
	{
		return rc;
	}

	rc = CNtlServerApp::OnCreate();
	if( NTL_SUCCESS != rc )
	{
		return rc;
	}
	rc = OnCreate();
	if( NTL_SUCCESS != rc )
	{
		return rc;
	}


	return NTL_SUCCESS;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int	CNtlServerApp::OnInitApp()
{
	return NTL_SUCCESS;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int	CNtlServerApp::OnCreate()
{
	/*int rc = m_performance.Create();
	if( NTL_SUCCESS != rc )
	{
		return rc;
	}*/

	int rc = m_network.Create(m_pSessionFactory, m_strEncryptionKeyFileDirectory.c_str(), m_nMaxSessionCount);
	if( NTL_SUCCESS != rc )
	{
		return rc;
	}


	return NTL_SUCCESS;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlServerApp::OnCommandArgument(int argc, _TCHAR* argv[])
{
	UNREFERENCED_PARAMETER( argc );
	UNREFERENCED_PARAMETER( argv );

	return NTL_SUCCESS;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlServerApp::OnConfiguration(const char * lpszConfigFile)
{
	UNREFERENCED_PARAMETER( lpszConfigFile );

	return NTL_SUCCESS;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlServerApp::OnAppStart()
{
	return NTL_SUCCESS;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlServerApp::OnRun()
{
	while( IsRunnable() )
	{
		NTL_PRINT(PRINT_SYSTEM, "Run");
	}
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
BOOL CNtlServerApp::OnCommandInput(std::string& sCmd)
{
	if (sCmd == "exit" || sCmd == "quit")
		return FALSE;
	else if (sCmd == "help")
	{
		std::cout << "  help          show the commands\n";
		std::cout << "  quit, exit    stop this server" << std::endl;
	}

	return TRUE;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlServerApp::Start(bool bAutoDelete /* = false */)
{
	if (NULL == m_pSessionFactory)
	{
		NTL_LOG_ASSERT("NULL == m_pSessionFactory");
	}

	m_pAppThread = tThreadFactory::Instance().CreateThread( this, "NtlSfxAppThread", bAutoDelete );
	m_pAppThread->Start();

	OnAppStart();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlServerApp::Stop()
{
	tThreadFactory::Instance().CloseAll();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlServerApp::WaitForTerminate()
{
	GetThread()->Join();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlServerApp::SetConfigFileName(const char * lpszAppName, const char * lpszFileName)
{
	if( lpszFileName )
	{
		m_strConfigFile = lpszFileName;
	}
	else
	{
		std::string::size_type pos;

		m_strConfigFile = lpszAppName;

		pos = m_strConfigFile.rfind(".");
		// Linux executables have no extension: strip only a dot inside the file name
		const std::string::size_type sep = m_strConfigFile.find_last_of("\\/");
		if( pos != std::string::npos && ( sep == std::string::npos || pos > sep ) )
			m_strConfigFile.erase(pos);

		m_strConfigFile += ".ini";
	}
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlServerApp::WaitCommandInput()
{
	std::string str;

	do
	{
		if (!IsRunnable())
			break;

		NtlShowPrompt(true);
		std::cin >> str;
		NtlShowPrompt(false);

	} while (OnCommandInput(str));

	Stop();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlServerApp::SetTitle(const char * lpszServerName, int nMajorVersion, int nMinorVersion)
{
	CNtlString strTitle;
	strTitle.Format("OpenDBO %s - v%d.%d", lpszServerName, nMajorVersion, nMinorVersion);

	SetConsoleTitle(strTitle.c_str());
	NTL_PRINT(PRINT_TITLE, "%s", strTitle.c_str());
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlServerApp::FailStart(const char * lpszReason, int rc)
{
	NTL_PRINT(PRINT_ERROR, "%s: %s (%d)", lpszReason, NtlGetErrorMessage(rc), rc);
	Sleep(5000);
	return rc;
}
