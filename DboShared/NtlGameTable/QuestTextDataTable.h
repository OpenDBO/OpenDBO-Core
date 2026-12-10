#pragma once

#include <vector>
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"
#include "Table.h"

// Quest Text ¸ðÀ½
#pragma pack(push, 4)
struct sQUEST_TEXT_DATA_TBLDAT : public sTBLDAT
{
public:
	NtlWString wstrText;

protected:

	virtual int GetDataSize()
	{
		return sizeof(*this) - sizeof(void*);
	}
};
#pragma pack(pop)

class CQuestTextDataTable : public CTable
{
public:

	CQuestTextDataTable(void);
	virtual ~CQuestTextDataTable(void);

	bool Create(DWORD dwCodePage);
	void Destroy();

protected:
	void Init();

public:
	sTBLDAT *			FindData(TBLIDX tblidx); 

	// Function created to use the Tool
	// Speed is slow!
	void				FindDataRange( TBLIDX tblBegin, TBLIDX tblEnd, std::vector<sQUEST_TEXT_DATA_TBLDAT*>& vecRangeList );

	bool				AddTable(void * pvTable, bool bReload, bool bUpdate);
	
protected:
	const WCHAR** GetSheetListInWChar() { return &(CQuestTextDataTable::m_pwszSheetList[0]); }
	void* AllocNewTable(const WCHAR* pwszSheetName, DWORD dwCodePage);
	bool DeallocNewTable(void* pvTable, const WCHAR* pwszSheetName);
	bool SetTableData(void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData);


public:

	virtual bool				LoadFromBinary(CNtlSerializer& serializer, bool bReload, bool bUpdate);

	virtual bool				SaveToBinary(CNtlSerializer& serializer);


private:
	static const WCHAR* m_pwszSheetList[];
};
