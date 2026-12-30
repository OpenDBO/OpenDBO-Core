#include "stdafx.h"
#include "WPSNodeCondition_NpcFaint.h"
#include "ControlScriptNodeParam_String.h"
#include "ControlScriptNodeParam_Number.h"


CWPSNodeCondition_NpcFaint::CWPSNodeCondition_NpcFaint(const char* lpszName)
:CControlScriptNodeCondition(WPS_NODE_CONDITION_NPC_FAINT, lpszName)
{
	m_bWpsFail = false;
}

CWPSNodeCondition_NpcFaint::~CWPSNodeCondition_NpcFaint()
{

}

bool CWPSNodeCondition_NpcFaint::AddParam(CControlScriptNodeParam_Number* pNode)
{
	const char* name = pNode->GetName();

	if (_stricmp(name, "npc index") == 0)
	{
		m_npcTblidx = (TBLIDX)pNode->GetValue();
		return CControlScriptNode::AddParam(pNode);
	}

	NTL_PRINT(PRINT_WARNING, "CWPSNodeCondition_NpcFaint: [%s] does not exist", name);

	return false;
}

bool CWPSNodeCondition_NpcFaint::AddParam(CControlScriptNodeParam_String* pNode)
{
	const char* name = pNode->GetName();

	if (_stricmp(name, "wps fail") == 0)
	{
		if (_stricmp(pNode->GetValue(), "true") == 0)
			m_bWpsFail = true;
		else if (_stricmp(pNode->GetValue(), "false") == 0)
			m_bWpsFail = false;
		else
		{
			NTL_PRINT(PRINT_WARNING, "CWPSNodeCondition_NpcFaint::AddParam [%s] not available", pNode->GetValue());
			return false;
		}

		return CControlScriptNode::AddParam(pNode);
	}

	NTL_PRINT(PRINT_WARNING, "CWPSNodeCondition_NpcFaint: [%s] does not exist", name);

	return false;
}