#include "stdafx.h"
#include "GameMain.h"
#include "GameData.h"
#include "GameServer.h"
#include "ServerNaviLog.h"
#include "NtlNavi.h"
#include "TableContainer.h"
#include "WorldTable.h"
#include <sstream>
#include <map>
#include <atomic>
#include <thread>
#include <random>
#include <chrono>

CGameMain::CGameMain()
{
	Init();
}

CGameMain::~CGameMain()
{
	Destroy();
}


bool CGameMain::Create(CGameData* pGameData)
{
	m_pNaviLog = new CServerNaviLog;
	if (!m_pNaviLog)
	{
		ERR_LOG(LOG_GENERAL, "new CNpcServerNaviLog failed.");
		return false;
	}

	if (!PrepareNavi(pGameData))
	{
		ERR_LOG(LOG_GENERAL, "PrepareNavi failed.");
		Destroy();
		return false;
	}

	NTL_PRINT(PRINT_APP, "Starting world manager");
	if (m_worldManager.Create(GetWorldFactory(), pGameData->GetTableContainer()->GetWorldTable(), pGameData->GetTableContainer()->GetWorldZoneTable()) != NTL_SUCCESS)
	{
		Destroy();
		return false;
	}

	//m_pSpawnLocaitonCache = new CSpawnLocationCache;
	//if (!m_pSpawnLocaitonCache)
	//{
	//	ERR_LOG(LOG_GENERAL, "NULL == pSpawnLocCache");
	//	Destroy();
	//	return false;
	//}

	return true;
}


void CGameMain::Destroy()
{
	//SAFE_DELETE(m_pSpawnLocaitonCache);
	m_objectManager.Destroy();
	m_worldManager.Destroy();
	DestroyNavi();
	SAFE_DELETE(m_pNaviLog);
}


bool CGameMain::PrepareWorldAndObject()
{
	if (m_objectManager.Create())
	{
		m_bIsActive = true;
		return true;
	}
	else
		ERR_LOG(LOG_GENERAL, "false == m_objectManager.Create");

	return false;
}


void CGameMain::TickProcess(DWORD dwTickDiff, float fMultiple, LARGE_INTEGER *rWorld, LARGE_INTEGER *rObject, LARGE_INTEGER *rSpawn)
{
	if (m_bIsActive)
	{
		m_worldManager.TickProcess(dwTickDiff, fMultiple);
		QueryPerformanceCounter(rWorld);
		m_objectManager.TickProcess(dwTickDiff, fMultiple);
		QueryPerformanceCounter(rObject);
	//	m_pSpawnLocaitonCache->TickProcess(dwTickDiff, fMultiple);
		QueryPerformanceCounter(rSpawn);
	}
	else
	{
		QueryPerformanceCounter(rWorld);
		QueryPerformanceCounter(rObject);
		QueryPerformanceCounter(rSpawn);
	}
}


void CGameMain::Init()
{
	m_bIsActive = false;
	m_pNaviLog = NULL;
	//m_pSpawnLocaitonCache = ((long long)0);
}


//-----------------------------------------------------------------------------------
// [Navigator] SelfTest=N: after loading, every world served by detour or shadow answers N random
// queries per thread on 4 threads, through GetNaviEngine() (the same router and adapter the game uses).
// Off by default; it only reads navigation data.
//-----------------------------------------------------------------------------------
static void RunNaviSelfTest(CGameData* pGameData, DWORD dwQueries)
{
	if (!pGameData || !pGameData->GetTableContainer() || !pGameData->GetTableContainer()->GetWorldTable())
		return;

	// one row per navi resource: its world rectangle
	std::map<unsigned int, std::pair<CNtlVector, CNtlVector> > mapWorlds;
	CWorldTable* pWorldTable = pGameData->GetTableContainer()->GetWorldTable();
	for (CTable::TABLEIT it = pWorldTable->Begin(); it != pWorldTable->End(); ++it)
	{
		sWORLD_TBLDAT* pWorld = (sWORLD_TBLDAT*)it->second;
		if (mapWorlds.find(pWorld->dwWorldResourceID) == mapWorlds.end())
			mapWorlds[pWorld->dwWorldResourceID] = std::make_pair(pWorld->vStart, pWorld->vEnd);
	}

	const unsigned int uiThreads = 4;
	unsigned int uiTested = 0;
	for (std::map<unsigned int, std::pair<CNtlVector, CNtlVector> >::iterator it = mapWorlds.begin(); it != mapWorlds.end(); ++it)
	{
		const unsigned int uiWorld = it->first;
		const eNAVI_BACKEND eBackend = NaviGetActiveBackend(uiWorld);
		if (eBackend != eNAVI_BACKEND_DETOUR && eBackend != eNAVI_BACKEND_SHADOW)
			continue;

		NAVI_INST_HANDLE hNavi = GetNaviEngine()->CreateInstanceHandler(uiWorld);
		if (!hNavi)
		{
			NTL_PRINT(PRINT_WARNING, "[Navigator] SelfTest world %u (%s): no instance handle", uiWorld, NaviBackendName(eBackend));
			continue;
		}

		const float ax = it->second.first.x, bx = it->second.second.x, az = it->second.first.z, bz = it->second.second.z;	// no std::min/max: windows.h macros
		const float fMinX = ax < bx ? ax : bx, fMaxX = ax < bx ? bx : ax;
		const float fMinZ = az < bz ? az : bz, fMaxZ = az < bz ? bz : az;
		const float fMidY = (it->second.first.y + it->second.second.y) * 0.5f;
		// smallest agent radius this world was baked/loaded for (radius classes differ per world)
		static const float s_afRadius[] = { 0.3f, 0.5f, 1.0f, 1.5f, 2.0f, 3.0f, 4.0f, 5.0f };
		float fRadius = 0.5f;
		for (size_t r = 0; r < sizeof(s_afRadius) / sizeof(s_afRadius[0]); ++r)
			if (GetNaviEngine()->CanSupportAgent(hNavi, s_afRadius[r])) { fRadius = s_afRadius[r]; break; }

		std::atomic<unsigned int> nNearest(0), nHeight(0), nValid(0), nNoCol(0), nCol(0), nPath(0), nNoPath(0), nPathNodes(0);
		std::atomic<unsigned long long> usNearest(0), usHeight(0), usCol(0), usPath(0);
		const std::chrono::steady_clock::time_point tStart = std::chrono::steady_clock::now();

		std::vector<std::thread> vecThreads;
		for (unsigned int t = 0; t < uiThreads; ++t)
		{
			vecThreads.push_back(std::thread([&, t]()
			{
				std::mt19937 rng(uiWorld * 131u + t);
				std::uniform_real_distribution<float> dx(fMinX, fMaxX), dz(fMinZ, fMaxZ);
				sNAVI_POS prev(0.f, 0.f, 0.f);
				bool bHavePrev = false;
				for (DWORD q = 0; q < dwQueries; ++q)
				{
					sNAVI_POS pos(dx(rng), fMidY, dz(rng));
					// ground under the random point first (wide vertical search), like a spawn would
					float fGroundY = GetNaviEngine()->GetGuaranteedHeight(hNavi, pos.x, pos.y, pos.z);
					if (fGroundY != NAVI_FLT_MAX)
						pos.y = fGroundY;
					std::chrono::steady_clock::time_point t0 = std::chrono::steady_clock::now();
					bool bNear = GetNaviEngine()->FindNearestPos(hNavi, fRadius, pos);
					std::chrono::steady_clock::time_point t1 = std::chrono::steady_clock::now();
					usNearest += (unsigned long long)std::chrono::duration_cast<std::chrono::microseconds>(t1 - t0).count();
					if (!bNear)
						continue;
					++nNearest;

					t0 = std::chrono::steady_clock::now();
					float fHeight = GetNaviEngine()->GetHeight(hNavi, pos.x, pos.y + 1.f, pos.z);
					t1 = std::chrono::steady_clock::now();
					usHeight += (unsigned long long)std::chrono::duration_cast<std::chrono::microseconds>(t1 - t0).count();
					if (fHeight != NAVI_FLT_MAX)
						++nHeight;
					if (GetNaviEngine()->IsValidPos(hNavi, pos))
						++nValid;

					if (bHavePrev)
					{
						t0 = std::chrono::steady_clock::now();
						eCOL_TEST_RESULT eCol = GetNaviEngine()->CollisionTest(hNavi, fRadius, prev, pos);
						t1 = std::chrono::steady_clock::now();
						usCol += (unsigned long long)std::chrono::duration_cast<std::chrono::microseconds>(t1 - t0).count();
						if (eCol == eCOL_TEST_RESULT_NO_COL) ++nNoCol;
						else if (eCol == eCOL_TEST_RESULT_COL) ++nCol;

						vecdef_NaviPosList listPath;
						t0 = std::chrono::steady_clock::now();
						bool bPath = GetNaviEngine()->FindPath(hNavi, fRadius, prev, pos, listPath);
						t1 = std::chrono::steady_clock::now();
						usPath += (unsigned long long)std::chrono::duration_cast<std::chrono::microseconds>(t1 - t0).count();
						if (bPath) { ++nPath; nPathNodes += (unsigned int)listPath.size(); }
						else ++nNoPath;
					}
					prev = pos;
					bHavePrev = true;
				}
			}));
		}
		for (size_t i = 0; i < vecThreads.size(); ++i)
			vecThreads[i].join();

		const long long msTotal = (long long)std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::steady_clock::now() - tStart).count();
		const unsigned int uiTried = dwQueries * uiThreads, uiNear = nNearest, uiPairs = nPath + nNoPath;
		NTL_PRINT(PRINT_APP, "[Navigator] SelfTest world %u (%s, radius %.1f %s): %u queries in %lld ms on %u threads; nearest %u/%u (%.1f us), height %u, valid %u, line no-col %u col %u (%.1f us), path %u/%u avg %.1f nodes (%.1f us)",
			uiWorld, NaviBackendName(eBackend), fRadius, GetNaviEngine()->CanSupportAgent(hNavi, fRadius) ? "ok" : "unsupported", uiTried, msTotal, uiThreads,
			uiNear, uiTried, uiTried ? (double)usNearest / uiTried : 0.0, (unsigned int)nHeight, (unsigned int)nValid,
			(unsigned int)nNoCol, (unsigned int)nCol, uiPairs ? (double)usCol / uiPairs : 0.0,
			(unsigned int)nPath, uiPairs, nPath ? (double)nPathNodes / nPath : 0.0, uiPairs ? (double)usPath / uiPairs : 0.0);

		GetNaviEngine()->DeleteInstanceHandler(hNavi);
		++uiTested;
	}
	NTL_PRINT(PRINT_OK, "[Navigator] SelfTest done: %u world(s) tested", uiTested);
}


bool CGameMain::PrepareNavi(CGameData* pGameData)
{
	CGameServer* app = (CGameServer*)g_pApp;
	if (m_pNaviLog)
	{
		NTL_PRINT(PRINT_APP, "Loading navigation data, this can take a while");

		// [Navigator] Backend / BackendOverride: which navigation engine serves each world.
		{
			eNAVI_BACKEND eDefault = eNAVI_BACKEND_PATHENGINE;
			if (!app->m_strNaviBackend.empty() && !NaviParseBackendName(app->m_strNaviBackend.c_str(), eDefault))
			{
				NTL_PRINT(PRINT_WARNING, "[Navigator] invalid Backend '%s' (pathengine|detour|shadow)", app->m_strNaviBackend.c_str());
				return false;
			}

			std::map<unsigned int, eNAVI_BACKEND> mapOverride;
			if (!app->m_strNaviBackendOverride.empty())
			{
				std::stringstream ss(app->m_strNaviBackendOverride);
				std::string item;
				while (std::getline(ss, item, ','))
				{
					size_t b = item.find_first_not_of(" \t"), e = item.find_last_not_of(" \t");
					if (b == std::string::npos) continue;
					item = item.substr(b, e - b + 1);
					size_t colon = item.find(':');
					char* endW = NULL;
					unsigned long world = colon == std::string::npos ? 0 : strtoul(item.substr(0, colon).c_str(), &endW, 10);
					eNAVI_BACKEND eWorld = eNAVI_BACKEND_PATHENGINE;
					if (colon == std::string::npos || colon == 0 || !endW || *endW || !NaviParseBackendName(item.substr(colon + 1).c_str(), eWorld))
					{
						NTL_PRINT(PRINT_WARNING, "[Navigator] invalid BackendOverride entry '%s' (world:pathengine|detour|shadow)", item.c_str());
						return false;
					}
					mapOverride[(unsigned int)world] = eWorld;
				}
			}

			NaviConfigureBackend(eDefault, mapOverride);
			NTL_PRINT(PRINT_APP, "[Navigator] Backend=%s, %u override(s)", NaviBackendName(eDefault), (unsigned int)mapOverride.size());

			// [Navigator] DetourDataPath / ShadowSampleRate / ShadowLogPath (only read by the detour and shadow backends)
			std::string strDetourPath = app->m_strNaviDetourDataPath;
			if (strDetourPath.empty())
			{
				strDetourPath = app->m_config.m_strNavDataPath.c_str();
				while (!strDetourPath.empty() && (strDetourPath[strDetourPath.size() - 1] == '\\' || strDetourPath[strDetourPath.size() - 1] == '/'))
					strDetourPath.erase(strDetourPath.size() - 1);
				size_t slash = strDetourPath.find_last_of("\\/");
				strDetourPath = (slash == std::string::npos ? std::string() : strDetourPath.substr(0, slash + 1)) + "path_navi_detour";
			}
			std::string strShadowLog = app->m_strNaviShadowLogPath.empty() ? std::string("./logs/navi_shadow.log") : app->m_strNaviShadowLogPath;
			NaviConfigureDetour(strDetourPath.c_str(), (unsigned int)app->m_dwNaviShadowSampleRate, strShadowLog.c_str());
			if (eDefault != eNAVI_BACKEND_PATHENGINE || !mapOverride.empty())
				NTL_PRINT(PRINT_APP, "[Navigator] DetourDataPath=%s ShadowSampleRate=%u ShadowLogPath=%s (pathengine %s, detour %s in this build)", strDetourPath.c_str(),
					(unsigned int)app->m_dwNaviShadowSampleRate, strShadowLog.c_str(), NaviIsPathEngineBuilt() ? "built" : "NOT built", NaviIsDetourBuilt() ? "built" : "NOT built");
		}

		if (GetNaviEngine()->Create(m_pNaviLog, app->m_config.m_strPathEngineDllName.c_str(), false))
		{
			std::vector<TBLIDX> vecWorldList;
			DWORD dwOldMemoryUsage = GetNaviEngine()->GetTotalMemory();

			DWORD dwLoadingTime = GetTickCount();

			BYTE ePathDataLoadFlag = ePATH_DATA_LOAD_FLAG_LOAD_ALL;

			if (app->m_config.m_bEnableNavigator == false)
				ePathDataLoadFlag = ePATH_DATA_LOAD_FLAG_LOAD_ONLY_PROPERTY;

			if (GetNaviEngine()->LoadPathEngineData(app->m_config.m_strNavDataPath.c_str(), vecWorldList, ePathDataLoadFlag))
			{
				DWORD dwLoadingEndTime = GetTickCount();

				NTL_PRINT(PRINT_APP, "Memory used for NaviEngine data.[%u bytes]", GetNaviEngine()->GetTotalMemory() - dwOldMemoryUsage);

				DWORD timeLength = dwLoadingEndTime - dwLoadingTime;

				sNTL_TIME_LENGTH pTimeLength;

				if (ConvertTimeLength(GetTickCount() - dwLoadingTime, &pTimeLength))
				{
					NTL_PRINT(PRINT_APP, "Time spent for NaviEngine data.[%u millisecs(%u days %u hours %u mins %u.%03u secs)]", pTimeLength.wMillisecs, pTimeLength.wDays, pTimeLength.byHours, pTimeLength.byMins, pTimeLength.bySecs);
				}

				if (app->m_dwNaviSelfTest > 0)
					RunNaviSelfTest(pGameData, app->m_dwNaviSelfTest);

				return true;
			}
			else
			{
				NTL_PRINT(PRINT_WARNING, "INtlNavi object failed to be initialized.(GetNaviEngine()->LoadPathEngineData()), app->m_config.m_strNavDataPath = %s", app->m_config.m_strNavDataPath.c_str());
			}
		}
		else
		{
			NTL_PRINT(PRINT_WARNING, "INtlNavi object failed to be initialized.(GetNaviEngine()->LoadPathEngineData()), app->m_config.m_strPathEngineDllName = %s", app->m_config.m_strPathEngineDllName.c_str());
		}
	}
	else
	{
		NTL_PRINT(PRINT_WARNING, "INtlNaviLog object is not prepared.(NULL == m_pNaviLog)");
	}

	return false;
}


void CGameMain::DestroyNavi()
{
	GetNaviEngine()->Delete();
}