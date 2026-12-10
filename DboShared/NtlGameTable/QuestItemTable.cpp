//***********************************************************************************
//
//	File		:	QuestItemTable.cpp
//
//	Begin		:	2006-09-26
//
//	Copyright	:	¨Ï NTL-Inc Co., Ltd
//
//	Author		:	Jeong Ho, Rho ( lleo52@ntl-inc.com )
//
//	Desc		:	
//
//***********************************************************************************


#include "stdafx.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include "QuestItemTable.h"
#include "NtlDebug.h"
#include "NtlSerializer.h"

const WCHAR* CQuestItemTable::m_pwszSheetList[] =
{
	NTL_W("Table_Data_KOR"),
	NULL
};

CQuestItemTable::CQuestItemTable( void )
{
	Init();
}

CQuestItemTable::~CQuestItemTable( void )
{
	Destroy();
}

bool CQuestItemTable::Create(DWORD dwCodePage)
{
	return CTable::Create(dwCodePage);
}

void CQuestItemTable::Destroy( void )
{
}

void CQuestItemTable::Init( void )
{
}

void* CQuestItemTable::AllocNewTable( const WCHAR* pwszSheetName, DWORD dwCodePage )
{
	if ( 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ) )
	{
		sQUESTITEM_TBLDAT* pNewObj = new sQUESTITEM_TBLDAT;
		if ( NULL == pNewObj ) return NULL;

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

bool CQuestItemTable::DeallocNewTable( void* pvTable, const WCHAR* pwszSheetName )
{
	if ( 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ) )
	{
		sQUESTITEM_TBLDAT* pObj = (sQUESTITEM_TBLDAT*)pvTable;
		if ( IsBadReadPtr( pObj, sizeof(*pObj) ) ) return false;

		delete pObj;

		return true;
	}

	return false;
}

bool CQuestItemTable::AddTable(void * pvTable, bool bReload, bool bUpdate)
{
	UNREFERENCED_PARAMETER(bReload);
	UNREFERENCED_PARAMETER(bUpdate);

	sQUESTITEM_TBLDAT* pTbldat = (sQUESTITEM_TBLDAT*)pvTable;
	if ( false == m_mapTableList.insert( std::pair<TBLIDX, sTBLDAT*>(pTbldat->tblidx, pTbldat) ).second )
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat->tblidx );
		_ASSERTE( 0 );
		return false;
	}


	return true;
}

bool CQuestItemTable::SetTableData( void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData )
{
	if ( 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ) )
	{
		sQUESTITEM_TBLDAT* pObj = (sQUESTITEM_TBLDAT*)pvTable;

		if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Item_Tblidx") ) )
		{
			pObj->tblidx = READ_TBLIDX( bstrData );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Item_Name") ) )
		{
			pObj->ItemName = READ_DWORD(bstrData);
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Icon_Name") ) )
		{
			READ_STRING(bstrData, pObj->szIconName, _countof(pObj->szIconName));
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Note") ) )
		{
			pObj->Note = READ_DWORD(bstrData);
		}
		else if ( 0 == wcscmp(pstrDataName->c_str(), NTL_W("Function_Bit_Flag")) )
		{
			pObj->byFunctionBitFlag = (BYTE)READ_BITFLAG(bstrData);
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


sTBLDAT* CQuestItemTable::FindData( TBLIDX tblidx )
{
	if ( 0 == tblidx ) return NULL;

	TABLEIT iter = m_mapTableList.find( tblidx );
	if ( m_mapTableList.end() == iter ) return NULL;

	return (sTBLDAT*)(iter->second); 
}

bool CQuestItemTable::LoadFromBinary(CNtlSerializer& serializer, bool bReload, bool bUpdate)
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
		sQUESTITEM_TBLDAT* pTableData = new sQUESTITEM_TBLDAT;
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

bool CQuestItemTable::SaveToBinary(CNtlSerializer& serializer)
{
	serializer.Refresh();

	BYTE byMargin = 1;
	serializer << byMargin;

	TABLE::iterator iter;
	for (iter = Begin() ; End() != iter ; iter++)
	{
		sQUESTITEM_TBLDAT* pTableData = (sQUESTITEM_TBLDAT*)(iter->second);

		pTableData->SaveToBinary(serializer);
	}

	return true;
}