# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptNode.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptNode.cpp` (483 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ControlScriptNode import *  # noqa: F403 (it is fine)
from SvrScrVariableMap import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from ControlStateEx import *  # noqa: F403 (it is fine)
from ControlStateFactory import *  # noqa: F403 (it is fine)


def __init__(self, ctrlScrNodeID, lpszName, bVariableContainer):
    lpszStr: "char" = None

    if lpszName:
        lpszStr = lpszName
    else:
        lpszStr = "no name"

    m_ctrlScrNodeID = ctrlScrNodeID
    m_strName.operator=(lpszStr)

    m_dwConditionLoopCount = INVALID_DWORD

    self.Init()

    if bVariableContainer == True:
        m_pVariableMap = CSvrScrVariableMap

        if not m_pVariableMap.Create():
            print("CControlScriptNode: failed to create CSvrScrVariableMap. [%s]\n", self.GetName())

def __del__(self):
    pass  # TODO(snake): port the rest of this



def AttachScript(self, pControlState, pControlFactory, bAttachCurrent) -> "bool":
    if bAttachCurrent:
        if GetCurrentVariableMap() and not pControlState.CreateVariableMap():
            print("CControlScriptNode::AttachScript: return false [if (GetCurrentVariableMap() && !pControlState->CreateVariableMap())] \n")
            print("GetNodeIndex() %u pControlState GetControlStateID %u \n", GetNodeIndex(), pControlState.GetControlStateID())
            return False

        pControlState.AttachControlScriptNode(self)

    if not pControlState.DoAttachChild():
        print("CControlScriptNode::AttachScript: return true [if (!pParent->DoAttachChild())] \n")
        return True

    while True:  # was: for(CControlScriptNode* j = (CControlScriptNode*)m_childList.GetFirst(); j; j = (CControlScriptNode *)j->GetNext())  TODO(snake): figure out what this loop does
        dwConditionLoopCount = j.GetLoopCount()

        if pControlFactory.CanCreateControlStateLoopCountCheck(j.GetNodeIndex(), dwConditionLoopCount):
            pCS = pControlFactory.CreateScriptControlState(j.GetID())
            if not pCS:
                print("CControlScriptNode::AttachScript: CreateScriptControlState failed \n")
                return False

            pCS.SetLoopCount(dwConditionLoopCount)
            #	ERR_LOG(LOG_SCRIPT, "'%s' set '%s' as parent. Script %u\n", pCS->GetControlStateName(), pControlState->GetControlStateName(), j->GetID());
            pCS.SetParent(pControlState)
            j.AttachScript(pCS, pControlFactory, True)

            if j.GetNodeType() == NODE_ACTION:
                if not pControlState.AddSubControlQueue(pCS, False):
                    ERR_LOG(LOG_SCRIPT, "AddSubControlQueue() Fail")
                    SAFE_DELETE(pCS)
                    return False
            elif j.GetNodeType() == NODE_CONDITION:
                if not pControlState.AddSubControlList(pCS, False):
                    ERR_LOG(LOG_SCRIPT, "AddSubControlList() Fail")
                    SAFE_DELETE(pCS)
                    return False
            else:
                ERR_LOG(LOG_SCRIPT, "invalid nodetype [%u]", j.GetNodeType())
                return False

    return True

def AddChild(self, pNode) -> "bool":
    #printf("GetControlStateID %u set GetControlStateID %u as parent \n", pNode->GetNodeIndex(), GetNodeIndex());
    m_childList.PushBack(pNode)
    pNode.SetParent(self)

    return True

def AddParam(self, paramstring) -> "bool":
    bResult: "bool" = None
    lpszName = paramstring.GetName()

    if self.FindParamterNode(lpszName):
        ERR_LOG(LOG_SCRIPT,"The script node [%s] parameter [%s] is already registered. \n", self.GetName(), lpszName)
        bResult = False
    else:
        m_paramList.PushBack(paramstring)
        paramstring.SetParent(self)

        bResult = True

    return bResult

def AddParam(self, paramnumber) -> "bool":
    bResult = False
    lpszName = paramnumber.GetName()

    if self.FindParamterNode(lpszName):
        print("The script node [%s] parameter [%s] is already registered. \n", self.GetName(), lpszName)
        bResult = False
    else:
        m_paramList.PushBack(paramnumber)
        paramnumber.SetParent(self)

        bResult = True

    return bResult


def Create(self, bVarContainer) -> "bool":
    if bVarContainer:
        pVariableMap = CSvrScrVariableMap
        if pVariableMap.Create():
            m_pVariableMap = pVariableMap
            return True
        else:
            print("CControlScriptNode::Create: m_pVariableMap->Create() FAILED ! \n")
            return False

    return True

def Destroy(self) -> None:
    SAFE_DELETE(m_pVariableMap)

    pLinkObject = None

    while True:  # was: for(pLinkObject = m_paramList.GetFirst(); pLinkObject; pLinkObject = m_paramList.GetFirst())  TODO(snake): figure out what this loop does
        m_paramList.Remove(pLinkObject)
        SAFE_DELETE(pLinkObject)


    while True:  # was: for(pLinkObject = m_childList.GetFirst(); pLinkObject; pLinkObject = m_childList.GetFirst())  TODO(snake): figure out what this loop does
        m_childList.Remove(pLinkObject)

        if pLinkObject:
            SAFE_DELETE(pLinkObject)


def CheckIntegrity(self) -> "bool":
    if CheckParameterMap():
        if CheckParameter():
            while True:  # was: for(CControlScriptNode* j = (CControlScriptNode *)m_childList.GetFirst(); j; j = (CControlScriptNode *)j->GetNext())  TODO(snake): figure out what this loop does
                if not j.CheckIntegrity():
                    return False

            return True

    return False


def FindParameterInfo(self, lpszParamName) -> "CControlScriptNode.sPARAMETER_INFO":
    j = FindParamterNode(lpszParamName)
    if j:
        info = j.GetParameterMap()

        while True:  # was: for(int i = 0;; i++)  TODO(snake): figure out what this loop does
            if not strcmp(info[i].strParamName.c_str(), lpszParamName):
                return &info[i]

            if info[i].bLastParameter:
                break

    return None


def FindParamterNode(self, lpszParamName) -> "CControlScriptNodeParam":
    j = m_paramList.GetFirst()
    while j:
        if not strcmp(j.GetName(), lpszParamName):
            return j

        j = j.GetNext()

    return None


def CreateControlScriptNodeParam(self, lpszParamName, lpszValue) -> "CControlScriptNodeParam_String":
    pParamString = None

    if not FindParameterInfo(lpszParamName):
        pParamString = CControlScriptNodeParam_String(lpszParamName, lpszValue)
        if not pParamString:
            print("CControlScriptNode::CreateControlScriptNodeParam(Number): Script nodes [%s] parameter [%s] to the object creation failed \n", self.GetName(), lpszParamName)
            pParamString = None
    else:
        print("Script nodes [%s] couldnt find parameter [%s] \n", self.GetName(), lpszParamName)
        pParamString = None

    return pParamString

def CreateControlScriptNodeParam(self, lpszParamName, number) -> "CControlScriptNodeParam_Number":
    pParamNumber: "CControlScriptNodeParam_Number" = None

    if not FindParameterInfo(lpszParamName):
        pParamNumber = CControlScriptNodeParam_Number(lpszParamName, number)
        if not pParamNumber:
            print("CControlScriptNode::CreateControlScriptNodeParam(Number): Script nodes [%s] parameter [%s] to the object creation failed \n", self.GetName(), lpszParamName)
            pParamNumber = None
    else:
        print("Script nodes[%s] does not allow the parameter [%s] \n", self.GetName(), lpszParamName)
        pParamNumber = None

    return pParamNumber


def GetChildNodeIndex(self, ctrlId) -> "DWORD":
    while True:  # was: for(CControlScriptNode* j = (CControlScriptNode *)m_childList.GetFirst(); j; j = (CControlScriptNode *)j->GetNext())  TODO(snake): figure out what this loop does
        if j.GetID() == ctrlId:
            return j.GetNodeIndex()

    return INVALID_DWORD

def GetChildNode(self, ctrlId) -> "CControlScriptNode":
    while True:  # was: for(CControlScriptNode* j = (CControlScriptNode *)m_childList.GetFirst(); j; j = (CControlScriptNode *)j->GetNext())  TODO(snake): figure out what this loop does
        if j.GetID() == ctrlId:
            return j

    return None


def GetValidVariableMap(self) -> "CSvrScrVariableMap":
    while True:  # was: for(CControlScriptNode* j = this; j; j = j->GetParent())  TODO(snake): figure out what this loop does
        if j.GetCurrentVariableMap():
            return j.GetCurrentVariableMap()

    return None


def GetVariable(self, name) -> "sSSD_VARIABLE":
    while True:  # was: for(CControlScriptNode* j = this; j; j = j->GetParent())  TODO(snake): figure out what this loop does
        if j.GetCurrentVariableMap():
            sVar = j.GetCurrentVariableMap().GetVariable(name)
            if sVar:
                return sVar

    return None


def UpdateVariable(self, name, sVariable) -> "eSSD_VARIABLE_RESULT":
    #printf("this->GetParent()->GetNodeIndex() %u \n", this->GetParent()->GetNodeIndex()); //for a weird reason this is node index 0.. should be 1 when the cur node is 2

    while True:  # was: for(CControlScriptNode* j = this; j; j = j->GetParent())  TODO(snake): figure out what this loop does
        #	printf("j->GetNodexIndex() %u j->GetName() %s \n", j->GetNodeIndex(), j->GetName()); //find out why node 2 dont have node 1 as parent..
        if j.GetCurrentVariableMap():

            eRes = j.GetCurrentVariableMap().Update(name, sVariable)

            if eRes != SSD_VARIABLE_RESULT_VARIABLE_NOT_EXIST:
                return eRes

    return SSD_VARIABLE_RESULT_VARIABLE_NOT_EXIST


const char * s_node_type_name[4] =
    "NODE_STATE",
    "NODE_ACTION",
    "NODE_CONDITION",
    "NODE_PARAM",
def GetNodeTypeName(self, eNodeType) -> "char":
    result: "char" = None

    if eNodeType < MAX_NODE_TYPE:
        result = s_node_type_name[eNodeType]
    else:
        result = "Not Defined Script Node Type"

    return result

const char * s_param_type_name[2] =
    "PARAM_NUMBER",
    "PARAM_STRING",
def GetParamTypeName(self, eParamType) -> "char":
    result: "char" = None

    if eParamType < MAX_PARAM_TYPE:
        result = s_param_type_name[eParamType]
    else:
        result = "Not Defined Script Parameter Type"

    return result


def Init(self) -> None:
    self.m_pScriptManager = None
    self.m_pScript = None
    self.m_pParent = None
    self.m_bCompleted = False
    self.m_dwNodeIndex = INVALID_DWORD
    self.m_pVariableMap = None


def CheckParameterMap(self) -> "bool":
    #CURRENTLY DISABLED BCAUSE NOT ALL NODE HAVE FUNCTION GetParameterMap TODO !!!
    return True

    # for (CControlScriptNode* j = (CControlScriptNode *)m_paramList.GetFirst();
    # j;
    # j = (CControlScriptNode *)j->GetNext())
    # {
    # CControlScriptNodeParam* pParamNode = FindParamterNode(j->GetName());
    # if (pParamNode)
    # {
    # printf("CControlScriptNode::CheckParameterMap() %s \n", j->GetName());
    # if (pParamNode->GetParameterMap()->eParamType != j->GetParameterMap()->eParamType)
    # {
    # ERR_LOG(LOG_SCRIPT, "Script node [%s] type [%s] XXXXX [%s] XXXXX [%s]", this->GetName(), j->GetName(), pParamNode->GetParamTypeName(pParamNode->GetParameterMap()->eParamType), j->GetParamTypeName(j->GetParameterMap()->eParamType));
    # return false;
    # }
    # }
    # else
    # {
    # ERR_LOG(LOG_SCRIPT, "Parameter in the script node [%s] [%s] is necessary.", this->GetName(), j->GetName());
    # return false;
    # }
    # }
    #
    #
    #
    # for (CControlScriptNode* k = (CControlScriptNode *)m_paramList.GetFirst(); ; k = (CControlScriptNode *)k->GetNext())
    # {
    # if (!k)
    # return true;
    #
    # if (!FindParameterInfo(k->GetName()))
    # break;
    # }
    #
    # return false;
