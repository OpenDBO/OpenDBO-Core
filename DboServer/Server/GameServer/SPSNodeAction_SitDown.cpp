#include "stdafx.h"
#include "SPSNodeAction_SitDown.h"
#include "ControlScriptNodeParam_String.h"


CSPSNodeAction_SitDown::CSPSNodeAction_SitDown(const char* lpszName)
:CControlScriptNodeAction(SPS_NODE_ACTION_SITDOWN, lpszName)
{
	m_bSitDown = true;
}

CSPSNodeAction_SitDown::~CSPSNodeAction_SitDown()
{
}


CControlScriptNode::sPARAMETER_INFO* CSPSNodeAction_SitDown::GetParameterMap()
{
	return NULL;
}

bool CSPSNodeAction_SitDown::AddParam(CControlScriptNodeParam_String* pNode)
{
	const char* name = pNode->GetName();

	if (_stricmp(name, "sitdown") == 0)
	{
		if (_stricmp(pNode->GetValue(), "true") == 0)
			m_bSitDown = true;
		else if (_stricmp(pNode->GetValue(), "false") == 0)
			m_bSitDown = false;
		else
		{
			NTL_PRINT(PRINT_WARNING, "CSPSNodeAction_SitDown: sitdown is not true or false. [%s]", pNode->GetValue());
			return false;
		}

		return CControlScriptNode::AddParam(pNode);
	}

	NTL_PRINT(PRINT_WARNING, "CSPSNodeAction_SitDown: [%s] does not exist", name);
	return false;
}