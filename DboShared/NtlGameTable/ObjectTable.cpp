//***********************************************************************************
//
//	File		:	ObjectTable.cpp
//
//	Begin		:	2006-09-20
//
//	Copyright	:	ⓒ NTL-Inc Co., Ltd
//
//	Author		:	Jeong Ho, Rho ( lleo52@ntl-inc.com )
//
//	Desc		:	
//
//***********************************************************************************


#include "stdafx.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include "ObjectTable.h"
#include "NtlDebug.h"

#include "NtlSerializer.h"


const WCHAR* CObjectTable::m_pwszSheetList[] =
{
	NTL_W("Table_Data_KOR"),
	NULL
};

CObjectTable::CObjectTable( void )
{
	Init();
}

CObjectTable::~CObjectTable( void )
{
	Destroy();
}

bool CObjectTable::Create(DWORD dwCodePage)
{
	return CTable::Create(dwCodePage);
}

void CObjectTable::Destroy( void )
{
}

void CObjectTable::Init( void )
{
	m_dwObjectSequence = 0;
}

void* CObjectTable::AllocNewTable( const WCHAR* pwszSheetName, DWORD dwCodePage )
{
	if ( 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ) )
	{
		sOBJECT_TBLDAT* pNewObj = new sOBJECT_TBLDAT;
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

bool CObjectTable::DeallocNewTable( void* pvTable, const WCHAR* pwszSheetName )
{
	if ( 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ) )
	{
		sOBJECT_TBLDAT* pObj = (sOBJECT_TBLDAT*)pvTable;
		if ( IsBadReadPtr( pObj, sizeof(*pObj) ) ) return false;

		delete pObj;

		return true;
	}

	return false;
}

bool CObjectTable::AddTable(void * pvTable, bool bReload, bool bUpdate)
{
	UNREFERENCED_PARAMETER(bUpdate);

	sOBJECT_TBLDAT * pTbldat = (sOBJECT_TBLDAT*) pvTable;
	sOBJECT_TBLDAT * pExistTbldat = NULL;

	// direction 재설정
	if (CNtlVector::ZERO == pTbldat->vDir)
	{
		pTbldat->vDir = CNtlVector::UNIT_X;
	}
	else
	{
		if ( false == pTbldat->vDir.SafeNormalize() )
		{
			_ASSERTE( 0 );
			return false;
		}
	}

	// radius 계산
	pTbldat->fRadius = ( ( pTbldat->vMax - pTbldat->vMin ) * 0.5).Length();


	if( bReload )
	{
		pExistTbldat = (sOBJECT_TBLDAT*) FindData( pTbldat->tblidx );
		if( pExistTbldat )
		{
			CopyMemory( pTbldat, pExistTbldat, pTbldat->GetDataSize() );
			// return false for release reloaded table data
			return true; 
		}
	}


	if ( false == m_mapTableList.insert( std::map<TBLIDX, sTBLDAT*>::value_type(pTbldat->tblidx, pTbldat)).second )
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat->tblidx );
		_ASSERTE( 0 );
		return false;
	}


	// Object의 Sequence 설정
	pTbldat->dwSequence = m_dwObjectSequence++;


	return true;
}

bool CObjectTable::SetTableData( void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData )
{
#define READ_STATE( idx )															\
	if ( READ_STRING( bstrData, szTemp, 1024 ) )									\
	{																				\
		int nCnt = 0;																\
		char *pToken, *pNextToken;													\
																					\
		pToken = strtok_s( szTemp, ";", &pNextToken );								\
																					\
		while ( NULL != pToken )													\
		{																			\
			DWORD dwTemp = (DWORD)_atoi64( pToken );								\
																					\
			if ( dwTemp >= INVALID_BYTE )											\
			{																		\
				_ASSERTE( !"BYTE 타입의 데이타 값이 최대값 을 초과했습니다." );		\
			}																		\
			else																	\
			{																		\
				pObj->abyState[idx][nCnt] = (BYTE)dwTemp;							\
			}																		\
																					\
			nCnt++;																	\
																					\
			pToken = strtok_s( NULL, ";", &pNextToken );							\
		}																			\
	}

	static char szTemp[1024];

	if ( 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ) )
	{
		sOBJECT_TBLDAT* pObj = (sOBJECT_TBLDAT*)pvTable;

		if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Tblidx") ) )
		{
			pObj->tblidx = READ_DWORD( bstrData );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Name") ) )
		{
			pObj->dwName = READ_DWORD( bstrData );
		}
//		else if ( 0 == wcscmp( pstrDataName->c_str(), L"Note" ) )
//		{
//			pObj->dwNote = READ_DWORD( bstrData );
//		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Loc_X") ) )
		{
			pObj->vLoc.x = READ_FLOAT( bstrData, pstrDataName->c_str() );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Loc_Y") ) )
		{
			pObj->vLoc.y = READ_FLOAT( bstrData, pstrDataName->c_str() );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Loc_Z") ) )
		{
			pObj->vLoc.z = READ_FLOAT( bstrData, pstrDataName->c_str() );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Dir_X") ) )
		{
			pObj->vDir.x = READ_FLOAT( bstrData, pstrDataName->c_str(), 0.0f );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Dir_Y") ) )
		{
			pObj->vDir.y = READ_FLOAT( bstrData, pstrDataName->c_str(), 0.0f );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Dir_Z") ) )
		{
			pObj->vDir.z = READ_FLOAT( bstrData, pstrDataName->c_str(), 0.0f );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Func") ) )
		{
			pObj->dwFunction = (DWORD)READ_BITFLAG( bstrData, 0 );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Min_X") ) )
		{
			pObj->vMin.x = READ_FLOAT( bstrData, pstrDataName->c_str() );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Min_Y") ) )
		{
			pObj->vMin.y = READ_FLOAT( bstrData, pstrDataName->c_str() );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Min_Z") ) )
		{
			pObj->vMin.z = READ_FLOAT( bstrData, pstrDataName->c_str() );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Max_X") ) )
		{
			pObj->vMax.x = READ_FLOAT( bstrData, pstrDataName->c_str() );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Max_Y") ) )
		{
			pObj->vMax.y = READ_FLOAT( bstrData, pstrDataName->c_str() );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Max_Z") ) )
		{
			pObj->vMax.z = READ_FLOAT( bstrData, pstrDataName->c_str() );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("StateType")))
		{
			pObj->byStateType = READ_BYTE( bstrData, pstrDataName->c_str() );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("DefMainState")))
		{
			pObj->byDefMainState = READ_BYTE( bstrData, pstrDataName->c_str() );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("DefSubState")))
		{
			pObj->byDefSubState = READ_BYTE( bstrData, pstrDataName->c_str() );
		}
		else if ( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("State"), wcslen(NTL_W("State")) ) )
		{
			bool bFound = false;
			WCHAR szBuffer[1024] = { 0x00, };

			for( int i = 0; i < DBO_MAX_OBJECT_STATE; i++ )
			{
				swprintf( szBuffer, 1024, NTL_W("State%d"), i );

				if( 0 == wcscmp( pstrDataName->c_str(), szBuffer ) )
				{
					READ_STATE( i );
					bFound = true;
					break;
				}
			}

			if( false == bFound )
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if ( 0 == wcsncmp(pstrDataName->c_str(), NTL_W("Click_Sound"), wcslen(NTL_W("Click_Sound")) ) )
		{
			bool bFound = false;

			WCHAR szBuffer[1024] = { 0x00, };
			for( int i = 0; i < DBO_MAX_OBJECT_STATE; i++ )
			{
				swprintf( szBuffer, 1024, NTL_W("Click_Sound%d"), i );

				if( 0 == wcscmp(pstrDataName->c_str(), szBuffer) )
				{
					READ_STRING(bstrData, pObj->achClickSound[ i ], _countof(pObj->achClickSound[ i ]));
					bFound = true;
					break;
				}
			}

			if( false == bFound )
			{
				CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName->c_str());
				return false;
			}
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Boundary_Distance") ) )
		{
			pObj->byBoundaryDistance = READ_BYTE( bstrData, pstrDataName->c_str() );
		}		
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("ModelName")))
		{
			CheckNegativeInvalid( pstrDataName->c_str(), bstrData );

			READ_STRING(bstrData, pObj->szModelName, _countof(pObj->szModelName));
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("Note")))
		{
			// 기획 전용 필드
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Contents_Tblidx") ) )
		{
			pObj->contentsTblidx = READ_DWORD( bstrData );
		}
		else if ( 0 == wcscmp( pstrDataName->c_str(), NTL_W("Object_Direction_Index") ) )
		{
			pObj->objectDirectionIndex = READ_DWORD( bstrData );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MinQuestId")))
		{
			pObj->minQuestId = READ_WORD( bstrData, pstrDataName->c_str() );
		}
		else if (0 == wcscmp(pstrDataName->c_str(), NTL_W("MaxQuestId")))
		{
			pObj->maxQuestId = READ_WORD( bstrData, pstrDataName->c_str() );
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


sTBLDAT* CObjectTable::FindData( TBLIDX tblidx )
{
	TABLEIT iter = m_mapTableList.find( tblidx );
	if ( m_mapTableList.end() == iter ) return NULL;

	return (sTBLDAT*)(iter->second); 
}



bool CObjectTable::LoadFromBinary(CNtlSerializer& serializer, bool bReload, bool bUpdate)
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
		sOBJECT_TBLDAT* pTableData = new sOBJECT_TBLDAT;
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

	//	printf("pTableData->tblidx %d %d %d %d %d\n", pTableData->tblidx,pTableData->dwFunction ,pTableData->dwSequence, pTableData->objectDirectionIndex, pTableData->dwUnknown3);
		if( false == AddTable(pTableData, bReload, bUpdate) )
		{
			delete pTableData;
		}

	} while (false != bLoop);

	return true;
}

bool CObjectTable::SaveToBinary(CNtlSerializer& serializer)
{
	serializer.Refresh();

	BYTE byMargin = 1;
	serializer << byMargin;

	TABLE::iterator iter;
	for (iter = Begin() ; End() != iter ; iter++)
	{
		sOBJECT_TBLDAT* pTableData = (sOBJECT_TBLDAT*)(iter->second);

		pTableData->SaveToBinary(serializer);
	}

	return true;
}