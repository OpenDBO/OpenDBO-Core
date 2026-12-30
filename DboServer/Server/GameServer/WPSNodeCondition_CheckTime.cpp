#include "stdafx.h"
#include "WPSNodeCondition_CheckTime.h"
#include "ControlScriptNodeParam_Number.h"


CWPSNodeCondition_CheckTime::CWPSNodeCondition_CheckTime(const char* lpszName)
:CControlScriptNodeCondition(WPS_NODE_CONDITION_CHECK_TIME, lpszName)
{
}

CWPSNodeCondition_CheckTime::~CWPSNodeCondition_CheckTime()
{

}

bool CWPSNodeCondition_CheckTime::AddParam(CControlScriptNodeParam_Number* pNode)
{
	const char* name = pNode->GetName();

	if (_stricmp(name, "time") == 0)
	{
		m_dwWaitTime = (DWORD)floor(1000.0 * pNode->GetValue());
		return CControlScriptNode::AddParam(pNode);
	}

	NTL_PRINT(PRINT_WARNING, "CWPSNodeCondition_CheckTime: [%s] does not exist", name);

	return false;
}
