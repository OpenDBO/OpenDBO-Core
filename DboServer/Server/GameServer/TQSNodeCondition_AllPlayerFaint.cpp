#include "stdafx.h"
#include "TQSNodeCondition_AllPlayerFaint.h"
#include "ControlScriptNodeParam_String.h"


CTQSNodeCondition_AllPlayerFaint::CTQSNodeCondition_AllPlayerFaint(const char* lpszName)
:CControlScriptNodeCondition(TQS_NODE_CONDITION_ALL_PLAYER_FAINT, lpszName)
{
	m_bTmqFail = false;
}

CTQSNodeCondition_AllPlayerFaint::~CTQSNodeCondition_AllPlayerFaint()
{

}

CTQSNodeCondition_AllPlayerFaint::sPARAMETER_INFO* CTQSNodeCondition_AllPlayerFaint::GetParameterMap()
{
	return NULL;
}


bool CTQSNodeCondition_AllPlayerFaint::AddParam(CControlScriptNodeParam_String* pNode)
{
	const char* name = pNode->GetName();
	const char* value = pNode->GetValue();


	if (_stricmp(name, "tmq fail") == 0)
	{
		if (_stricmp(value, "true") == 0)
			m_bTmqFail = true;
		else
			NTL_PRINT(PRINT_WARNING, "CTQSNodeCondition_AllPlayerFaint: name[%s] value '%s' does not exist", name, value);

		return CControlScriptNode::AddParam(pNode);
	}

	NTL_PRINT(PRINT_WARNING, "CTQSNodeCondition_AllPlayerFaint: [%s] does not exist", name);
	return false;
}
