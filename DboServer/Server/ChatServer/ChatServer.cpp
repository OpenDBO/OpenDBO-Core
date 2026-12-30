//-----------------------------------------------------------------------------------
//		Chat Server
//-----------------------------------------------------------------------------------

#include "stdafx.h"
#include "ChatServer.h"
#include "NtlSharedDef.h"
#include "TableContainerManager.h"
#include "mysql.h"
#include "Party.h"
#include "gt_opcodes.h"
#include "ut_opcodes.h"
#include "PacketEvent.h"
#include "DojoWar.h"
#include "HlsSlotMachine.h"
#include "NtlRandom.h"
#include "DatabaseEnv.h"


Database* db_char;
Database* db_acc;
Database* db_log;

CChatServer::CChatServer()
{
	m_pMasterServerSession = NULL;
}

CChatServer::~CChatServer()
{
}


int CChatServer::OnInitApp()
{
	NtlRandInit(time(NULL));

	m_pGameServerSession = NULL;

	m_nMaxSessionCount = m_config.nMaxConnection + m_config.ServerAcceptLimit + 1;

	NTL_PRINT(PRINT_APP, "Starting timed events");
	EventMgr* m_pEventMgr = new EventMgr;
	UNREFERENCED_PARAMETER(m_pEventMgr);

	NTL_PRINT(PRINT_APP, "Preparing packet handlers");
	CGT_Opcodes* cgt_opcodes = new CGT_Opcodes;
	UNREFERENCED_PARAMETER(cgt_opcodes);
	CUT_Opcodes* cUT_opcodes = new CUT_Opcodes;
	UNREFERENCED_PARAMETER(cUT_opcodes);

	NTL_PRINT(PRINT_APP, "Starting dojo war manager");
	CDojoWar* pDojoWarManager = new CDojoWar;
	UNREFERENCED_PARAMETER(pDojoWarManager);

	NTL_PRINT(PRINT_APP, "Starting packet queue");
	m_pPacketEvent = new CPacketEvent;

	NTL_PRINT(PRINT_APP, "Starting server list");
	CSubNeighborServerInfoManager* pservermanager = new CSubNeighborServerInfoManager;
	g_pServerInfoManager->Create(NTL_SERVER_TYPE_COMMUNITY);

	NTL_PRINT(PRINT_APP, "Starting session factory");
	m_pSessionFactory = new CGameSessionFactory;
	if( NULL == m_pSessionFactory )
	{
		return NTL_ERR_SYS_MEMORY_ALLOC_FAIL;
	}

	NTL_PRINT(PRINT_APP, "Loading main and localized tables");
	CTableContainerManager* tc_manager = new CTableContainerManager;
	if (tc_manager->CreateTableContainer(m_config.LoadTableFormat, (char*)m_config.TablePath.c_str()) == false)
	{
		NTL_PRINT(PRINT_ERROR, "Could not load the main tables");
		return NTL_FAIL;
	}

	NTL_PRINT(PRINT_APP, "Starting party manager");
	CPartyManager* partymgr = new CPartyManager;
	UNREFERENCED_PARAMETER(partymgr);

	NTL_PRINT(PRINT_APP, "Starting HLS slot machines");
	CHlsSlotMachine* pSlotMachine = new CHlsSlotMachine;
	UNREFERENCED_PARAMETER(pSlotMachine);

	NTL_PRINT(PRINT_APP, "Starting player manager");
	CPlayerManager* player_manager = new CPlayerManager;
	g_pPlayerManager->Init();


	return NTL_SUCCESS;
}

int CChatServer::OnAppStart()
{
	g_pServerInfoManager->StartEvents();

	return NTL_SUCCESS;
}

int CChatServer::OnCreate()
{
	//Create network
	int rc = NTL_SUCCESS;

	//Accept server connections
	rc = m_serverAcceptor.Create(m_config.strServerAcceptAddr.c_str(), m_config.wServerAcceptPort, 1, m_config.wServerAcceptPort, SESSION_SERVER_PASSIVE, m_config.ServerAcceptLimit, m_config.ServerAcceptLimit, m_config.ServerAcceptLimit, m_config.ServerAcceptLimit);
	if (NTL_SUCCESS != rc)
	{
		return rc;
	}
	rc = m_network.Associate(&m_serverAcceptor, true);
	if (NTL_SUCCESS != rc)
	{
		return rc;
	}

	//Accept client connections
	rc = m_clientAcceptor.Create(m_config.strClientAcceptAddr.c_str(), m_config.wClientAcceptPort, 1, m_config.wClientAcceptPort, SESSION_CLIENT, m_config.nMaxConnection, m_config.nMaxConnection, m_config.nMaxConnection, m_config.nMaxConnection);
	if (NTL_SUCCESS != rc)
	{
		return rc;
	}
	rc = m_network.Associate(&m_clientAcceptor, true);
	if (NTL_SUCCESS != rc)
	{
		return rc;
	}

	//Query server connector
	rc = m_serverQueryConnector.Create(m_config.strQueryServerIP.c_str(), m_config.wQueryServerPort, SESSION_SERVER_CON_QUERY_CHAT);
	if (NTL_SUCCESS != rc)
		return rc;
	rc = m_network.Associate(&m_serverQueryConnector, true);
	if (NTL_SUCCESS != rc)
		return rc;

	//connect to master server
	rc = m_MasterServerConnector.Create(m_config.strMasterServerIP.c_str(), m_config.wMasterServerPort, SESSION_SERVER_CON_CHAT_TO_MASTER);
	if (NTL_SUCCESS != rc)
	{
		return rc;
	}
	rc = m_network.Associate(&m_MasterServerConnector, true);
	if (NTL_SUCCESS != rc)
	{
		return rc;
	}

	return rc;
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
BOOL CChatServer::OnCommandInput(std::string& sCmd)
{
	if (sCmd == "help")
	{
		std::cout << "  playercount    show how many players are online" << std::endl;
	}
	else if (sCmd == "playercount")
	{
		NTL_PRINT(PRINT_APP, "Players online: %i", g_pPlayerManager->GetPlayerCount());
	}

	return TRUE;
}


void	CChatServer::Run()
{
	DWORD m_dwTickCount = 0;
	DWORD m_dwQueryTaskRun = GetTickCount();

	while (IsRunnable())
	{
		m_dwTickCount = GetTickCount();

		m_pPacketEvent->ProcessEventQueue();

		if (m_dwTickCount - m_dwQueryTaskRun >= 3) //execute every ~3ms
		{
			g_pServerInfoManager->TickProcess(m_dwTickCount - m_dwQueryTaskRun);

			g_pPlayerManager->TickProcess(m_dwTickCount - m_dwQueryTaskRun);

			GetCharDB.QueryTaskRun();
			GetLogDB.QueryTaskRun();

			m_dwQueryTaskRun = m_dwTickCount;
		}

		Wait(1);
	}
}

void CChatServer::PostClientPacketEvent(CPacketEventObj * pEvent)
{
	m_pPacketEvent->PostEvent(pEvent);
}


//-----------------------------------------------------------------------------------
//		ChatServerMain
//-----------------------------------------------------------------------------------
int main(int argc, _TCHAR* argv[])
{
	CChatServer app;
	CNtlFileStream traceFileStream;

	SYSTEMTIME ti;
	GetLocalTime(&ti);

	app.SetTitle("Chat Server", CLIENT_LVER, CLIENT_RVER);

	int rc = app.Create(argc, argv, ".\\config\\ChatServer.ini");
	if (NTL_SUCCESS != rc)
		return app.FailStart("The server could not start, check config\\ChatServer.ini", rc);


	char m_LogFile[256];
	sprintf(m_LogFile, ".\\logs\\chatserver\\chatlog%02u-%02u-%02u.txt", ti.wYear, ti.wMonth, ti.wDay);
	
	rc = traceFileStream.Create(m_LogFile);
	if (NTL_SUCCESS != rc)
		return app.FailStart("Could not open the log file", rc);

	app.m_log.AttachLogStream(traceFileStream.GetFilePtr());
	NtlSetPrintFlag(PRINT_APP | PRINT_SYSTEM);


	// CONNECT TO CHARACTER DATABASE
	db_char = Database::CreateDatabaseInterface(1);
	// Initialize it
	std::string charDbError = GetCharDB.Initialize(app.GetCharDatabaseHost(), app.GetCharDatabasePort(), app.GetCharDatabaseUser(),
		app.GetCharDatabasePassword(), app.GetCharDatabaseName(), 5);
	if (!charDbError.empty())
	{
		NTL_PRINT(PRINT_ERROR, "Character database initialization failed. Error: %s", charDbError.c_str());
		Sleep(5000);
		return 0;
	}

	// no account database: the chat server never reads or writes it, so it does not get a connection (least privilege)

	// CONNECT TO LOG DATABASE
	db_log = Database::CreateDatabaseInterface(1);
	// Initialize it
	std::string logDbError = GetLogDB.Initialize(app.GetLogDatabaseHost(), app.GetLogDatabasePort(), app.GetLogDatabaseUser(),
		app.GetLogDatabasePassword(), app.GetLogDatabaseName(), 5);
	if (!logDbError.empty())
	{
		NTL_PRINT(PRINT_ERROR, "Log database initialization failed. Error: %s", logDbError.c_str());
		Sleep(5000);
		return 0;
	}

	NTL_PRINT(PRINT_OK, "Connected to the databases");

	unsigned int mysqlthreadsafe = mysql_thread_safe();
	if (!mysqlthreadsafe)
		NTL_PRINT(PRINT_WARNING, "The MySQL library is not thread safe");

	Database::StartThread();


	app.Start();
	NTL_PRINT(PRINT_OK, "Chat server started");
	app.WaitCommandInput();
	app.WaitForTerminate();

	return 0;
}
