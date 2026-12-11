# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AIScript.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AIScript.cpp` (406 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AIScript import *  # noqa: F403 (it is fine)

#lua
from NtlLuaState import *  # noqa: F403 (it is fine)

from ServerAIScript import *  # noqa: F403 (it is fine)

from AISNodeState import *  # noqa: F403 (it is fine)
from AIScriptManager import *  # noqa: F403 (it is fine)



g_pAISLuaState = None

s_pCurScript = None
s_pCurNode = None



def GetAISLuaState() -> "CNtlLuaState":
    return g_pAISLuaState


def LuaScript_ErrorHandler_AI(pError) -> None:
    if pError == None:
        return

    fp = None

    if fopen_s(fp, "AiScriptLog.txt", "a+") != 0:
        return

    fprintf(fp, pError)
    fprintf(fp, "\n")

    fclose(fp)


def AISLua_CreateState() -> None:
    if g_pAISLuaState:
        del g_pAISLuaState
        g_pAISLuaState = None

    g_pAISLuaState = CNtlLuaState
    g_pAISLuaState.LinkErrorHandler(LuaScript_ErrorHandler_AI)


    #add functions
    g_pAISLuaState.AddFunction("Scene", luabind_AIScript_Scene)
    g_pAISLuaState.AddFunction("State", luabind_AIScript_State)
    g_pAISLuaState.AddFunction("Action", luabind_AIScript_Action)
    g_pAISLuaState.AddFunction("Condition", luabind_AIScript_Condition)
    g_pAISLuaState.AddFunction("Param", luabind_AIScript_Param)
    g_pAISLuaState.AddFunction("End", luabind_AIScript_End)


def AISLua_Setup() -> None:
    AISLua_CreateState()


def AISLua_Release() -> None:
    if g_pAISLuaState:
        del g_pAISLuaState
        g_pAISLuaState = None


def luabind_AIScript_Scene(L) -> "int":
    if not g_pAISLuaState.IsNumberArgument(1):
        print("luabind_AIScript_Scene: number 1 check fail \n")
        return False
    if not g_pAISLuaState.IsStringArgument(2):
        print("luabind_AIScript_Scene: string 2 check fail \n")
        return False
    if s_pCurScript == None:
        print("luabind_AIScript_Scene: s_pCurScript is null \n")
        return False
    if s_pCurNode:
        print("luabind_AIScript_Scene: Scene already available. [%s][%s] \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName())
        return False

    dwSceneNumber = g_pAISLuaState.GetNumberArgument(1, INVALID_DWORD)
    if dwSceneNumber == INVALID_DWORD:
        print("luabind_AIScript_Scene: Cant find scene number [%s][%s] \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName())
        return False

    lpszSceneName = g_pAISLuaState.GetStringArgument(2, None)
    if lpszSceneName == None:
        print("luabind_AIScript_Scene: Cant find scene name [%s][%s] \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName())
        return False

    pScene = CAISNodeScene(dwSceneNumber, lpszSceneName)

    if s_pCurScript.AddScene(dwSceneNumber, pScene):
        if s_pCurScript.AddScriptNode(pScene):
            s_pCurNode = pScene
            return True
    else:
        print("luabind_AIScript_Scene: Add scene fail. Scene number [%d]. [%s][%s] \n", dwSceneNumber, s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName())

    if pScene:
        del pScene

    return False


def luabind_AIScript_State(L) -> "int":
    if not g_pAISLuaState.IsStringArgument(1):
        print("luabind_AIScript_State: string 1 check fail \n")
        return False
    if s_pCurScript == None:
        print("luabind_AIScript_State: s_pCurScript is null \n")
        return False
    if s_pCurNode == None:
        print("luabind_AIScript_State: s_pCurNode is null \n")
        return False

    lpszStateName = g_pAISLuaState.GetStringArgument(1, None)
    if lpszStateName == None:
        print("luabind_AIScript_State: Cant find state name [%s][%s] \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName())
        return False

    pState = g_pAiScriptManager.GetControlScriptNodeFactory().CreateControlNodeAction(lpszStateName)
    if pState:
        if CAISNodeScene(s_pCurNode).AddState(pState):
            if s_pCurNode.AddChild(pState):
                if s_pCurScript.AddScriptNode(pState):
                    s_pCurNode = pState
                    return True
    else:
        print("luabind_AIScript_State: CreateControlNodeAction failed [%s][%s] \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName())


    if pState:
        del pState

    return False


def luabind_AIScript_Action(L) -> "int":
    if not g_pAISLuaState.IsStringArgument(1):
        print("luabind_AIScript_Action: string 1 check fail \n")
        return False
    if s_pCurScript == None:
        print("luabind_AIScript_Action: s_pCurScript is null \n")
        return False
    if s_pCurNode == None:
        print("luabind_AIScript_Action: s_pCurNode is null \n")
        return False

    lpszAction = g_pAISLuaState.GetStringArgument(1, None)
    if lpszAction == None:
        print("luabind_AIScript_Action: Cant find state name [%s][%s] \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName())
        return False

    pScriptNode = g_pAiScriptManager.GetControlScriptNodeFactory().CreateControlNodeAction(lpszAction)
    if pScriptNode:
        if s_pCurNode.AddChild(pScriptNode):
            if s_pCurScript.AddScriptNode(pScriptNode):
                s_pCurNode = pScriptNode
                return True
    else:
        print("luabind_AIScript_Action: CreateControlNodeAction failed [%s][%s] \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName())

    if pScriptNode:
        del pScriptNode

    return False


def luabind_AIScript_Condition(L) -> "int":
    if not g_pAISLuaState.IsStringArgument(1):
        print("luabind_AIScript_Condition: string 1 check fail \n")
        return False
    if s_pCurScript == None:
        print("luabind_AIScript_Condition: s_pCurScript is null \n")
        return False
    if s_pCurNode == None:
        print("luabind_AIScript_Condition: s_pCurNode is null \n")
        return False

    lpszCondition = g_pAISLuaState.GetStringArgument(1, None)
    if lpszCondition == None:
        print("luabind_AIScript_Condition: Cant read condition [%s][%s] \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName())
        return False

    pScriptNode = g_pAiScriptManager.GetControlScriptNodeFactory().CreateControlNodeCondition(lpszCondition)
    if pScriptNode:
        dwConditionLoopCount = INVALID_DWORD
        lpszConditionLoopCount = g_pAISLuaState.GetStringArgument(2, None)

        if lpszConditionLoopCount:
            dwConditionLoopCount = std.atoi(lpszConditionLoopCount)


        pScriptNode.SetLoopCount(dwConditionLoopCount)

        if s_pCurNode.AddChild(pScriptNode):
            if s_pCurScript.AddScriptNode(pScriptNode):
                s_pCurNode = pScriptNode
                return True
    else:
        print("luabind_AIScript_Condition: CreateControlNodeCondition failed [%s][%s] \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName())

    if pScriptNode:
        del pScriptNode

    return False


def luabind_AIScript_Param(L) -> "int":
    if s_pCurScript == None:
        print("luabind_AIScript_Param: s_pCurScript is null \n")
        return False
    if s_pCurNode == None:
        print("luabind_AIScript_Param: s_pCurNode is null \n")
        return False

    lpszParamName = g_pAISLuaState.GetStringArgument(1, None)
    if lpszParamName == None:
        print("luabind_AIScript_Param: Cant read param [%s][%s] \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName())
        return False

    if g_pAISLuaState.IsNumberArgument(2):
        long double ldParamValue = g_pAISLuaState.GetNumberArgument(2)

        pParamNumber = s_pCurNode.CreateControlScriptNodeParam(lpszParamName, ldParamValue)
        if not pParamNumber:
            print("%s\\%s[%d] : The script node [%s] parameter [%s] is a STRING type. \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName(), s_pCurScript.GetScriptNodeCount()-1, s_pCurNode.GetName(), lpszParamName)
            return False

        if s_pCurNode.AddParam(pParamNumber):
            return True
        else:
            print("%s\\%s[%d] : false == s_pCurNode->AddParam( %f )\n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName(), s_pCurScript.GetScriptNodeCount() - 1, ldParamValue)
            return False
    elif g_pAISLuaState.IsStringArgument(2):
        lpszValue = g_pAISLuaState.GetStringArgument(2)

        pParamString = s_pCurNode.CreateControlScriptNodeParam(lpszParamName, lpszValue)
        if not pParamString:
            print("%s\\%s[%d] : The script node [%s] parameter [%s] is not available \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName(), s_pCurScript.GetScriptNodeCount()-1, s_pCurNode.GetName(), lpszParamName)
            return False

        if s_pCurNode.AddParam(pParamString):
            return True
        else:
            print("%s\\%s[%d] : false == s_pCurNode->AddParam( %s )\n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName(), s_pCurScript.GetScriptNodeCount() - 1, lpszValue)
            return False
    else:
        print("%s\\%s[%d] : The script node [%s] parameter [%s] is not valid. No number nor string \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName(), s_pCurScript.GetScriptNodeCount() - 1, s_pCurNode.GetName(), lpszParamName)

    return False


def luabind_AIScript_End(L) -> "int":
    if s_pCurScript == None:
        print("luabind_AIScript_End: s_pCurScript is null \n")
        return False
    if s_pCurNode == None:
        print("luabind_AIScript_End: s_pCurNode is null \n")
        return False


    if s_pCurNode.IsComplete():
        print("luabind_AIScript_End: true == s_pCurNode->IsComplete() [%s][%s] \n", s_pCurScript.GetScriptManager().GetPath(), s_pCurScript.GetFileName())
        return False

    eNodeType = s_pCurNode.GetNodeType()
    if eNodeType == CControlScriptNode.NODE_STATE:
        s_pCurNode.SetComplete(True)
        s_pCurNode = None
        return 0
    elif eNodeType > CControlScriptNode.NODE_CONDITION:
        print("luabind_AIScript_End: eNodeType > CControlScriptNode::NODE_CONDITION \n")
        return 0xFFFFFFFF

    if s_pCurNode.GetParent():
        s_pCurNode.SetComplete(True)
        s_pCurNode = s_pCurNode.GetParent()
        return 0
    else:
        print("luabind_AIScript_End: s_pCurNodeSPS->GetParent() == NULL \n")
        return 0xFFFFFFFF

    return 0xFFFFFFFF
