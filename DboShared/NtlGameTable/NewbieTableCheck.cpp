
//***********************************************************************************
//
//	File		:	NewbieTableCheck.cpp
//
//	Begin		:	2006-03-27
//
//	Copyright	:	¨Ï NTL-Inc Co., Ltd
//
//	Author		:	Doo  Sup, Chung   ( john@ntl-inc.com )
//
//	Desc		:	
//
//************************************************************************************

#include "stdafx.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include "NewbieTableCheck.h"
#include "NtlDebug.h"
#include "NtlCharacter.h"
const WCHAR* CNewbieTableCheck::m_pwszSheetList[] =
{
	NTL_W("Table_Data_KOR"),
	NULL
};
CNewbieTableCheck::CNewbieTableCheck(void)
{
	Init();
}

CNewbieTableCheck::~CNewbieTableCheck(void)
{
	Destroy();
}

bool CNewbieTableCheck::Create(WCHAR* pwszFileName, DWORD dwCodePage)
{
	return CCheckTable::Create(pwszFileName, dwCodePage);
}

bool CNewbieTableCheck::Create(char* pszFileName, DWORD dwCodePage)
{
	return CCheckTable::Create(pszFileName, dwCodePage);
}

void CNewbieTableCheck::Destroy()
{
}

void CNewbieTableCheck::Init()
{
}

void* CNewbieTableCheck::AllocNewTable(const WCHAR* pwszSheetName, DWORD dwCodePage)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sNEWBIE_CHECK_TBLDAT* pNewSpawn = new sNEWBIE_CHECK_TBLDAT;
		if (NULL == pNewSpawn)
			return NULL;

		CPINFO cpInfo;
		if(false == GetCPInfo(dwCodePage, &cpInfo))
		{
			delete pNewSpawn;
			return NULL;
		}

		m_dwCodePage = dwCodePage;
		return pNewSpawn;
	}

	return NULL;
}

bool CNewbieTableCheck::DeallocNewTable(void* pvTable, const WCHAR* pwszSheetName)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sNEWBIE_CHECK_TBLDAT* pNewbie = (sNEWBIE_CHECK_TBLDAT*)pvTable;
		if (FALSE != IsBadReadPtr(pNewbie, sizeof(*pNewbie)))
			return false;

		delete pNewbie;

		return true;
	}

	return false;
}

bool CNewbieTableCheck::AddTable(void* pvTable, const WCHAR* pwszSheetName)
{
	if ( 0 != wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")) )
	{
		_ASSERTE( 0 );
		return false;
	}


	sNEWBIE_CHECK_TBLDAT* pNewbie = (sNEWBIE_CHECK_TBLDAT*)pvTable;

	if ( false == m_mapTableList.insert(std::pair<NtlWString , sTBLDATCHECK*>((pNewbie->wstrField_Name), pNewbie)).second )
	{
		_ASSERTE( 0 );
		return false;
	}
	

	return true;
}

bool CNewbieTableCheck::SetTableData(void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sNEWBIE_CHECK_TBLDAT* pNewbie = (sNEWBIE_CHECK_TBLDAT*)pvTable;

		if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Field_Name")))
		{
			pNewbie->wstrField_Name = (bstrData);
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Only_N")))
		{
			pNewbie->byOnly_N = (BYTE)(_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Invalid_Check")))
		{
			pNewbie->byInvalid_Check = (BYTE)(_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("N_From_N")))
		{
			pNewbie->byN_From_N = (BYTE)(_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Min")))
		{
			pNewbie->nMin = (_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Max")))
		{
			pNewbie->nMax = (BYTE)(_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("N_Above")))
		{
			pNewbie->byN_Above = (BYTE)(_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Above")))
		{
			pNewbie->nAbove = (_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("N_Below")))
		{
			pNewbie->byN_Below = (BYTE)(_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Below")))
		{
			pNewbie->nBelow = (_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("String_Below")))
		{
			pNewbie->byString_Below = (BYTE)(_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("String")))
		{
			pNewbie->nString = (_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("In_Tblidx")))
		{
			pNewbie->byIn_Tblidx = (BYTE)(_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Table")))
		{
			pNewbie->wstrTable = (bstrData);
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Look_Up_Level")))
		{
			pNewbie->byLook_Up_Level = (BYTE)(_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Table_Level")))
		{
			pNewbie->wstrTable_Level = (bstrData);
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Look_Up_Field")))
		{
			pNewbie->byLook_Up_Field = (BYTE)(_wtoi(bstrData));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Field")))
		{
			pNewbie->wstrField = (bstrData);
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Table_Field")))
		{
			pNewbie->wstrTable_Field = (bstrData);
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


sTBLDATCHECK* CNewbieTableCheck::FindData(NtlWString wstrField)
{
	CHTABLEIT iter;
	iter = m_mapTableList.find(wstrField);
	if (End() == iter)
		return NULL;

	return (sTBLDATCHECK*)(iter->second);
}

