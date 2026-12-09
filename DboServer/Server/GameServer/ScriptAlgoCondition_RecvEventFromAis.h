#ifndef __SCRIPT_ALGO_DBOG_CONDITION_RECVEVENTFROMAIS_H__
#define __SCRIPT_ALGO_DBOG_CONDITION_RECVEVENTFROMAIS_H__

#include "ScriptAlgoCondition.h"

#include "NtlObject.h" // enum eOBJTYPE (forward-declared enum without underlying type is an MSVC extension)

class CWpsAlgoCondition_RecvEventFromAis : public CWpsAlgoCondition
{

public:

	CWpsAlgoCondition_RecvEventFromAis(CWpsAlgoObject* pObject);
	virtual	~CWpsAlgoCondition_RecvEventFromAis();

public:

	virtual bool				AttachControlScriptNode(CControlScriptNode* pControlScriptNode);

	virtual int					OnUpdate(DWORD dwTickDiff, float fMultiple);

	virtual int					OnObjectMsg(CObjectMsg* pObjMsg);

private:

	eOBJTYPE					m_eObjType;

	TBLIDX						m_objectTblidx;

	DWORD						m_eventId;

};

#endif