#include "stdafx.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include "NtlDebug.h"

#include "QuestProbabilityTable.h"
#include "NtlSerializer.h"

const WCHAR* CQuestProbabilityTable::m_pwszSheetList[] =
{
	NTL_W("Table_Data_KOR"),
	NULL
};

CQuestProbabilityTable::CQuestProbabilityTable(void)
{
	Init();
}

CQuestProbabilityTable::~CQuestProbabilityTable(void)
{
	Destroy();
}

bool CQuestProbabilityTable::Create(DWORD dwCodePage)
{
	return CTable::Create(dwCodePage);
}

void CQuestProbabilityTable::Destroy()
{
}

void CQuestProbabilityTable::Init()
{
}

void* CQuestProbabilityTable::AllocNewTable(const WCHAR* pwszSheetName, DWORD dwCodePage)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sQUEST_PROBABILITY_TBLDAT * pQuestProbability = new sQUEST_PROBABILITY_TBLDAT;
		if (NULL == pQuestProbability)
			return NULL;

		CPINFO cpInfo;
		if(false == GetCPInfo(dwCodePage, &cpInfo))
		{
			delete pQuestProbability;
			return NULL;
		}

		m_dwCodePage = dwCodePage;
		return pQuestProbability;
	}

	return NULL;
}

bool CQuestProbabilityTable::DeallocNewTable(void* pvTable, const WCHAR* pwszSheetName)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sQUEST_PROBABILITY_TBLDAT * pQuestProbability = (sQUEST_PROBABILITY_TBLDAT *)pvTable;
		if (FALSE != IsBadReadPtr(pQuestProbability, sizeof(*pQuestProbability)))
			return false;

		delete pQuestProbability;

		return true;
	}

	return false;
}

bool CQuestProbabilityTable::AddTable(void * pvTable, bool bReload, bool bUpdate)
{
	UNREFERENCED_PARAMETER( bReload );

	sQUEST_PROBABILITY_TBLDAT * pTbldat = (sQUEST_PROBABILITY_TBLDAT *)pvTable;
	sQUEST_PROBABILITY_TBLDAT * pExistTbldat = NULL;

	for( BYTE bySlot = 0; bySlot < NTL_QUEST_PROBABILITY_MAX_COUNT; bySlot++ )
	{
		if( 0xff == pTbldat->asProbabilityData[bySlot].byType )
		{
			break;
		}

		if( INVALID_TBLIDX == pTbldat->asProbabilityData[bySlot].tblidx
			&& INVALID_TBLIDX == pTbldat->asProbabilityData[bySlot].dwMaxValue
			&& INVALID_TBLIDX == pTbldat->asProbabilityData[bySlot].dwMinValue )
		{
			CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] entity index[%u] : invalid value"),m_wszXmlFileName, pTbldat->tblidx, bySlot );
			_ASSERTE( 0 );

			return false;
		}
	}

	if( bUpdate) //for tables inside localize folder
	{
		pExistTbldat = (sQUEST_PROBABILITY_TBLDAT*) FindData( pTbldat->tblidx );
		if( pExistTbldat )
		{ //if exist then remove
			m_mapTableList.erase( pTbldat->tblidx );
		}
	}


	if( false == m_mapTableList.insert(std::pair<TBLIDX, sTBLDAT*>(pTbldat->tblidx, pTbldat)).second )
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat->tblidx );
		_ASSERTE( 0 );
		return false;
	}


	return true;
}

bool CQuestProbabilityTable::SetTableData(void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sQUEST_PROBABILITY_TBLDAT * pProbabilityTbldat = (sQUEST_PROBABILITY_TBLDAT*)pvTable;

		if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Tblidx")))
		{
			pProbabilityTbldat->tblidx = READ_TBLIDX(bstrData);
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Name")))
		{
			if( false == READ_STRINGW(bstrData, pProbabilityTbldat->wszName, _countof(pProbabilityTbldat->wszName)) )
			{
				return false;
			}
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Note")))
		{
			if( false == READ_STRINGW(bstrData, pProbabilityTbldat->wszNote, _countof(pProbabilityTbldat->wszNote)) )
			{
				return false;
			}
		}


		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Allow_Blank")))
		{
			pProbabilityTbldat->bAllowBlank = READ_BOOL(bstrData, pstrDataName->c_str());
		}


		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Probability_Type")))
		{
			pProbabilityTbldat->byProbabilityType = READ_BYTE(bstrData, pstrDataName->c_str());
		}
		else
		{
			WCHAR szBuffer[1024] = { 0x00, };

			// Reward Type
			for( int i = 0; i < NTL_QUEST_PROBABILITY_MAX_COUNT; i++ )
			{
				swprintf( szBuffer, 1024, NTL_W("Reward_Type%d"), i + 1);

				if( 0 == wcscmp( pstrDataName->c_str(), szBuffer ) )
				{
					pProbabilityTbldat->asProbabilityData[i].byType = READ_BYTE( bstrData, pstrDataName->c_str() );
					return true;
				}
			}

			// Reward Index
			for( int i = 0; i < NTL_QUEST_PROBABILITY_MAX_COUNT; i++ )
			{
				swprintf( szBuffer, 1024, NTL_W("Reward_Tblidx%d"), i + 1);

				if( 0 == wcscmp( pstrDataName->c_str(), szBuffer ) )
				{
					pProbabilityTbldat->asProbabilityData[i].tblidx = READ_TBLIDX( bstrData );
					return true;
				}
			}

			// Reward Index
			for( int i = 0; i < NTL_QUEST_PROBABILITY_MAX_COUNT; i++ )
			{
				swprintf( szBuffer, 1024, NTL_W("Min_Value%d"), i + 1);

				if( 0 == wcscmp( pstrDataName->c_str(), szBuffer ) )
				{
					pProbabilityTbldat->asProbabilityData[i].dwMinValue = READ_DWORD( bstrData );
					return true;
				}
			}

			// Reward Index
			for( int i = 0; i < NTL_QUEST_PROBABILITY_MAX_COUNT; i++ )
			{
				swprintf( szBuffer, 1024, NTL_W("Max_Value%d"), i + 1);

				if( 0 == wcscmp( pstrDataName->c_str(), szBuffer ) )
				{
					pProbabilityTbldat->asProbabilityData[i].dwMaxValue = READ_DWORD( bstrData );
					return true;
				}
			}

			// Rate
			for( int i = 0; i < NTL_QUEST_PROBABILITY_MAX_COUNT; i++ )
			{
				swprintf( szBuffer, 1024, NTL_W("Drop_Rate%d"), i + 1);

				if( 0 == wcscmp( pstrDataName->c_str(), szBuffer ) )
				{
					pProbabilityTbldat->asProbabilityData[i].dwRate = READ_DWORD( bstrData );
					return true;
				}
			}

			CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
			return false;

		} // end if
	} // end if
	else
	{
		return false;
	}

	return true;
}


sTBLDAT* CQuestProbabilityTable::FindData(TBLIDX tblidx)
{
	if (0 == tblidx)
		return NULL;

	TABLEIT iter;
	iter = m_mapTableList.find(tblidx);
	if (End() == iter)
		return NULL;

	return (sTBLDAT*)(iter->second); 
}

bool CQuestProbabilityTable::LoadFromBinary(CNtlSerializer& serializer, bool bReload, bool bUpdate)
{
	if( false == bReload && bUpdate == false )
	{
		Reset();
	}

	BYTE byMargin = 1;
	serializer >> byMargin;

	bool bLoop = true;

	do
	{

		sQUEST_PROBABILITY_TBLDAT* pTableData = new sQUEST_PROBABILITY_TBLDAT;
		if (NULL == pTableData)
		{
			// Log : [11/29/2007 niam]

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

bool CQuestProbabilityTable::SaveToBinary(CNtlSerializer& serializer)
{
	serializer.Refresh();

	BYTE byMargin = 1;
	serializer << byMargin;

	TABLE::iterator iter;
	for (iter = Begin() ; End() != iter ; iter++)
	{
		sQUEST_PROBABILITY_TBLDAT* pTableData = (sQUEST_PROBABILITY_TBLDAT*)(iter->second);

		pTableData->SaveToBinary(serializer);
	}

	return true;
}
