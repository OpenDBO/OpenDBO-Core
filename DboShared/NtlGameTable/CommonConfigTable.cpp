#include "stdafx.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include "CommonConfigTable.h"
#include "NtlDebug.h"
#include "NtlSerializer.h"


// DWORD
#define COMMONCONFIG_TBLDAT_SET_DWORD( table_loc, valuename, maxvalue)								\
	if( false == ReadDWORD( valuename, pTbldat->wstrValue[table_loc], maxvalue) )					\
	{																								\
		CTable::CallErrorCallbackFunction(															\
			NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"),					\
			m_wszXmlFileName, pTbldat->wstrName.c_str(), pTbldat->wstrValue[table_loc].c_str() );	\
		return false;																				\
	}

const WCHAR* CCommonConfigTable::m_pwszSheetList[] =
{
	NTL_W("Table_Data_KOR"),
	NULL
};

CCommonConfigTable::CCommonConfigTable(void)
{
	Init();
}

CCommonConfigTable::~CCommonConfigTable(void)
{
	Destroy();
}

bool CCommonConfigTable::Create(DWORD dwCodePage)
{
	return CTable::Create(dwCodePage);
}

void CCommonConfigTable::Destroy()
{
}

void CCommonConfigTable::Init()
{
	m_mapCommonConfigValueList.clear();

	m_byOverweightEffectCount = 0;
	for (int i = 0; i < COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT; i++)
		m_aOverweightEffectTblidx[i] = INVALID_TBLIDX;
}

void* CCommonConfigTable::AllocNewTable(const WCHAR* pwszSheetName, DWORD dwCodePage)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sCOMMONCONFIG_TBLDAT* pNewHelp = new sCOMMONCONFIG_TBLDAT;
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

bool CCommonConfigTable::DeallocNewTable(void* pvTable, const WCHAR* pwszSheetName)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sCOMMONCONFIG_TBLDAT* pHelp = (sCOMMONCONFIG_TBLDAT*)pvTable;
		if (FALSE != IsBadReadPtr(pHelp, sizeof(*pHelp)))
			return false;

		delete pHelp;

		return true;
	}

	return false;
}

bool CCommonConfigTable::AddTable(void * pvTable, bool bReload, bool bUpdate)
{
	UNREFERENCED_PARAMETER(bReload);
	UNREFERENCED_PARAMETER(bUpdate);

	sCOMMONCONFIG_TBLDAT* pTbldat = (sCOMMONCONFIG_TBLDAT*) pvTable;


	//map
	sCOMMONCONFIG_VALUE_DATA* data = new sCOMMONCONFIG_VALUE_DATA;
	COMMONCONFIG_TBLDAT_SET_DWORD(0, data->adwValue[0], INVALID_DWORD)
	COMMONCONFIG_TBLDAT_SET_DWORD(1, data->adwValue[1], INVALID_DWORD)
	COMMONCONFIG_TBLDAT_SET_DWORD(2, data->adwValue[2], INVALID_DWORD)
	COMMONCONFIG_TBLDAT_SET_DWORD(3, data->adwValue[3], INVALID_DWORD)
	COMMONCONFIG_TBLDAT_SET_DWORD(4, data->adwValue[4], INVALID_DWORD)
	COMMONCONFIG_TBLDAT_SET_DWORD(5, data->adwValue[5], INVALID_DWORD)
	COMMONCONFIG_TBLDAT_SET_DWORD(6, data->adwValue[6], INVALID_DWORD)
	COMMONCONFIG_TBLDAT_SET_DWORD(7, data->adwValue[7], INVALID_DWORD)
	COMMONCONFIG_TBLDAT_SET_DWORD(8, data->adwValue[8], INVALID_DWORD)
	COMMONCONFIG_TBLDAT_SET_DWORD(9, data->adwValue[9], INVALID_DWORD)
	m_mapCommonConfigValueList[pTbldat->tblidx] = data;

	// remember the overweight rows by name, their tblidx isn't fixed
	static const WCHAR s_wszOverweightEffect[] = NTL_W("OverweightEffect");
	static const size_t s_nOverweightEffectLength = _countof(s_wszOverweightEffect) - 1;

	if (pTbldat->wstrName == NTL_W("OverweightEffectCount"))
	{
		DWORD dwCount = data->adwValue[0];
		if (dwCount > COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT)
			dwCount = COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT;

		m_byOverweightEffectCount = (BYTE)dwCount;
	}
	else if (0 == pTbldat->wstrName.compare(0, s_nOverweightEffectLength, s_wszOverweightEffect))
	{
		int nLevel = _wtoi(pTbldat->wstrName.c_str() + s_nOverweightEffectLength);
		if (nLevel >= 1 && nLevel <= COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT)
			m_aOverweightEffectTblidx[nLevel - 1] = pTbldat->tblidx;
	}

	if ( false == m_mapTableList.insert(std::pair<TBLIDX, sTBLDAT*>(pTbldat->tblidx, pTbldat)).second )
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat->tblidx );
		_ASSERTE( 0 );
		return false;
	}

	return true;
}

bool CCommonConfigTable::SetTableData(void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData)
{
	if (0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")))
	{
		sCOMMONCONFIG_TBLDAT* pHelp = (sCOMMONCONFIG_TBLDAT*)pvTable;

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


sTBLDAT* CCommonConfigTable::FindData(TBLIDX tblidx)
{
	if (0 == tblidx)
		return NULL;

	TABLEIT iter;
	iter = m_mapTableList.find(tblidx);
	if (End() == iter)
		return NULL;
	
	return (sTBLDAT*)(iter->second); 
}

sCOMMONCONFIG_VALUE_DATA* CCommonConfigTable::FindCommonConfig(TBLIDX tblidx)
{
	if (0 == tblidx)
		return NULL;

	std::map<TBLIDX, sCOMMONCONFIG_VALUE_DATA*>::iterator iter;

	iter = m_mapCommonConfigValueList.find(tblidx);
	if (m_mapCommonConfigValueList.end() == iter)
		return NULL;
	
	return (sCOMMONCONFIG_VALUE_DATA*)(iter->second); 
}

BYTE CCommonConfigTable::GetOverweightLevel(float fWeightRate)
{
	BYTE byLevel = 0;

	for (BYTE i = 1; i <= m_byOverweightEffectCount; i++)
	{
		sCOMMONCONFIG_VALUE_DATA* pData = GetOverweightEffect(i);
		if (pData == NULL || pData->adwValue[0] == INVALID_DWORD)
			continue;

		if (fWeightRate >= (float)pData->adwValue[0])
			byLevel = i;
	}

	return byLevel;
}

sCOMMONCONFIG_VALUE_DATA* CCommonConfigTable::GetOverweightEffect(BYTE byLevel)
{
	if (byLevel == 0 || byLevel > m_byOverweightEffectCount)
		return NULL;

	if (m_aOverweightEffectTblidx[byLevel - 1] == INVALID_TBLIDX)
		return NULL;

	return FindCommonConfig(m_aOverweightEffectTblidx[byLevel - 1]);
}

#include <iostream>
bool CCommonConfigTable::LoadFromBinary(CNtlSerializer& serializer, bool bReload, bool bUpdate)
{
	if( false == bReload )
	{
		Reset();
	}

	BYTE byMargin = 1;
	serializer >> byMargin;

	while (0 < serializer.GetDataSize())
	{
		sCOMMONCONFIG_TBLDAT* pTableData = new sCOMMONCONFIG_TBLDAT;
		if (NULL == pTableData)
		{
			Destroy();
			return false;
		}

		// tblidx
		if( serializer.GetDataSize() < sizeof(pTableData->tblidx) )
		{
			delete pTableData;
			Destroy();
			return false;
		}

		serializer >> pTableData->tblidx;

		// name
		if( false == GetBinaryText( pTableData->wstrName, serializer))
		{
			delete pTableData;
			Destroy();
			return false;
		}


		// value
		if( false == GetBinaryText( pTableData->wstrValue[0], serializer))
		{
			delete pTableData;
			Destroy();
			return false;
		}

		if( false == GetBinaryText( pTableData->wstrValue[1], serializer))
		{
			delete pTableData;
			Destroy();
			return false;
		}

		if( false == GetBinaryText( pTableData->wstrValue[2], serializer))
		{
			delete pTableData;
			Destroy();
			return false;
		}

		if( false == GetBinaryText( pTableData->wstrValue[3], serializer))
		{
			delete pTableData;
			Destroy();
			return false;
		}

		if( false == GetBinaryText( pTableData->wstrValue[4], serializer))
		{
			delete pTableData;
			Destroy();
			return false;
		}

		if( false == GetBinaryText( pTableData->wstrValue[5], serializer))
		{
			delete pTableData;
			Destroy();
			return false;
		}

		if( false == GetBinaryText( pTableData->wstrValue[6], serializer))
		{
			delete pTableData;
			Destroy();
			return false;
		}

		if( false == GetBinaryText( pTableData->wstrValue[7], serializer))
		{
			delete pTableData;
			Destroy();
			return false;
		}

		if( false == GetBinaryText( pTableData->wstrValue[8], serializer))
		{
			delete pTableData;
			Destroy();
			return false;
		}

		if( false == GetBinaryText( pTableData->wstrValue[9], serializer))
		{
			delete pTableData;
			Destroy();
			return false;
		}


		/*printf("pTableData->tblidx %d \n", pTableData->tblidx);
		std::wcout << pTableData->wstrName << "\n\n";*/
		if( false == AddTable(pTableData, bReload, bUpdate) )
		{
			delete pTableData;
		}

	}

	return true;
}

bool CCommonConfigTable::SaveToBinary(CNtlSerializer& serializer)
{
	serializer.Refresh();

	BYTE byMargin = 1;
	serializer << byMargin;

	// the rows hold std::wstring members, so they are written field by field in the layout LoadFromBinary
	// reads (tblidx, then each text as a WORD length and its characters), never as raw memory
	TABLE::iterator iter;
	for (iter = Begin() ; End() != iter ; iter++)
	{
		sCOMMONCONFIG_TBLDAT* pTableData = (sCOMMONCONFIG_TBLDAT*)(iter->second);

		serializer << pTableData->tblidx;
		PutBinaryText(pTableData->wstrName, serializer);

		for (int i = 0; i < COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT; ++i)
		{
			PutBinaryText(pTableData->wstrValue[i], serializer);
		}
	}

	return true;
}

void CCommonConfigTable::PutBinaryText(const NtlWString & wstrValue, CNtlSerializer& serializer)
{
	serializer << (WORD)wstrValue.size();
	serializer.In(wstrValue.c_str(), (int)(wstrValue.size() * sizeof(WCHAR)));
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CCommonConfigTable::ReadByte( BYTE & rDest, NtlWString & wstrValue, BYTE byMaxValue)
{
	__int64 nTemp = INVALID_BYTE;

	if( 0 != wstrValue.size())
	{
		nTemp = _wtoi64(wstrValue.c_str());
	}
	
	if( 0 > nTemp || byMaxValue < nTemp)
	{
		rDest = INVALID_BYTE;
		return false;
	}

	rDest = (BYTE) nTemp;
	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CCommonConfigTable::ReadDWORD( DWORD & rDest, NtlWString & wstrValue, DWORD dwMaxValue)
{
	__int64 nTemp = INVALID_DWORD;
	if(0 != wstrValue.size())
	{
		nTemp = _wtoi64(wstrValue.c_str());
	}

	if( dwMaxValue < nTemp)
	{
		rDest = INVALID_DWORD;
		return false;
	}

	rDest = (DWORD)nTemp;

	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CCommonConfigTable::ReadTBLIDX( TBLIDX & rDest, NtlWString & wstrValue, TBLIDX dwMaxTblidx)
{
	__int64 nTemp = INVALID_TBLIDX;
	if(0 != wstrValue.size())
	{
		nTemp = _wtoi64(wstrValue.c_str());
	}

	if( dwMaxTblidx < nTemp)
	{
		rDest = INVALID_TBLIDX;

		return false;
	}

	rDest = (TBLIDX)nTemp;

	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CCommonConfigTable::ReadFLOAT( float &rDest, NtlWString & wstrValue, float fMaxValue)
{
	double fTemp = INVALID_FLOAT;

	if(0 != wstrValue.size())
	{
		fTemp = _wtof(wstrValue.c_str());
	}

	if( fMaxValue < fTemp)
	{
		rDest = INVALID_FLOAT;
		return false;
	}

	rDest = (float)fTemp;

	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CCommonConfigTable::ReadSTR( WCHAR * pDest, DWORD dwDestLength, NtlWString & wstrSrc)
{
#ifdef _DEVEL
	if (FALSE != IsBadWritePtr( pDest, sizeof(WCHAR) * dwDestLength) )
#else
	if (NULL == pDest)
#endif
	{
		//- yoshiki : To log system!
		return false;
	}

	if ( wstrSrc.c_str()[0] != NTL_W('@'))
	{
		if ( dwDestLength < (wstrSrc.length() + 1))
		{
			if (NULL != m_pfnErrorCallback)
			{
				CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The string[%s]'s length[%u] is bigger than the max. length[%u]"),
					m_wszXmlFileName, wstrSrc.c_str(), wstrSrc.length(), dwDestLength - 1);
			}

			return false;
		}
		else
		{
			wcscpy_s( pDest, dwDestLength, wstrSrc.c_str());
		}
	}
	else
	{
		pDest[0] = NTL_W('\0');
	}

	return true;
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CCommonConfigTable::GetBinaryText(NtlWString & wstrValue, CNtlSerializer& serializer)
{
	// text length
	WORD wTextLength = 0;
	if(serializer.GetDataSize() < sizeof(wTextLength))
	{
		return false;
	}

	serializer >> wTextLength;


	// value
	if (serializer.GetDataSize() < (int)(wTextLength * sizeof(WCHAR)))
	{
		return false;
	}

	WCHAR* pwszText = new WCHAR[wTextLength + 1];
	if (NULL == pwszText)
	{
		return false;
	}

	serializer.Out(pwszText, wTextLength * sizeof(WCHAR));
	pwszText[wTextLength] = NTL_W('\0');

	wstrValue = pwszText;

	delete [] pwszText;

	return true;
}
