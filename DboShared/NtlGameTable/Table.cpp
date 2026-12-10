//***********************************************************************************
//
//	File		:	Table.cpp
//
//	Begin		:	2006-03-09
//
//	Copyright	:	ⓒ NTL-Inc Co., Ltd
//
//	Desc		:	
//
//***********************************************************************************

#include "stdafx.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include "Table.h"
#include "NtlXMLDoc.h"
#include "NtlDebug.h"
#include "NtlSerializer.h"
#include "NtlStringHandler.h"

Dbo_TableErrorCallback CTable::m_pfnErrorCallback = NULL;
void* CTable::m_pvErrorCallbackArg = NULL;

CTable::CTable(void)
{
	Init();
}

CTable::~CTable(void)
{
	// Check destruction guard
	if (m_bIsBeingDestroyed)
		return;

	m_bIsBeingDestroyed = true;
	Destroy();
}

bool CTable::Create(DWORD dwCodePage)
{
	m_dwCodePage = dwCodePage;

	return true;
}

void CTable::Destroy()
{
	Reset();
}

void CTable::Init()
{
	m_mapTableList.clear();

	::ZeroMemory(m_wszXmlFileName, sizeof(m_wszXmlFileName));
}

void CTable::Reset()
{
	// Check destruction guard
	if (m_bIsBeingDestroyed)
	{
		return;
	}

	// Check if the map is initialized
	if (m_mapTableList.empty())
	{
		return;
	}

	for (TABLEIT it = m_mapTableList.begin(); it != m_mapTableList.end();)
	{
		sTBLDAT* pTable = it->second;

		// Ensure pTable is valid before deletion
		if (pTable)
		{
			delete pTable; // Free the memory
			pTable = nullptr; // Clear the pointer after deletion
		}

		it = m_mapTableList.erase(it); // Erase returns the next iterator
	}

	// Clear the map after all elements have been deleted
	m_mapTableList.clear();

	// Clear the XML file name
	::ZeroMemory(m_wszXmlFileName, sizeof(m_wszXmlFileName));
}

bool CTable::LoadFromXml(char* pszFileName, bool bReload, bool bUpdate)
{
	WCHAR* pwszFileName = Ntl_MB2WC(pszFileName);
	if (NULL == pwszFileName)
	{
		return false;
	}

	bool bResult = LoadFromXml(pwszFileName, bReload, bUpdate);

	Ntl_CleanUpHeapStringW(pwszFileName);

	return bResult;
}

bool CTable::LoadFromXml(WCHAR* pwszFileName, bool bReload, bool bUpdate)
{
	if (NULL == pwszFileName)
	{
		return false;
	}

	CNtlXMLDoc doc;
	doc.Create();

	BSTR bstrErrorReasonString;
	LONG lLineNumber = 0;

	if (false == doc.Load(pwszFileName, &lLineNumber, &bstrErrorReasonString))
	{
		doc.Destroy();
		CTable::CallErrorCallbackFunction("[File] : %S REASON[%S] LineNumber[%u])", pwszFileName, bstrErrorReasonString, lLineNumber );
		::SysFreeString(bstrErrorReasonString);
		_ASSERTE( !"Table data Load Fail");
		return false;
	}

	return InitializeFromXmlDoc(&doc, pwszFileName, bReload, bUpdate);
}

DWORD CTable::HexToDec(WCHAR* pwszHexString)
{
	if (NULL == pwszHexString)
	{
		return 0;
	}

	DWORD dwValue = 0;

	bool bLoop = true;
	do
	{
		if (NTL_W('0') <= *pwszHexString && NTL_W('9') >= *pwszHexString)
		{
			dwValue = dwValue * 16;
			dwValue = dwValue + (*pwszHexString - NTL_W('0'));
		}
		else if (NTL_W('a') <= *pwszHexString && NTL_W('f') >= *pwszHexString)
		{
			dwValue = dwValue * 16;
			dwValue = dwValue + 10 + (*pwszHexString - NTL_W('a'));
		}
		else if (NTL_W('A') <= *pwszHexString && NTL_W('F') >= *pwszHexString)
		{
			dwValue = dwValue * 16;
			dwValue = dwValue + 10 + (*pwszHexString - NTL_W('A'));
		}
		else
		{
			break;
		}

		pwszHexString++;
	} while (bLoop != false);

	return dwValue;
}

bool CTable::InitializeFromXmlDoc(CNtlXMLDoc* pXmlDoc, WCHAR* pwszFileName, bool bReload, bool bUpdate)
{
	if (NULL == pXmlDoc)
	{
		return false;
	}

	if( false == bReload )
	{
		Reset();
	}

	// Stores the XML file name.
	{
		wcsncpy_s<_countof(m_wszXmlFileName)>(m_wszXmlFileName, pwszFileName, _countof(m_wszXmlFileName) - 1);
		m_wszXmlFileName[_countof(m_wszXmlFileName) - 1] = NTL_W('\0');
	}

	BSTR rowXPathFormat;
	rowXPathFormat = ::SysAllocString(NTL_W("/dataroot/%s[%d]"));
	WCHAR wszXPath[CNtlXMLDoc::MAX_UNICODE_XPATH_LENGTH + 1];

	DWORD dwSheetIndex = 0;
	const WCHAR** ppwszSheetList = GetSheetListInWChar();

	while (NULL != ppwszSheetList[dwSheetIndex])
	{
		swprintf_s<_countof(wszXPath)>(wszXPath, rowXPathFormat, ppwszSheetList[dwSheetIndex], 0);

		IXMLDOMNode* pAttributeNameNode = NULL;
		pAttributeNameNode = pXmlDoc->SelectSingleNode(wszXPath);
		if (NULL == pAttributeNameNode)
		{
			::SysFreeString(rowXPathFormat);

			return false;
		}
		IXMLDOMNodeList* pAttributeNameNodeList = NULL;
		HRESULT hResult = pAttributeNameNode->get_childNodes(&pAttributeNameNodeList);
		if (S_OK != hResult)
		{
			pAttributeNameNode->Release();
			::SysFreeString(rowXPathFormat);

			return false;
		}

		long length = 0;
		if (FAILED(pAttributeNameNodeList->get_length(&length)))
		{
			pAttributeNameNodeList->Release();
			pAttributeNameNode->Release();
			::SysFreeString(rowXPathFormat);

			return false;
		}

		BSTR bstr = NULL;
		std::map<long, NtlWString> mapAttributeMapping;

		// Retrieves field names.
		for (long i=0 ; i<length ; i++)
		{
			IXMLDOMNode* pCellNode = NULL;
			IXMLDOMNode* pDataNode = NULL;
			if (FAILED(pAttributeNameNodeList->get_item(i, &pCellNode)))
			{
				pAttributeNameNode->Release();
				pAttributeNameNodeList->Release();
				::SysFreeString(rowXPathFormat);

				return false;
			}
			if (NULL == pCellNode)
				break;

			if (FAILED(pCellNode->get_firstChild(&pDataNode)))
			{
				pCellNode->Release();
				pAttributeNameNode->Release();
				pAttributeNameNodeList->Release();
				::SysFreeString(rowXPathFormat);

				return false;
			}
			if (NULL == pDataNode)
			{
				CTable::CallErrorCallbackFunction("[File] : %S\n[Error] : A field name may be null.(Index : %d)", pwszFileName, i);

				pCellNode->Release();
				break;
			}

			if (FAILED(pDataNode->get_text(&bstr)))
			{
				::SysFreeString(bstr);
				pDataNode->Release();
				pCellNode->Release();
				pAttributeNameNode->Release();
				pAttributeNameNodeList->Release();
				::SysFreeString(rowXPathFormat);

				return false;
			}

			mapAttributeMapping.insert(std::pair<long, NtlWString>(i, NtlWString(bstr)));

			::SysFreeString(bstr);
			pDataNode->Release();
			pCellNode->Release();
		}
		pAttributeNameNode->Release();
		pAttributeNameNodeList->Release();

		int iRowIndex = 1;

		// Retrieves data.
		bool bLoop = true;
		do
		{
			IXMLDOMNode* pRoot = NULL;
			IXMLDOMNodeList* pRow = NULL;
			swprintf_s<_countof(wszXPath)>(wszXPath, rowXPathFormat, ppwszSheetList[dwSheetIndex], iRowIndex);

			pRoot = pXmlDoc->SelectSingleNode(wszXPath);
			if (NULL == pRoot)
			{
				break;
			}

			HRESULT hResult = pRoot->get_childNodes(&pRow);
			if (S_OK != hResult)
			{
				pRoot->Release();
				::SysFreeString(rowXPathFormat);

				return false;
			}

			void* pvTable = AllocNewTable(ppwszSheetList[dwSheetIndex], m_dwCodePage);
			if (NULL == pvTable)
			{
				pRow->Release();
				::SysFreeString(rowXPathFormat);

				return false;
			}

			bool bIsEndOfSheet = false;

			for (long i=0 ; i<length ; i++)
			{
				IXMLDOMNode* pCellNode = NULL;
				IXMLDOMNode* pDataNode = NULL;

				std::map<long, NtlWString>::iterator mapIt;
				mapIt = mapAttributeMapping.find(i);
				if (mapAttributeMapping.end() == mapIt)
				{
					DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex]);
					pCellNode->Release();
					pRow->Release();
					::SysFreeString(rowXPathFormat);

					return false;
				}

				if (FAILED(pRow->get_item(i, &pCellNode)))
				{
					DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex]);
					pRow->Release();
					::SysFreeString(rowXPathFormat);

					return false;
				}

				if (NULL == pCellNode)
				{
					if (0 == i)
					{
						bIsEndOfSheet = true;
						break;
					}
					else
					{
						bstr = (BSTR)NTL_W("");
						SetTableData(pvTable, ppwszSheetList[dwSheetIndex], &(mapIt->second), bstr);
						
						continue;
					}
				}
				

				if (FAILED(pCellNode->get_firstChild(&pDataNode)))
				{
					CTable::CallErrorCallbackFunction("[File] : %S\n[Error] : Table data is null.(Row Index : %d, Field Name = %S)", pwszFileName, iRowIndex - 1, (mapIt->second).c_str());

					DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex]);
					pCellNode->Release();
					pRow->Release();
					::SysFreeString(rowXPathFormat);

					return false;
				}

				if (NULL == pDataNode)
				{
					CTable::CallErrorCallbackFunction("[File] : %S\n[Error] : Table data is null.(Row Index : %d, Field Name = %S)", pwszFileName, iRowIndex - 1, (mapIt->second).c_str());

					pCellNode->Release();

					if (0 == i)
					{
						DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex]);
						bIsEndOfSheet = true;
						break;
					}
					else
					{
						bstr = (BSTR)NTL_W("");
						SetTableData(pvTable, ppwszSheetList[dwSheetIndex], &(mapIt->second), bstr);
						
						continue;
					}
				}

				if (FAILED(pDataNode->get_text(&bstr)))
				{
					pDataNode->Release();
					pCellNode->Release();
					DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex]);
					pRow->Release();
					::SysFreeString(rowXPathFormat);

					return false;
				}
	
				SetTableData(pvTable, ppwszSheetList[dwSheetIndex], &(mapIt->second), bstr);

				::SysFreeString(bstr);
				pDataNode->Release();
				pCellNode->Release();
			}

			pRow->Release();

			if (false == bIsEndOfSheet)
			{
				if ( false == AddTable( pvTable, bReload, bUpdate ) )
				{
					DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex]);
				}

				iRowIndex++;
			}
			else
			{
				bLoop = false;
			}
		} while (false != bLoop);

		dwSheetIndex++;
	}

	::SysFreeString(rowXPathFormat);

	return true;
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
char CTable::READ_CHAR(BSTR bstr, const WCHAR* pwszFieldName, BYTE chInvalidValue )
{
	if( CheckInvalidValue( bstr ) )
	{
		return chInvalidValue;
	}

	INT64 nTemp = _wtoi64(bstr);
	if( nTemp < -128 || nTemp > 127)
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The value exceeds the max. value of the field!(Field Name = %s, Field Type = char, Value = %s)"), m_wszXmlFileName, pwszFieldName, bstr);
		return chInvalidValue;
	}

	return (char) nTemp;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
BYTE CTable::READ_BYTE(BSTR bstr, const WCHAR* pwszFieldName, BYTE byInvalidValue)
{
	if( CheckInvalidValue( bstr ) )
	{
		return byInvalidValue;
	}

	DWORD dwTemp = (DWORD)_wtoi64(bstr);
	if( dwTemp >= INVALID_BYTE )
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The value exceeds the max. value of the field!(Field Name = %s, Field Type = BYTE, Value = %s)"), m_wszXmlFileName, pwszFieldName, bstr);
		return byInvalidValue;
	}

	return (BYTE) dwTemp;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
WORD CTable::READ_WORD(BSTR bstr, const WCHAR* pwszFieldName, WORD wInvalidValue)
{
	if( CheckInvalidValue( bstr ) )
	{
		return wInvalidValue;
	}

	DWORD dwTemp = (DWORD)_wtoi64(bstr);
	if( dwTemp >= INVALID_WORD )
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The value exceeds the max. value of the field!(Field Name = %s, Field Type = WORD, Value = %s)"), m_wszXmlFileName, pwszFieldName, bstr);
		return wInvalidValue;
	}

	return (WORD) dwTemp;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
float CTable::READ_FLOAT(BSTR bstr, const WCHAR* pwszFieldName, float fInvalidValue)
{
	if( CheckInvalidValue( bstr ) )
	{
		return fInvalidValue;
	}

	double fTemp = _wtof(bstr);
	if( fTemp >= INVALID_FLOAT )
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The value exceeds the max. value of the field!(Field Name = %s, Field Type = float, Value = %s)"), m_wszXmlFileName, pwszFieldName, bstr);
		return fInvalidValue;
	}

	return (float) fTemp;
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
DOUBLE CTable::READ_DOUBLE(BSTR bstr, const WCHAR* pwszFieldName, double dInvalidValue)
{
	if( CheckInvalidValue( bstr ) )
	{
		return dInvalidValue;
	}

	double dTemp = _wtof(bstr);
	if( dTemp >= INVALID_DOUBLE )
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The value exceeds the max. value of the field!(Field Name = %s, Field Type = double, Value = %s)"), m_wszXmlFileName, pwszFieldName, bstr);
		return dInvalidValue;
	}

	return dTemp;
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CTable::READ_BOOL(BSTR bstr, const WCHAR* pwszFieldName, bool bInvalidlValue)
{
	if( CheckInvalidValue( bstr ) )
	{
		return bInvalidlValue;
	}

	DWORD dwTemp = (DWORD)_wtoi64(bstr);
	if( dwTemp > (DWORD) true )
	{
		CTable::CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The value exceeds the max. value of the field!(Field Name = %s, Field Type = bool, Value = %s)"), m_wszXmlFileName, pwszFieldName, bstr);
		return bInvalidlValue;
	}


	return (bool) ( wcscmp( NTL_W("0"), bstr ) ? true : false );
}


//-----------------------------------------------------------------------------------
//		Purpose	: string 읽기
//		Return	: 성공 - true, 실패 - false
//-----------------------------------------------------------------------------------
bool CTable::READ_STR(std::string & rDest, BSTR bstr, const char * lpszInvalidValue /*= ""*/)
{
	if (true == CheckInvalidValue(bstr))
	{
		rDest = lpszInvalidValue;
		return true;
	}

	int nStrLen = WideCharToMultiByte( GetACP(), 0, bstr, -1, NULL, 0, NULL, NULL );
	char * pBuffer = new char[ nStrLen ];
	if( pBuffer )
	{
		WideCharToMultiByte( GetACP(), 0, bstr, -1, pBuffer, nStrLen, NULL, NULL );
		rDest = pBuffer;
		delete[] pBuffer;
	}
	else
	{
		_ASSERT( 0 );	// 메모리 할당 실패

		return false;
	}

	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	: string 읽기
//		Return	: 성공 - true, 실패 - false
//-----------------------------------------------------------------------------------
bool CTable::READ_STR(NtlWString & rDest, BSTR bstr, const WCHAR * lpwszInvalidValue /*= ""*/)
{
	if (true == CheckInvalidValue(bstr))
	{
		rDest = lpwszInvalidValue;
		return false;
	}

	rDest = bstr;

	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CTable::READ_STRING(BSTR bstr, char* pszBuffer, DWORD dwBufferLength, const char* pszInvalidValue)
{
#ifdef _DEVEL
	if (FALSE != IsBadWritePtr(pszBuffer, sizeof(char) * dwBufferLength) ||
		NULL == pszInvalidValue)
#else
	if (NULL == pszBuffer || NULL == pszInvalidValue)
#endif
	{
		//- yoshiki : To log system!
		return false;
	}

	if (false == CheckInvalidValue(bstr))
	{
		int nRequiredBytes = ::WideCharToMultiByte(m_dwCodePage, 0, bstr, -1, NULL, 0, NULL, NULL);
		if (dwBufferLength < (DWORD)nRequiredBytes)
		{
			if (NULL != m_pfnErrorCallback)
			{
				CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The string[%s]'s length[%u] is bigger than the max. length[%u]"),
						m_wszXmlFileName, bstr, (DWORD)nRequiredBytes, dwBufferLength - 1);
			}

			return false;
		}
		else
		{
			::WideCharToMultiByte(m_dwCodePage, 0, bstr, -1, pszBuffer, dwBufferLength, NULL, NULL);
		}
	}
	else
	{
		strcpy_s(pszBuffer, dwBufferLength, pszInvalidValue);
	}

	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CTable::READ_STRINGW(BSTR bstr, WCHAR* pwszBuffer, DWORD dwBufferLength, const WCHAR* pwszInvalidValue)
{
#ifdef _DEVEL
	if (FALSE != IsBadWritePtr(pwszBuffer, sizeof(WCHAR) * dwBufferLength) ||
		NULL == pwszInvalidValue)
#else
	if (NULL == pwszBuffer || NULL == pwszInvalidValue)
#endif
	{
		//- yoshiki : To log system!
		return false;
	}

	if (false == CheckInvalidValue(bstr))
	{
		if (dwBufferLength < (wcslen(bstr) + 1))
		{
			if (NULL != m_pfnErrorCallback)
			{
				CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The string[%s]'s length[%u] is bigger than the max. length[%u]"),
						m_wszXmlFileName, bstr, wcslen(bstr), dwBufferLength - 1);
			}

			return false;
		}
		else
		{
			wcscpy_s(pwszBuffer, dwBufferLength, bstr);
		}
	}
	else
	{
		wcscpy_s(pwszBuffer, dwBufferLength, pwszInvalidValue);
	}

	return true;
}

//-----------------------------------------------------------------------------------
//		Purpose	: @를 넣으면 안되는 곳에 넣으면 Assert
//		Return	:
//-----------------------------------------------------------------------------------
/*void CTable::CheckNegativeInvalid(char* pszFormatString, BSTR bstr)
{
	if( CheckInvalidValue( bstr ) )
	{
		char szErrorMessage[1024 + 1];

		va_list args;
		va_start(args, pszFormatString);
		vsprintf_s<_countof(szErrorMessage)>(szErrorMessage, pszFormatString, args);
		va_end(args);
		_ASSERTE( pszFormatString );
		_ASSERTE( !"@를 넣을 수 없는 필드입니다.");
	}
}*/
//-----------------------------------------------------------------------------------
//		Purpose	: @를 넣으면 안되는 곳에 넣으면 Assert
//		Return	:
//-----------------------------------------------------------------------------------
void CTable::CheckNegativeInvalid(const WCHAR* pwszFormatString, BSTR bstr)
{
	if( CheckInvalidValue( bstr ) )
	{
		(void)pwszFormatString;
		/*WCHAR wszErrorMessage[1024 + 1];
		char szErrorMessage[1024 + 1];

		va_list args;
		va_start(args, pwszFormatString);
		vswprintf_s<_countof(wszErrorMessage)>(wszErrorMessage, pwszFormatString, args);
		va_end(args);

		::WideCharToMultiByte(::GetACP(), 0, pwszFormatString, -1, szErrorMessage, _countof(szErrorMessage), NULL, NULL);
		_ASSERTE( szErrorMessage );*/
		_ASSERTE( !"@를 넣을 수 없는 필드입니다.");
	}
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CTable::SetErrorCallbackFunction(Dbo_TableErrorCallback pfnErrorCallback, void* pvErrorCallbackArg)
{
	m_pfnErrorCallback = pfnErrorCallback;
	m_pvErrorCallbackArg = pvErrorCallbackArg;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CTable::CallErrorCallbackFunction(const char* pszFormatString, ...)
{
	if (NULL != m_pfnErrorCallback)
	{
		char szErrorMessage[1024 + 1];

		va_list args;
		va_start(args, pszFormatString);
		vsprintf_s<_countof(szErrorMessage)>(szErrorMessage, pszFormatString, args);
		va_end(args);

		m_pfnErrorCallback(szErrorMessage, m_pvErrorCallbackArg);
	}
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CTable::CallErrorCallbackFunction(const WCHAR* pwszFormatString, ...)
{
	if (NULL != m_pfnErrorCallback)
	{
		WCHAR wszErrorMessage[1024 + 1];
		char szErrorMessage[1024 + 1];

		va_list args;
		va_start(args, pwszFormatString);
		vswprintf_s<_countof(wszErrorMessage)>(wszErrorMessage, pwszFormatString, args);
		va_end(args);

		::WideCharToMultiByte(::GetACP(), 0, wszErrorMessage, -1, szErrorMessage, _countof(szErrorMessage), NULL, NULL);
		m_pfnErrorCallback(szErrorMessage, m_pvErrorCallbackArg);
	}
}
