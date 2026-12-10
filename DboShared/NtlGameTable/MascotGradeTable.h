#pragma once
//created 11.12.2014
#include "Table.h"


#pragma pack(push, 4)
struct sMASCOT_GRADE_TBLDAT : public sTBLDAT
{

public:

	DWORD			dwNeedExp;
	WORD			wBabyFusion;
	WORD			wAdultFusion;
	WORD			wLightFusion;


protected:

	virtual int GetDataSize()
	{
		return sizeof(*this) - sizeof(void*);
	}
};
#pragma pack(pop)

class CMascotGradeTable : public CTable
{
public:

	CMascotGradeTable(void);
	virtual ~CMascotGradeTable(void);

	bool Create(DWORD dwCodePage);
	void Destroy();

protected:
	void Init();

public:
	sTBLDAT *			FindData(TBLIDX tblidx); 

protected:
	const WCHAR** GetSheetListInWChar() { return &(CMascotGradeTable::m_pwszSheetList[0]); }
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