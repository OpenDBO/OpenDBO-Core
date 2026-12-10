#include "stdafx.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include "ContentsOnOffTable.h"
#include "NtlDebug.h"
#include "NtlSerializer.h"



const WCHAR* CContentsOnOffTable::m_pwszSheetList[] =
{
	NTL_W("Table_Data_KOR"),
	NULL
};

CContentsOnOffTable::CContentsOnOffTable(void)
{
	Init();
}

CContentsOnOffTable::~CContentsOnOffTable(void)
{
	Destroy();
}

bool CContentsOnOffTable::Create(DWORD dwCodePage)
{
	return CTable::Create(dwCodePage);
}

void CContentsOnOffTable::Destroy()
{
}

void CContentsOnOffTable::Init()
{
}

void* CContentsOnOffTable::AllocNewTable(const WCHAR* pwszSheetName, DWORD dwCodePage)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sCONTENTSONOFF_TBLDAT* pNewHelp = new sCONTENTSONOFF_TBLDAT;
		if (NULL == pNewHelp)
			return NULL;

		CPINFO cpInfo;
		if(false == GetCPInfo(dwCodePage, &cpInfo))
		{
			delete pNewHelp;
			return NULL;
		}
		
		m_dwCodePage = dwCodePage;
		return pNewHelp;
	}

	return NULL;
}

bool CContentsOnOffTable::DeallocNewTable(void* pvTable, const WCHAR* pwszSheetName)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sCONTENTSONOFF_TBLDAT* pHelp = (sCONTENTSONOFF_TBLDAT*)pvTable;
		if (FALSE != IsBadReadPtr(pHelp, sizeof(*pHelp)))
			return false;

		delete pHelp;

		return true;
	}

	return false;
}

bool CContentsOnOffTable::AddTable(void * pvTable, bool bReload, bool bUpdate)
{
	UNREFERENCED_PARAMETER(bReload);
	UNREFERENCED_PARAMETER(bUpdate);

	sCONTENTSONOFF_TBLDAT* pTbldat = (sCONTENTSONOFF_TBLDAT*) pvTable;

	if ( false == m_mapTableList.insert(std::pair<TBLIDX, sTBLDAT*>(pTbldat->tblidx, pTbldat)).second )
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat->tblidx );
		_ASSERTE( 0 );
		return false;
	}


	return true;
}

bool CContentsOnOffTable::SetTableData(void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sCONTENTSONOFF_TBLDAT* pHelp = (sCONTENTSONOFF_TBLDAT*)pvTable;

		if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Tblidx")))
		{
			pHelp->tblidx = READ_DWORD( bstrData );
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


sTBLDAT* CContentsOnOffTable::FindData(TBLIDX tblidx)
{
	if (0 == tblidx)
		return NULL;

	TABLEIT iter;
	iter = m_mapTableList.find(tblidx);
	if (End() == iter)
		return NULL;

	return (sTBLDAT*)(iter->second); 
}

bool CContentsOnOffTable::LoadFromBinary(CNtlSerializer& serializer, bool bReload, bool bUpdate)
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
		sCONTENTSONOFF_TBLDAT* pTableData = new sCONTENTSONOFF_TBLDAT;
		if (NULL == pTableData)
		{
			Destroy();
			return false;
		}

		if (false == pTableData->LoadFromBinary(serializer))
		{
			delete pTableData;
			bLoop = false;
			break;
		}

	//	printf("contentsonoff pTableData->tblidx %d \n", pTableData->tblidx);
		if( false == AddTable(pTableData, bReload, bUpdate) )
		{
			delete pTableData;
		}

	} while (false != bLoop);

	return true;
}

bool CContentsOnOffTable::SaveToBinary(CNtlSerializer& serializer)
{
	serializer.Refresh();

	BYTE byMargin = 1;
	serializer << byMargin;

	TABLE::iterator iter;
	for (iter = Begin() ; End() != iter ; iter++)
	{
		sCONTENTSONOFF_TBLDAT* pTableData = (sCONTENTSONOFF_TBLDAT*)(iter->second);

		pTableData->SaveToBinary(serializer);
	}

	return true;
}