# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSScript.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TQSScript.cpp` (403 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TQSScript import *  # noqa: F403 (it is fine)

#lua
from NtlLuaState import *  # noqa: F403 (it is fine)

from ServerTimeQuestScript import *  # noqa: F403 (it is fine)
from TimeQuestScriptManager import *  # noqa: F403 (it is fine)

from TQSNodeGameBegin import *  # noqa: F403 (it is fine)
from TQSNodeGameEnd import *  # noqa: F403 (it is fine)



g_pTQSLuaState = None


s_pCurScriptTQS = None
s_pCurNodeTQS = None


def GetTQSLuaState() -> "CNtlLuaState":
    return g_pTQSLuaState


def LuaScript_ErrorHandler_TQS(pError) -> None:
    if pError == None:
        return

    fp = None

    if fopen_s(fp, "TimeQuestScriptLog.txt", "a+") != 0:
        return

    fprintf(fp, pError)
    fprintf(fp, "\n")

    fclose(fp)


def TQSLua_CreateState() -> None:
    if g_pTQSLuaState:
        del g_pTQSLuaState
        g_pTQSLuaState = None

    g_pTQSLuaState = CNtlLuaState
    g_pTQSLuaState.LinkErrorHandler(LuaScript_ErrorHandler_TQS)


    #add functions
    g_pTQSLuaState.AddFunction("GameBegin", luabind_TimeQuestScript_GameBegin)
    g_pTQSLuaState.AddFunction("GameEnd", luabind_TimeQuestScript_GameEnd)
    g_pTQSLuaState.AddFunction("GameStage", luabind_TimeQuestScript_GameStage)
    g_pTQSLuaState.AddFunction("Action", luabind_TimeQuestScript_Action)
    g_pTQSLuaState.AddFunction("Condition", luabind_TimeQuestScript_Condition)
    g_pTQSLuaState.AddFunction("Param", luabind_TimeQuestScript_Param)
    g_pTQSLuaState.AddFunction("End", luabind_TimeQuestScript_End)


def TQSLua_Setup() -> None:
    TQSLua_CreateState()


def TQSLua_Release() -> None:
    if g_pTQSLuaState:
        del g_pTQSLuaState
        g_pTQSLuaState = None


def luabind_TimeQuestScript_GameBegin(L) -> "int":
    if s_pCurScriptTQS == None:
        print("luabind_TimeQuestScript_GameBegin: s_pCurScriptTQS is null \n")
        return False
    if s_pCurNodeTQS:
        print("luabind_TimeQuestScript_GameBegin: node is not finished. NodeCount %u [%s][%s] \n", s_pCurScriptTQS.GetScriptNodeCount(), s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName())
        return False

    pStage = CTQSNodeGameBegin

    if s_pCurScriptTQS.AddStage(0, pStage):
        if s_pCurScriptTQS.AddScriptNode(pStage):
            pStage.Create()

            s_pCurNodeTQS = pStage
            return True
    else:
        print("luabind_TimeQuestScript_GameBegin: Add gamebegin fail. [%s][%s] \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName())

    if pStage:
        del pStage

    return False


def luabind_TimeQuestScript_GameEnd(L) -> "int":
    #Game end = last stage

    if s_pCurScriptTQS == None:
        print("luabind_TimeQuestScript_GameEnd: s_pCurScript is null \n")
        return False
    if s_pCurNodeTQS:
        print("luabind_TimeQuestScript_GameEnd: s_pCurNode is not null. Previous node not end \n")
        return False


    pStage = CTQSNodeGameEnd

    if s_pCurScriptTQS.AddStage(INVALID_BYTE, pStage):
        if s_pCurScriptTQS.AddScriptNode(pStage):
            pStage.Create()

            s_pCurNodeTQS = pStage
            return True
    else:
        print("luabind_TimeQuestScript_GameBegin: Add gameend fail. [%s][%s] \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName())

    if pStage:
        del pStage

    return False


def luabind_TimeQuestScript_GameStage(L) -> "int":
    if s_pCurScriptTQS == None:
        print("luabind_TimeQuestScript_GameStage: s_pCurScript is null \n")
        return False
    if s_pCurNodeTQS:
        print("luabind_TimeQuestScript_GameStage: Stage %u already available. [%s][%s] \n", s_pCurScriptTQS.GetScriptNodeCount(), s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName())
        return False

    dwStageNumber = g_pTQSLuaState.GetNumberArgument(1, INVALID_DWORD)
    if dwStageNumber == INVALID_DWORD:
        print("luabind_TimeQuestScript_GameStage: Cant find stage number [%s][%s] \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName())
        return False

    pStage = CTQSNodeGameStage(dwStageNumber)

    if s_pCurScriptTQS.AddStage(dwStageNumber, pStage):
        if s_pCurScriptTQS.AddScriptNode(pStage):
            pStage.Create()

            s_pCurNodeTQS = pStage
            return True
    else:
        print("luabind_TimeQuestScript_GameStage: Add gameend fail. [%s][%s] \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName())

    if pStage:
        del pStage

    return False


def luabind_TimeQuestScript_Action(L) -> "int":
    if not g_pTQSLuaState.IsStringArgument(1):
        print("luabind_TimeQuestScript_Action: string 1 check fail \n")
        return False
    if s_pCurScriptTQS == None:
        print("luabind_TimeQuestScript_Action: s_pCurScriptTQS is null \n")
        return False
    if s_pCurNodeTQS == None:
        print("luabind_TimeQuestScript_Action: s_pCurNodeTQS is null \n")
        return False

    lpszAction = g_pTQSLuaState.GetStringArgument(1, None)
    if lpszAction == None:
        print("luabind_TimeQuestScript_Action: Cant find state name [%s][%s] \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName())
        return False

    pScriptNode = g_pTimeQuestScriptManager.GetControlScriptNodeFactory().CreateControlNodeAction(lpszAction)
    if pScriptNode:
        if s_pCurNodeTQS.AddChild(pScriptNode):
            if s_pCurScriptTQS.AddScriptNode(pScriptNode):
                s_pCurNodeTQS = pScriptNode
                return True
    else:
        print("luabind_TimeQuestScript_Action: CreateControlNodeAction failed [%s][%s] \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName())

    if pScriptNode:
        del pScriptNode

    return False

def luabind_TimeQuestScript_Condition(L) -> "int":
    if not g_pTQSLuaState.IsStringArgument(1):
        print("luabind_TimeQuestScript_Condition: string 1 check fail \n")
        return False
    if s_pCurScriptTQS == None:
        print("luabind_TimeQuestScript_Condition: s_pCurScript is null \n")
        return False
    if s_pCurNodeTQS == None:
        print("luabind_TimeQuestScript_Condition: s_pCurNode is null \n")
        return False

    lpszCondition = g_pTQSLuaState.GetStringArgument(1, None)
    if lpszCondition == None:
        print("luabind_TimeQuestScript_Condition: Cant read condition [%s][%s] \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName())
        return False

    pScriptNode = g_pTimeQuestScriptManager.GetControlScriptNodeFactory().CreateControlNodeCondition(lpszCondition)
    if pScriptNode:
        if s_pCurNodeTQS.AddChild(pScriptNode):
            if s_pCurScriptTQS.AddScriptNode(pScriptNode):
                s_pCurNodeTQS = pScriptNode
                return True
    else:
        print("luabind_TimeQuestScript_Condition: CreateControlNodeCondition failed [%s][%s] \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName())

    if pScriptNode:
        del pScriptNode

    return False

def luabind_TimeQuestScript_Param(L) -> "int":
    if s_pCurScriptTQS == None:
        print("luabind_TimeQuestScript_Param: s_pCurScriptTQS is null \n")
        return False
    if s_pCurNodeTQS == None:
        print("luabind_TimeQuestScript_Param: s_pCurNodeTQS is null \n")
        return False

    lpszParamName = g_pTQSLuaState.GetStringArgument(1, None)
    if lpszParamName == None:
        print("luabind_TimeQuestScript_Param: Cant read param [%s][%s] \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName())
        return False

    if g_pTQSLuaState.IsNumberArgument(2):
        long double ldParamValue = g_pTQSLuaState.GetNumberArgument(2)

        pParamNumber = s_pCurNodeTQS.CreateControlScriptNodeParam(lpszParamName, ldParamValue)
        if not pParamNumber:
            print("%s\\%s[%d] : The script node [%s] parameter [%s] is a STRING type. \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName(), s_pCurScriptTQS.GetScriptNodeCount() - 1, s_pCurNodeTQS.GetName(), lpszParamName)
            return False

        if s_pCurNodeTQS.AddParam(pParamNumber):
            return True
        else:
            print("%s\\%s[%d] : false == s_pCurNodeTQS->AddParam( %f )\n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName(), s_pCurScriptTQS.GetScriptNodeCount() - 1, ldParamValue)
            return False
    elif g_pTQSLuaState.IsStringArgument(2):
        lpszValue = g_pTQSLuaState.GetStringArgument(2)

        pParamString = s_pCurNodeTQS.CreateControlScriptNodeParam(lpszParamName, lpszValue)
        if not pParamString:
            print("%s\\%s[%d] : The script node [%s] parameter [%s] is not available \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName(), s_pCurScriptTQS.GetScriptNodeCount() - 1, s_pCurNodeTQS.GetName(), lpszParamName)
            return False

        if s_pCurNodeTQS.AddParam(pParamString):
            return True
        else:
            print("%s\\%s[%d] : false == s_pCurNodeTQS->AddParam( %s )\n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName(), s_pCurScriptTQS.GetScriptNodeCount() - 1, lpszValue)
            return False
    else:
        print("%s\\%s[%d] : The script node [%s] parameter [%s] is not valid. No number nor string \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName(), s_pCurScriptTQS.GetScriptNodeCount() - 1, s_pCurNodeTQS.GetName(), lpszParamName)

    return False

def luabind_TimeQuestScript_End(L) -> "int":
    if s_pCurScriptTQS == None:
        print("luabind_TimeQuestScript_End: s_pCurScript is null \n")
        return 0xFFFFFFFF
    if s_pCurNodeTQS == None:
        print("luabind_TimeQuestScript_End: s_pCurNode is null \n")
        return 0xFFFFFFFF


    if s_pCurNodeTQS.IsComplete():
        print("luabind_TimeQuestScript_End: true == s_pCurNodeTQS->IsComplete() [%s][%s] \n", s_pCurScriptTQS.GetScriptManager().GetPath(), s_pCurScriptTQS.GetFileName())
        return False

    eNodeType = s_pCurNodeTQS.GetNodeType()
    if eNodeType == CControlScriptNode.NODE_STATE:
        s_pCurNodeTQS.SetComplete(True)
        s_pCurNodeTQS = None
        return 0

    if eNodeType <= CControlScriptNode.NODE_STATE or eNodeType > CControlScriptNode.NODE_CONDITION:
        print("luabind_TimeQuestScript_End: eNodeType > CControlScriptNode::NODE_CONDITION \n")
        return 0

    if s_pCurNodeTQS.GetParent():
        s_pCurNodeTQS.SetComplete(True)
        s_pCurNodeTQS = s_pCurNodeTQS.GetParent()
        return 0
    else:
        print("luabind_TimeQuestScript_End: s_pCurNodeSPS->GetParent() == NULL \n")
        return 0xFFFFFFFF

    return 0xFFFFFFFF
