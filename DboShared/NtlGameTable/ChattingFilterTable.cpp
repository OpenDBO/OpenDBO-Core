#include "stdafx.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include "ChattingFilterTable.h"
#include "NtlDebug.h"
#include "NtlSerializer.h"

//- yoshiki : Let's consider of implementing NtlAssert series.
//#include "NtlAssert.h"

const WCHAR* CChattingFilterTable::m_pwszSheetList[] =
{
	NTL_W("Table_Data_KOR"),
	NULL
};

CChattingFilterTable::CChattingFilterTable(void)
{
	Init();
}

CChattingFilterTable::~CChattingFilterTable(void)
{
	Destroy();
}

bool CChattingFilterTable::Create(DWORD dwCodePage)
{
	return CTable::Create(dwCodePage);
}

void CChattingFilterTable::Destroy()
{
}

void CChattingFilterTable::Init()
{
}

void* CChattingFilterTable::AllocNewTable(const WCHAR* pwszSheetName, DWORD dwCodePage)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sCHAT_FILTER_TBLDAT* pFilter = new sCHAT_FILTER_TBLDAT;
		if (NULL == pFilter)
			return NULL;

		CPINFO cpInfo;
		if(false == GetCPInfo(dwCodePage, &cpInfo))
		{
			delete pFilter;
			return NULL;
		}
		
		m_dwCodePage = dwCodePage;
		return pFilter;
	}

	return NULL;
}

bool CChattingFilterTable::DeallocNewTable(void* pvTable, const WCHAR* pwszSheetName)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sCHAT_FILTER_TBLDAT* pFilter = (sCHAT_FILTER_TBLDAT*)pvTable;
		if (FALSE != IsBadReadPtr(pFilter, sizeof(*pFilter)))
			return false;

		delete pFilter;

		return true;
	}

	return false;
}

bool CChattingFilterTable::AddTable(void * pvTable, bool bReload, bool bUpdate)
{
	UNREFERENCED_PARAMETER(bReload);
	UNREFERENCED_PARAMETER(bUpdate);

	sCHAT_FILTER_TBLDAT* pTbldat = (sCHAT_FILTER_TBLDAT*) pvTable;

	if ( false == m_mapTableList.insert(std::pair<TBLIDX, sTBLDAT*>(pTbldat->tblidx, pTbldat)).second )
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat->tblidx );
		_ASSERTE( 0 );
		return false;
	}


	return true;
}

bool CChattingFilterTable::SetTableData(void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sCHAT_FILTER_TBLDAT* pFilter = (sCHAT_FILTER_TBLDAT*)pvTable;

		if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Chatting_Filter_Tblidx")))
		{
			pFilter->tblidx = READ_DWORD( bstrData );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Slang_Text")))
		{
			READ_STRINGW(bstrData, pFilter->wszSlangText, _countof(pFilter->wszSlangText));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Filtering_Text_Index")))
		{
			pFilter->filteringTextIndex = READ_DWORD( bstrData );
		}
		else
		{
			CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
			return false;
		}
	}
	else
	{
		return false;
	}

	return true;
}


sTBLDAT* CChattingFilterTable::FindData(TBLIDX tblidx)
{
	if (0 == tblidx)
		return NULL;

	TABLEIT iter;
	iter = m_mapTableList.find(tblidx);
	if (End() == iter)
		return NULL;

	return (sTBLDAT*)(iter->second); 
}

bool CChattingFilterTable::LoadFromBinary(CNtlSerializer& serializer, bool bReload, bool bUpdate)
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
		sCHAT_FILTER_TBLDAT* pTableData = new sCHAT_FILTER_TBLDAT;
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

		//  [4/26/2008 zeroera] : 설명 : 실패하더라도 Load의 종료여부는 File Loading에서 결정한다
		if( false == AddTable(pTableData, bReload, bUpdate) )
		{
			delete pTableData;
		}

	} while (false != bLoop);

	return true;
}

bool CChattingFilterTable::SaveToBinary(CNtlSerializer& serializer)
{
	serializer.Refresh();

	BYTE byMargin = 1;
	serializer << byMargin;

	TABLE::iterator iter;
	for (iter = Begin() ; End() != iter ; iter++)
	{
		sCHAT_FILTER_TBLDAT* pTableData = (sCHAT_FILTER_TBLDAT*)(iter->second);

		pTableData->SaveToBinary(serializer);
	}

	return true;
}