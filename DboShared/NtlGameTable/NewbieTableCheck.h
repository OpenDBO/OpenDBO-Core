#pragma once
//***********************************************************************************
//
//	File		:	NewbieTableCheck.h
//
//	Begin		:	2006-03-30
//
//	Copyright	:	¨Ï NTL-Inc Co., Ltd
//
//	Author		:	Doo Sup, Chung   ( john@ntl-inc.com )
//
//	Desc		:	
//
//************************************************************************************

#include "CheckTable.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include "NtlVector.h"
#include "NtlCharacter.h"

struct sNEWBIE_CHECK_TBLDAT : public sTBLDATCHECK
{
public:
	
	BYTE			byOnly_N;
	BYTE			byInvalid_Check;
	BYTE			byN_From_N;
	int				nMin;
	int				nMax;
	BYTE			byN_Above;
	int				nAbove;
	BYTE			byN_Below;
	int				nBelow;
	BYTE			byString_Below;
	int				nString;
	BYTE			byIn_Tblidx;
	NtlWString	wstrTable;
	BYTE			byLook_Up_Level;
	NtlWString	wstrTable_Level;
	BYTE			byLook_Up_Field;
	NtlWString    wstrField;
	NtlWString    wstrTable_Field;
	
};


class CNewbieTableCheck :
	public CCheckTable
{
public:
	CNewbieTableCheck(void);
public:
	virtual ~CNewbieTableCheck(void);

	bool Create(WCHAR* pwszFileName, DWORD dwCodePage);
	bool Create(char* pszFileName, DWORD dwCodePage);
	void Destroy();

protected:
	void Init();

public:
	sTBLDATCHECK *					FindData(NtlWString wstrField); 

	
protected:
	const WCHAR** GetSheetListInWChar() { return &(CNewbieTableCheck::m_pwszSheetList[0]); }
	void* AllocNewTable(const WCHAR* pwszSheetName, DWORD dwCodePage);
	bool DeallocNewTable(void* pvTable, const WCHAR* pwszSheetName);
	bool AddTable(void* pvTable, const WCHAR* pwszSheetName);
	bool SetTableData(void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData);

protected:
	
private:
	static const WCHAR* m_pwszSheetList[];
};
