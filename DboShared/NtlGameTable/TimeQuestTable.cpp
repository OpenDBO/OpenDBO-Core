//***********************************************************************************
//
//	File		:	TimeQuestTable.cpp
//
//	Begin		:	2007-06-01
//
//	Copyright	:	ⓒ NTL-Inc Co., Ltd
//
//	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
//
//	Desc		:	
//
//***********************************************************************************

#include "stdafx.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include "TimeQuestTable.h"

#include "NtlDebug.h"
#include "NtlSerializer.h"


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
const WCHAR* CTimeQuestTable::m_pwszSheetList[] =
{
	NTL_W("Table_Data_KOR"),
	NULL
};


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CTimeQuestTable::CTimeQuestTable( void )
{
	Init();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CTimeQuestTable::~CTimeQuestTable( void )
{
	Destroy();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CTimeQuestTable::Init( void )
{
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CTimeQuestTable::Create(DWORD dwCodePage)
{
	return CTable::Create(dwCodePage);
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CTimeQuestTable::Destroy( void )
{
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void* CTimeQuestTable::AllocNewTable( const WCHAR* pwszSheetName, DWORD dwCodePage )
{
	if ( 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ) )
	{
		sTIMEQUEST_TBLDAT* pNewObj = new sTIMEQUEST_TBLDAT;
		if ( NULL == pNewObj )
		{
			return NULL;
		}

		CPINFO cpInfo;
		if ( !GetCPInfo( dwCodePage, &cpInfo ) )
		{
			delete pNewObj;
			return NULL;
		}

		m_dwCodePage = dwCodePage;
		return pNewObj;
	}

	return NULL;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CTimeQuestTable::DeallocNewTable( void* pvTable, const WCHAR* pwszSheetName )
{
	if ( 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ) )
	{
		sTIMEQUEST_TBLDAT* pObj = (sTIMEQUEST_TBLDAT*)pvTable;
		if ( IsBadReadPtr( pObj, sizeof(*pObj) ) ) return false;

		delete pObj;

		return true;
	}

	return false;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CTimeQuestTable::AddTable(void * pvTable, bool bReload, bool bUpdate)
{
	UNREFERENCED_PARAMETER(bReload);
	UNREFERENCED_PARAMETER(bUpdate);

	sTIMEQUEST_TBLDAT * pTbldat = (sTIMEQUEST_TBLDAT*)pvTable;

	if ( false == m_mapTableList.insert( std::pair<TBLIDX, sTBLDAT*>(pTbldat->tblidx, pTbldat) ).second )
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat->tblidx );
		_ASSERTE( 0 );
		return false;
	}


	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CTimeQuestTable::SetTableData( void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData )
{
	static char szTemp[1024] = { 0x00, };

	if ( 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ) )
	{
		sTIMEQUEST_TBLDAT * pTbldat = (sTIMEQUEST_TBLDAT*) pvTable;

		if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Tblidx") ) )
		{
			pTbldat->tblidx = READ_TBLIDX( bstrData );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Type")))
		{
			pTbldat->byTimeQuestType = READ_BYTE( bstrData, pstrDataName->c_str() );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Difficultyflag") ) )
		{
			pTbldat->byDifficultyFlag = (BYTE) READ_BITFLAG( bstrData );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("StartTime") ) )
		{
			pTbldat->dwStartTime = READ_DWORD( bstrData );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Note")))
		{
			// 기획 전용 필드
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("Name_"), wcslen(NTL_W("Name_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Name_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->nameTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Name_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->nameTblidx = READ_TBLIDX( bstrData );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("QuestStringTblidx_"), wcslen(NTL_W("QuestStringTblidx_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("QuestStringTblidx_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->questStringTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("QuestStringTblidx_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->questStringTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("QuestStringTblidx_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->questStringTblidx = READ_TBLIDX( bstrData );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("WorldTblidx_"), wcslen(NTL_W("WorldTblidx_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("WorldTblidx_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->worldTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("WorldTblidx_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->worldTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("WorldTblidx_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->worldTblidx = READ_TBLIDX( bstrData );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("ScriptTblidx_"), wcslen(NTL_W("ScriptTblidx_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("ScriptTblidx_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->scriptTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("ScriptTblidx_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->scriptTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("ScriptTblidx_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->scriptTblidx = READ_TBLIDX( bstrData );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("LimitTime_"), wcslen(NTL_W("LimitTime_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("LimitTime_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->dwLimitTime = READ_DWORD( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("LimitTime_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->dwLimitTime = READ_DWORD( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("LimitTime_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->dwLimitTime = READ_DWORD( bstrData );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("MinMemberCount_"), wcslen(NTL_W("MinMemberCount_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MinMemberCount_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->byMinMemberCount = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MinMemberCount_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->byMinMemberCount = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MinMemberCount_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->byMinMemberCount = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("MaxMemberCount_"), wcslen(NTL_W("MaxMemberCount_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MaxMemberCount_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->byMaxMemberCount = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MaxMemberCount_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->byMaxMemberCount = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MaxMemberCount_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->byMaxMemberCount = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("MinMemberLevel_"), wcslen(NTL_W("MinMemberLevel_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MinMemberLevel_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->byMinMemberLevel = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MinMemberLevel_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->byMinMemberLevel = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MinMemberLevel_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->byMinMemberLevel = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("MaxMemberLevel_"), wcslen(NTL_W("MaxMemberLevel_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MaxMemberLevel_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->byMaxMemberLevel = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MaxMemberLevel_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->byMaxMemberLevel = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MaxMemberLevel_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->byMaxMemberLevel = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("NeedZenny_"), wcslen(NTL_W("NeedZenny_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("NeedZenny_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->dwNeedZenny = READ_DWORD( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("NeedZenny_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->dwNeedZenny = READ_DWORD( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("NeedZenny_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->dwNeedZenny = READ_DWORD( bstrData );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("NeedItem_"), wcslen(NTL_W("NeedItem_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("NeedItem_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->needItemTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("NeedItem_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->needItemTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("NeedItem_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->needItemTblidx = READ_TBLIDX( bstrData );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Start_Character_Direction") ) )
		{
			pTbldat->startCharacterDirection = READ_DWORD( bstrData );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Start_Object_Index") ) )
		{
			pTbldat->startObjectIndex = READ_DWORD( bstrData );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Leave_Object_Index") ) )
		{
			pTbldat->leaveObjectIndex = READ_DWORD( bstrData );
		}		
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Start_Trigger_Id") ) )
		{
			pTbldat->startTriggerId = READ_DWORD( bstrData );
		}


		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("Start_Trigger_Direction_State"), wcslen(NTL_W("Start_Trigger_Direction_State")) ) )
		{
			WCHAR wszFieldName[1024 + 1];

			for (BYTE i = 0 ; i < 10 ; i++)
			{
				swprintf(wszFieldName, 1024, NTL_W("Start_Trigger_Direction_State%d"), i + 1);

				if (0 == wcscmp(pstrDataName->c_str(), wszFieldName))
				{
					pTbldat->abyStartTriggerDirectionState[i] = READ_BYTE(bstrData, pstrDataName->c_str());
				}
			}
		}


		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Leave_Trigger_Id") ) )
		{
			pTbldat->leaveTriggerId = READ_DWORD( bstrData );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Arrive_Character_Direction") ) )
		{
			pTbldat->arriveCharacterDirection = READ_DWORD( bstrData );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Leave_Character_Direction") ) )
		{
			pTbldat->leaveCharacterDirection = READ_DWORD( bstrData );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Arrive_Object_Index") ) )
		{
			pTbldat->arriveObjectIndex = READ_DWORD( bstrData );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Arrive_Trigger_Id") ) )
		{
			pTbldat->arriveTriggerId = READ_DWORD( bstrData );
		}

		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("NeedLimitCount_"), wcslen(NTL_W("NeedLimitCount_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("NeedLimitCount_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->byNeedLimitCount = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("NeedLimitCount_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->byNeedLimitCount = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("NeedLimitCount_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->byNeedLimitCount = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}

		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("World_Count_"), wcslen(NTL_W("World_Count_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("World_Count_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->byWorldCount = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("World_Count_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->byWorldCount = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("World_Count_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->byWorldCount = READ_BYTE( bstrData, pstrDataName->c_str() );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("DayRecord_Reward_"), wcslen(NTL_W("DayRecord_Reward_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("DayRecord_Reward_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->dayRecordRewardTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("DayRecord_Reward_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->dayRecordRewardTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("DayRecord_Reward_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->dayRecordRewardTblidx = READ_TBLIDX( bstrData );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("BestRecord_Reward_"), wcslen(NTL_W("BestRecord_Reward_")) ) )
		{
			if (0 == wcscmp(pstrDataName->c_str(), NTL_W("BestRecord_Reward_Easy")))
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ];
				pTimeQuestDataSet->bestRecordRewardTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("BestRecord_Reward_Normal")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ];
				pTimeQuestDataSet->bestRecordRewardTblidx = READ_TBLIDX( bstrData );
			}
			else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("BestRecord_Reward_Hard")) )
			{
				sTIMEQUEST_DATASET * pTimeQuestDataSet = &pTbldat->sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ];
				pTimeQuestDataSet->bestRecordRewardTblidx = READ_TBLIDX( bstrData );
			}
			else
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("DayRecord_MailIndex") ) )
		{
			pTbldat->dayRecordMailTblidx = READ_TBLIDX( bstrData );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("BestRecord_MailIndex") ) )
		{
			pTbldat->bestRecordMailTblidx = READ_TBLIDX( bstrData );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Reset_Time") ) )
		{
			pTbldat->byResetTime = READ_BYTE( bstrData, pstrDataName->c_str() );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Prologue_Direction") ) )
		{
			READ_STRINGW(bstrData, pTbldat->wszPrologueDirection, _countof(pTbldat->wszPrologueDirection));			
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Open_Cine") ) )
		{
			pTbldat->openCine = READ_TBLIDX( bstrData );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Note")))
		{
			pTbldat->Note = READ_DWORD(bstrData);
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Stage_BGM1") ) )
		{
			READ_STRINGW(bstrData, pTbldat->wszStageBgm1, _countof(pTbldat->wszStageBgm1));			
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Stage_BGM2") ) )
		{
			READ_STRINGW(bstrData, pTbldat->wszStageBgm2, _countof(pTbldat->wszStageBgm2));			
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Last_BGM") ) )
		{
			READ_STRINGW(bstrData, pTbldat->wszLastBgm, _countof(pTbldat->wszLastBgm));			
		}		
		else
		{
			CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
			return false;
		}
	}
	else
	{
		_ASSERT( 0 );
		return false;
	}

	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
sTBLDAT* CTimeQuestTable::FindData( TBLIDX tblidx )
{
	TABLEIT iter = m_mapTableList.find( tblidx );
	if ( m_mapTableList.end() == iter )
	{
		return NULL;
	}

	return (sTBLDAT*)(iter->second); 
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CTimeQuestTable::LoadFromBinary(CNtlSerializer& serializer, bool bReload, bool bUpdate)
{
	if( false == bReload )
	{
		Reset();
	}

	BYTE byMargin = 1;
	serializer >> byMargin;

	bool bLoop = true;
	do
	{
		sTIMEQUEST_TBLDAT* pTableData = new sTIMEQUEST_TBLDAT;
		if (NULL == pTableData)
		{
			//- yoshiki : To log system!
			Destroy();
			return false;
		}

		if (false == pTableData->LoadFromBinary(serializer))
		{
			delete pTableData;
			bLoop = false;
			break;
		}

	//	printf("pTableData->tblidx %d \n", pTableData->tblidx);
		if( false == AddTable(pTableData, bReload, bUpdate) )
		{
			delete pTableData;
		}

	} while (false != bLoop);

	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CTimeQuestTable::SaveToBinary(CNtlSerializer& serializer)
{
	serializer.Refresh();

	BYTE byMargin = 1;
	serializer << byMargin;

	TABLE::iterator iter;
	for (iter = Begin() ; End() != iter ; iter++)
	{
		sTIMEQUEST_TBLDAT* pTableData = (sTIMEQUEST_TBLDAT*)(iter->second);

		pTableData->SaveToBinary(serializer);
	}

	return true;
}