//***********************************************************************************
//
//	File		:	StatusTransformTable.cpp
//
//	Begin		:	2006-12-26
//
//	Copyright	:	¨Ï NTL-Inc Co., Ltd
//
//	Author		:	
//
//	Desc		:	
//
//***********************************************************************************

#include "stdafx.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include "StatusTransformTable.h"

#include "NtlSerializer.h"
//#include "NtlDebug.h"

//- yoshiki : Let's consider of implementing NtlAssert series.
//#include "NtlAssert.h"

const WCHAR* CStatusTransformTable::m_pwszSheetList[] =
{
	NTL_W("Table_Data_KOR"),
	NULL
};

CStatusTransformTable::CStatusTransformTable(void)
{
	Init();
}

CStatusTransformTable::~CStatusTransformTable(void)
{
	Destroy();
}

bool CStatusTransformTable::Create(DWORD dwCodePage)
{
	return CTable::Create(dwCodePage);
}

void CStatusTransformTable::Destroy()
{
}

void CStatusTransformTable::Init()
{
}

void* CStatusTransformTable::AllocNewTable(const WCHAR* pwszSheetName, DWORD dwCodePage)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sSTATUS_TRANSFORM_TBLDAT* pNewStatusTransform = new sSTATUS_TRANSFORM_TBLDAT;
		if (NULL == pNewStatusTransform)
		{
			return NULL;
		}

		CPINFO cpInfo;
		if (false == GetCPInfo(dwCodePage, &cpInfo))
		{
			delete pNewStatusTransform;
			return NULL;
		}
		
		m_dwCodePage = dwCodePage;
		return pNewStatusTransform;
	}

	return NULL;
}

bool CStatusTransformTable::DeallocNewTable(void* pvTable, const WCHAR* pwszSheetName)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sSTATUS_TRANSFORM_TBLDAT* pStatusTransform = (sSTATUS_TRANSFORM_TBLDAT*)pvTable;
		if (FALSE != IsBadReadPtr(pStatusTransform, sizeof(*pStatusTransform)))
		{
			return false;
		}

		delete pStatusTransform;

		return true;
	}
	
	return false;
}

bool CStatusTransformTable::AddTable(void * pvTable, bool bReload, bool bUpdate)
{
	UNREFERENCED_PARAMETER(bReload);
	UNREFERENCED_PARAMETER(bUpdate);

	sSTATUS_TRANSFORM_TBLDAT* pTbldat = (sSTATUS_TRANSFORM_TBLDAT*)pvTable;

	if (false == m_mapTableList.insert(std::pair<TBLIDX, sTBLDAT*>(pTbldat->tblidx, pTbldat)).second)
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat->tblidx );
		_ASSERTE(0);
		return false;
	}

	return true;
}

bool CStatusTransformTable::SetTableData(void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData)
{
	sSTATUS_TRANSFORM_TBLDAT* pStatusTransform = (sSTATUS_TRANSFORM_TBLDAT*)pvTable;	

	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Tblidx")))
		{
			CheckNegativeInvalid( pstrDataName->c_str(), bstrData );
			pStatusTransform->tblidx = READ_DWORD( bstrData );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("LP_Transform")))
		{
			pStatusTransform->fLP_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("EP_Transform")))
		{
			pStatusTransform->fEP_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Physical_Offence_Transform")))
		{
			pStatusTransform->fPhysical_Offence_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Energy_Offence_Transform")))
		{
			pStatusTransform->fEnergy_Offence_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Physical_Defence_Transform")))
		{
			pStatusTransform->fPhysical_Defence_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Energy_Defence_Transform")))
		{
			pStatusTransform->fEnergy_Defence_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Run_Speed_Transform")))
		{
			pStatusTransform->fRun_Speed_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Attack_Speed_Transform")))
		{
			pStatusTransform->fAttack_Speed_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Attack_Rate_Transform")))
		{
			pStatusTransform->fAttack_Rate_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Dodge_Rate_Transform")))
		{
			pStatusTransform->fDodge_Rate_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Block_Rate_Transform")))
		{
			pStatusTransform->fBlock_Rate_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Curse_Success_Transform")))
		{
			pStatusTransform->fCurse_Success_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Curse_Tolerance_Transform")))
		{
			pStatusTransform->fCurse_Tolerance_Transform = READ_FLOAT( bstrData, pstrDataName->c_str(), 1.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Attack_Range_Change")))
		{
			pStatusTransform->fAttack_Range_Change = READ_FLOAT( bstrData, pstrDataName->c_str(), 0.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("LP_Consume_Rate")))
		{
			pStatusTransform->fLP_Consume_Rate = READ_FLOAT( bstrData, pstrDataName->c_str(), 0.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("EP_Consume_Rate")))
		{
			pStatusTransform->fEP_Consume_Rate = READ_FLOAT( bstrData, pstrDataName->c_str(), 0.0f );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Duration")))
		{
			pStatusTransform->dwDuration = READ_DWORD( bstrData );
			pStatusTransform->dwDurationInMilliSecs = (DWORD)(pStatusTransform->dwDuration * 1000);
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

sTBLDAT* CStatusTransformTable::FindData(TBLIDX tblidx)
{
	if (0 == tblidx)
		return NULL;

	TABLEIT iter;
	iter = m_mapTableList.find(tblidx);
	if (End() == iter)
		return NULL;
	
	return (sTBLDAT*)(iter->second); 
}

bool CStatusTransformTable::LoadFromBinary(CNtlSerializer& serializer, bool bReload, bool bUpdate)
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
		sSTATUS_TRANSFORM_TBLDAT* pTableData = new sSTATUS_TRANSFORM_TBLDAT;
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

bool CStatusTransformTable::SaveToBinary(CNtlSerializer& serializer)
{
	serializer.Refresh();

	BYTE byMargin = 1;
	serializer << byMargin;

	TABLE::iterator iter;
	for (iter = Begin() ; End() != iter ; iter++)
	{
		sSTATUS_TRANSFORM_TBLDAT* pTableData = (sSTATUS_TRANSFORM_TBLDAT*)(iter->second);

		pTableData->SaveToBinary(serializer);
	}

	return true;
}