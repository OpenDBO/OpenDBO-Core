#pragma once
//created 3.12.2014
#include "Table.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"


#pragma pack(push, 4)
struct sITEM_MIX_EXP_TBLDAT : public sTBLDAT
{

public:

	DWORD		dwNeedEXP; //maybe needed exp (51-3651)
	BYTE		byUnknown;//start 99 and goes down by 1 (99-50)


protected:

	virtual int GetDataSize()
	{
		return sizeof(*this) - sizeof(void*);
	}
};
#pragma pack(pop)

class CItemMixExpTable : public CTable
{
public:

	CItemMixExpTable(void);
	virtual ~CItemMixExpTable(void);

	bool Create(DWORD dwCodePage);
	void Destroy();

protected:
	void Init();

public:
	sTBLDAT *			FindData(TBLIDX tblidx); 

protected:
	const WCHAR** GetSheetListInWChar() { return &(CItemMixExpTable::m_pwszSheetList[0]); }
	void* AllocNewTable(const WCHAR* pwszSheetName, DWORD dwCodePage);
	bool DeallocNewTable(void* pvTable, const WCHAR* pwszSheetName);
	bool AddTable(void * pvTable, bool bReload, bool bUpdate);
	bool SetTableData(void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData);


public:

	virtual bool				LoadFromBinary(CNtlSerializer& serializer, bool bReload, bool bUpdate);

	virtual bool				SaveToBinary(CNtlSerializer& serializer);



private:
	static const WCHAR* m_pwszSheetList[];
};