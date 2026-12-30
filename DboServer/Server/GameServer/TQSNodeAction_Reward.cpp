#include "stdafx.h"
#include "TQSNodeAction_Reward.h"
#include "ControlScriptNodeParam_Number.h"
#include "ControlScriptNodeParam_String.h"


CTQSNodeAction_Reward::CTQSNodeAction_Reward(const char* lpszName)
:CControlScriptNodeAction(TQS_NODE_ACTION_REWARD, lpszName)
{
}

CTQSNodeAction_Reward::~CTQSNodeAction_Reward()
{

}

CTQSNodeAction_Reward::sPARAMETER_INFO* CTQSNodeAction_Reward::GetParameterMap()
{
	return NULL;
}


bool CTQSNodeAction_Reward::AddParam(CControlScriptNodeParam_Number* pNode)
{
	const char* name = pNode->GetName();

	if (_stricmp(name, "event id") == 0)
	{
		m_teid = (WORD)pNode->GetValue();
		return CControlScriptNode::AddParam(pNode);
	}
	if (_stricmp(name, "time") == 0)
	{
		m_dwWaitTime = (DWORD)pNode->GetValue() * 1000;
		return CControlScriptNode::AddParam(pNode);
	}

	NTL_PRINT(PRINT_WARNING, "CTQSNodeAction_Reward: [%s] does not exist", name);
	return false;
}

bool CTQSNodeAction_Reward::AddParam(CControlScriptNodeParam_String* pNode)
{
	const char* name = pNode->GetName();
	const char* value = pNode->GetValue();


	if (_stricmp(name, "trigger type") == 0)
	{
		if (_stricmp(value, "quest") == 0)
			m_byTriggerType = 0;
		return CControlScriptNode::AddParam(pNode);
	}


	NTL_PRINT(PRINT_WARNING, "CTQSNodeAction_Reward: [%s] does not exist", name);
	return false;
}