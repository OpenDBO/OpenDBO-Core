# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_Switch.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_Switch.cpp` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_Switch import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
##include "ControlStateFactory.h"
##include "SvrScrVariableMap.h"

def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_SWITCH, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CWPSNodeAction_Switch.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "compare variable") == 0:
        m_strCompareVariable = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeAction_Switch: [%s] not exist \n", name)
    return False

#bool CWPSNodeAction_Switch::AttachScript(CControlState * pControlState, CControlStateFactory * pControlFactory, bool bAttachCurrent)
#{
#	printf("CWPSNodeAction_Switch::AttachScript \n");
#
#	if (bAttachCurrent)
#	{
#		if (GetCurrentVariableMap() && !pControlState->CreateVariableMap())
#		{
#			printf("CControlScriptNode::AttachScript: return false [if (GetCurrentVariableMap() && !pControlState->CreateVariableMap())] \n");
#			printf("GetNodeIndex() %u pControlState GetControlStateID %u \n", GetNodeIndex(), pControlState->GetControlStateID());
#			return false;
#		}
#
#		pControlState->AttachControlScriptNode(this);
#	}
#
#	if (!pControlState->DoAttachChild())
#	{
#		printf("CControlScriptNode::AttachScript: return true [if (!pParent->DoAttachChild())] \n");
#		return true;
#	}
#
#	CSvrScrVariableMap* pValidVariableMap = GetValidVariableMap();
#	if (!pValidVariableMap)
#	{
#		printf("NULL == pVariableMap \n");
#		return false;
#	}
#
#	int nVal = pValidVariableMap->GetVariable(m_strCompareVariable)->nInteger;
#
#	printf("switch case %u \n", nVal);
#
#
#	for (CControlScriptNode* j = (CControlScriptNode*)m_childList.GetFirst(); //child are only "case"
#		j;
#		j = (CControlScriptNode *)j->GetNext())
#	{
#		DWORD dwConditionLoopCount = j->GetLoopCount();
#
#		if (pControlFactory->CanCreateControlStateLoopCountCheck(j->GetNodeIndex(), dwConditionLoopCount))
#		{
#			CControlState* pCS = pControlFactory->CreateScriptControlState(j->GetID());
#			if (!pCS)
#			{
#				printf("CControlScriptNode::AttachScript: CreateScriptControlState failed \n");
#				return false;
#			}
#
#			pCS->SetLoopCount(dwConditionLoopCount);
#			printf("GetControlStateID %u set GetControlStateID %u as parent \n", pCS->GetControlStateID(), pControlState->GetControlStateID());
#			pCS->SetParent(pControlState);
#			j->AttachScript(pCS, pControlFactory, true);
#
#			if (j->GetNodeType() == NODE_ACTION)
#			{
#				if (!pControlState->AddSubControlQueue(pCS, false))
#				{
#					ERR_LOG(LOG_SCRIPT, "AddSubControlQueue() Fail");
#					SAFE_DELETE(pCS);
#					return false;
#				}
#			}
#			else
#			{
#				ERR_LOG(LOG_SCRIPT, "invalid nodetype [%u]", j->GetNodeType());
#				return false;
#			}
#		}
#	}
#
#	return true;
#}
#
#void CWPSNodeAction_Switch::AttachCase()
#{
#}
