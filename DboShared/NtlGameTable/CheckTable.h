//***********************************************************************************
//
//	File		:	CheckTable.h
//
//	Begin		:	2006-08-02
//
//	Copyright	:	ⓒ NTL-Inc Co., Ltd
//
//	Desc		:	Chung Doo sup  ( john@ntl-inc.com )
//
//************************************************************************************

#pragma once

#include <comutil.h>
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include <string>
#include <map>
#include "NtlSharedType.h"
#include "Table.h"

struct sTBLDATCHECK
{
	sTBLDATCHECK()
	{
		wstrField_Name = NTL_W("");
	}
	virtual ~sTBLDATCHECK() {}
	NtlWString	wstrField_Name;
};

class CCheckTable
{
public:

	typedef std::map<NtlWString , sTBLDATCHECK *> CHTABLE;
	typedef CHTABLE::iterator CHTABLEIT;
	typedef CHTABLE::value_type CHTABLEVAL;
	
public:

	CCheckTable(void);
	virtual ~CCheckTable(void);
	
	bool Create(WCHAR* pwszFileName, DWORD dwCodePage);
	bool Create(char* pszFileName, DWORD dwCodePage);
	void Destroy();

protected:

	void Init();

public:

	CHTABLEIT	Begin() { return m_mapTableList.begin(); }
	CHTABLEIT	End() { return m_mapTableList.end(); }
	virtual sTBLDATCHECK *			FindData(NtlWString wstrField) { (void) wstrField; return NULL; }
	size_t GetNumberOfTables() { return m_mapTableList.size(); }

protected:

	virtual const WCHAR** GetSheetListInWChar() = 0;
	virtual void* AllocNewTable(const WCHAR* pwszSheetName, DWORD dwCodePage) = 0;
	virtual bool DeallocNewTable(void* pvTable, const WCHAR* pwszSheetName) = 0;
	virtual bool AddTable(void* pvTable, const WCHAR* pwszSheetName) = 0;
	virtual bool SetTableData(void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData) = 0;

	static DWORD HexToDec(WCHAR* pwszHexString);

protected:
	CHTABLE						m_mapTableList;

protected:
	DWORD						m_dwCodePage;

	// This is only for displaying a message, so it can't be used for the other purposes.
	// 메시지를 출력하기 위해 선언된 멤버 변수이므로, 정해진 용도 이외에는 사용하면 안 된다.
	// by YOSHIKI(2007-08-07)
	WCHAR						m_wszXmlFileName[CTable::TABLE_XML_FILE_NAME_MAX_LENGTH + 1];
};