#pragma once
#include "Table.h"
#include "../../NtlLib/Shared/NtlPlatform/NtlWide.h"

const DWORD		DBO_MAX_COUNT_OF_NARRATION = 20;

// Object
#pragma pack(push, 4)

struct sQUEST_NARRATION_DATASET
{
	BYTE			byUIShowHideDirection;
	BYTE			byOwnerType;
	DWORD			dwOwner;
	BYTE			byCondition;
	BYTE			byDirection;
	DWORD			dwDialog;
	BYTE			byUiType;
	BYTE			byUIDirection;
};

struct sQUEST_NARRATION_TBLDAT : public sTBLDAT
{
public:
	bool			bType;		// false : Narration, true : Mini narration
	BYTE			byNumber;	
	BYTE			byTime;
	sQUEST_NARRATION_DATASET asData[DBO_MAX_COUNT_OF_NARRATION];

protected:

	virtual int GetDataSize()
	{
		return sizeof(*this) - sizeof(void*);
	}
};
#pragma pack(pop)

class CQuestNarrationTable : public CTable
{
// Member variables
protected:
	static const WCHAR* m_pwszSheetList[];

// Constructions and Destructions
public:
	CQuestNarrationTable( void );
	virtual ~CQuestNarrationTable( void );

// Methods
public:
	bool			Create( DWORD dwCodePage );
	void			Destroy( void );

	sTBLDAT*		FindData( TBLIDX tblidx ); 

// Implementations
protected:
	void			Init( void );
	const WCHAR**			GetSheetListInWChar( void ) { return &m_pwszSheetList[0]; }
	void*			AllocNewTable( const WCHAR* pwszSheetName, DWORD dwCodePage );
	bool			DeallocNewTable( void* pvTable, const WCHAR* pwszSheetName );
	bool			AddTable( void* pvTable, bool bReload, bool bUpdate );
	bool			SetTableData( void* pvTable, const WCHAR* pwszSheetName, NtlWString* pstrDataName, BSTR bstrData );


public:

	virtual bool				LoadFromBinary(CNtlSerializer& serializer, bool bReload, bool bUpdate);

	virtual bool				SaveToBinary(CNtlSerializer& serializer);
};
