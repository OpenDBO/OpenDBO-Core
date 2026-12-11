# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_guifilepaser.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_guifilepaser.cpp` (462 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_guifilepaser import *  # noqa: F403 (it is fine)
from gui_componenttokenizer import *  # noqa: F403 (it is fine)
from gui_componenttype import *  # noqa: F403 (it is fine)
from gui_componentmanager import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, filename):
    CComponentTokenizer lexer(filename)

    if not lexer.IsSuccess():
        m_strError = "[[ "+filename+" ]]"+" exist not file"
        return

    stlNAMED_COMPONENT_PAIR = std.pair<str,ComponentInfo>
    stlCompStack: "std.stack<stlNAMED_COMPONENT_PAIR>" = None
    dict stlCompEnumerator

    class EParseState(IntEnum):
        PARSE_GLOBAL = auto()  # 전체 frame
        PARSE_COMPONENT_TYPE = auto()  # component type
        PARSE_COMPONENT_NAME = auto()  # component name
        PARSE_COMPONENT = auto()  # component
        PARSE_VARIABLE_NAME = auto()  # variable name
        PARSE_VARIABLE_VALUE = auto()  # variable value

    State = PARSE_GLOBAL
    PrevState = PARSE_GLOBAL
    strComponentType: "str" = None
    strComponentName: "str" = None
    strVariableName: "str" = None
    stlVariableValue: "list" = None
    strToplevelStyle = ""

    while True:
        # determine current state by peeking the next token in the input stream
        token = lexer.PeekNextToken()
        if token == "":
            break

        pCompType = None
        match State:
            # We're in the global scope of the .gui file.
            # Look for 'style', and component declarations
            case PARSE_GLOBAL:
                if token == "style":
                    if lexer.PeekNextToken() != "=":
                        m_strError = "Missing '=' following global style-declaration"
                        return
                    PrevState = PARSE_GLOBAL
                    State = PARSE_VARIABLE_VALUE
                    strVariableName = token
            elif (pCompType = IsComponentType(token)):
                # an existing component type is being declared.
                State = PARSE_COMPONENT_TYPE
                strComponentType = token
                strComponentName = ""

                Info: "ComponentInfo" = None
                Info.type = token
                Info.pComponent = None
                Info.pComponentType = pCompType
                stlCompStack.push(stlNAMED_COMPONENT_PAIR("", Info))
            else:
                m_strError = "Syntax error"
                return
            break
            case PARSE_COMPONENT_TYPE:
                if token == "{":
                    # no-named component, create default name (button01 etc)
                    nNextID = stlCompEnumerator[strComponentType]++
                    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
                    buf = [None] * 20  # was char[20]
                    sprintf_s(buf, 20, "%d", nNextID)
                    # #else
                    buf = [None] * 20  # was char[20]
                    sprintf(buf, "%d", nNextID)
                    # #endif
                    if strlen(buf) == 1:
                        strComponentName = strComponentType+"0"+buf
                    else:
                        strComponentName = strComponentType+buf
                    stlCompStack.top().first = strComponentName

                    State = PARSE_COMPONENT
            else:
                # register component name
                if m_stlCompMap.find(token) != m_stlCompMap.end():
                    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                    buf = [None] * 1024  # was char[1024]
                    sprintf_s(buf, 1024, "Error ==>  gui component file에 동일한 이름 존재. [ %s ]",token.c_str())
                    # #else
                    buf = [None] * 1024  # was char[1024]
                    sprintf(buf, "Error ==>  gui component file에 동일한 이름 존재. [ %s ]",token.c_str())
                    # #endif
                    m_strError = buf
                    return

                strComponentName = token
                stlCompStack.top().first = strComponentName
                State = PARSE_COMPONENT_NAME
            break
            case PARSE_COMPONENT_NAME:
                if token != "{":
                    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                    buf = [None] * 1024  # was char[1024]
                    sprintf_s(buf, 1024, "Missing '{' following declaration of component '%s'", strComponentName.c_str())
                    # #else
                    buf = [None] * 1024  # was char[1024]
                    sprintf(buf, "Missing '{' following declaration of component '%s'", strComponentName.c_str())
                    # #endif
                    m_strError = buf
                    return
            State = PARSE_COMPONENT
            break
            case PARSE_COMPONENT:
                pCompType = IsComponentType(token)
                if pCompType != None:
                    # a child component is being declared inside another component
                    if stlCompStack.empty():
                        m_strError = "Internal component manager parser error"
                        return

                    Info: "ComponentInfo" = None
                    Info.type = token
                    Info.pComponent = None
                    Info.pComponentType = pCompType

                    # push component being declared onto component stack
                    stlCompStack.push(stlNAMED_COMPONENT_PAIR("", Info))
                    strComponentType = token
                    strComponentName = ""
                    State = PARSE_COMPONENT_TYPE
                elif token == "}":
                    # declaration of current component is finished

                    if stlCompStack.empty():
                        m_strError = "Found '}' outside component"
                        return
                    comp = stlCompStack.top()
                    stlCompStack.pop()

                    # assign name to component info.
                    comp.second.name = comp.first

                    # insert created component into component map
                    std.pair<dict.iterator, bool> it =
                    m_stlCompMap.insert( std.make_pair(comp.first, comp.second))

                    if not it.second:
                        m_strError = "All component names must be unique"
                        return

                    # This creation map is used to make sure that components get
                    # pointers to their parent upon creation.
                    # This map controls the ordering of component-creations using
                    # component-nesting level as sort criteria.
                    m_stlCompSortMap.insert(std.make_pair(stlCompStack.size(), &(*it.first).second))

                    if not stlCompStack.empty():
                        # the component being finalized is the child of another component
                        # add finalized component to parent's child list.
                        # frame component에 button등의 component를 child로 등록한다...
                        parent_comp = stlCompStack.top()
                        parent_comp.second.m_stlChildren.push_back(&(*it.first).second)
                    else:
                        # parsing of a global component is finished - return to global parse state
                        State = PARSE_GLOBAL
                elif token.length() == 1 and lexer.IsOperator(token[0]):
                    m_strError = "Expected variable-name or component-type"
                    return
                else:
                    # we've entered the declaration of a component option
                    PrevState = PARSE_COMPONENT
                    State = PARSE_VARIABLE_NAME
                    strVariableName = token
                    stlVariableValue.clear()
            break
            case PARSE_VARIABLE_NAME:
                if token == "=":
                    # a component option with a value is being declared
                    State = PARSE_VARIABLE_VALUE
            elif token == ";":
                # a component option without a value is being declared
                if not stlCompStack.top().second.pComponentType.HasOption(strVariableName):
                    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                    buf = [None] * 1024  # was char[1024]
                    sprintf_s(buf, 1024, "Failed to add '%s' to component of type '%s'", strVariableName.c_str(), stlCompStack.top().second.type.c_str())
                    # #else
                    buf = [None] * 1024  # was char[1024]
                    sprintf(buf, "Failed to add '%s' to component of type '%s'", strVariableName.c_str(), stlCompStack.top().second.type.c_str())
                    # #endif

                    m_strError = buf
                    return
                # #ifdef BORLAND
                stlCompStack.top().second.Options.m_stlOptions.insert(std.make_pair(str(strVariableName), str("")))
                # #else
                stlCompStack.top().second.Options.m_stlOptions.insert(std.make_pair(strVariableName, ""))
                # #endif
                strVariableName = ""
                stlVariableValue.clear()
                State = PrevState
            else:
                m_strError = "Expected '
                ' following variable declaration. File: " + filename
                return
            break
            case PARSE_VARIABLE_VALUE:
                if token != ";":
                    if token == "=":
                        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                        buf = [None] * 1024  # was char[1024]
                        sprintf_s(buf, 1024, "Error ==>  ; missing [ component name = %s , component variable = %s ]",strComponentName.c_str(),strVariableName.c_str())
                        # #else
                        buf = [None] * 1024  # was char[1024]
                        sprintf(buf, "Error ==>  ; missing [ component name = %s , component variable = %s ]",strComponentName.c_str(),strVariableName.c_str())
                        # #endif
                        m_strError = buf
                        return
                    else:
                        stlVariableValue.push_back(token)
            else:
                if stlCompStack.empty():
                    # the value declared is not a component option, but a global option value
                    m_stlGlobals.push_back(stlVARIABLE_PAIR(strVariableName, EvaluateExpression(stlVariableValue)))
                elif not stlCompStack.top().second.pComponentType.HasOption(strVariableName):
                    # unrecognized component option declared
                    variable_value_str: "str" = None
                    size_list = stlVariableValue.size()
                    it: "list.iterator" = None
                    for it in range(stlVariableValue.begin(), stlVariableValue.end()):
                        variable_value_str.append(*it)
                        size_list -= 1
                        if size_list > 0:
                            variable_value_str.append(1, ' ')
                    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                    buf = [None] * 1024  # was char[1024]
                    sprintf_s(buf, 1024, "Failed to add '%s = %s' to component of type '%s'", strVariableName.c_str(), variable_value_str.c_str(), stlCompStack.top().second.type.c_str())
                    # #else
                    buf = [None] * 1024  # was char[1024]
                    sprintf(buf, "Failed to add '%s = %s' to component of type '%s'", strVariableName.c_str(), variable_value_str.c_str(), stlCompStack.top().second.type.c_str())
                    # #endif
                    m_strError = buf
                    return
                else:
                    # add option to current component's option list
                    stlCompStack.top().second.Options.m_stlOptions.insert(std.make_pair(strVariableName, EvaluateExpression(stlVariableValue)))
                strVariableName = ""
                stlVariableValue.clear()
                State = PrevState
            break
        lexer.PopToPeek()

def EvaluateExpression(self, expression) -> "str":
    is_expression = True
    result: "str" = None
    it = expression.begin()
    while True:  # was: for(;it!=expression.end();it++)  TODO(snake): figure out what this loop does
        s = *it
        if s == "+" or s == "-" or s == "*" or s == "/" or s == "(" or s == ")":
            continue
        str = s.c_str()
        while True:  # was: for(;*str;str++)  TODO(snake): figure out what this loop does
            if (*str < '0' or *str > '9') and *str != '.':
                break
        if *str:
            is_expression = False
            break

    if not is_expression:
        return ConcatenateStringlist(expression)

    #
    # Please note:
    # This expression evaluation function is NOT FINISHED!
    # This is a totally basic no-operator-precedence implementation
    # that disregards paranthesis and just plain sucks, but
    # I don't have the willpower to complete it - someone else feel free :-)

    op = 0
    result_val = 0.0
    for it in range(expression.begin(), expression.end()):
        s = *it
        if s == "+":
            op = 0
        elif s == "-":
            op = 1
        elif s == "*":
            op = 2
        elif s == "/":
            op = 3
        elif s == "(" or s == ")":
            continue
        else:
            if op == -1:
                assert(0 and "Could not evaluate expresstion")
            val = atof(s.c_str())
            match op:
                case 0:
                    result_val += val
                break
                case 1:
                    result_val -= val
                break
                case 2:
                    result_val *= val
                break
                case 3:
                    result_val /= val
                break
                case _:
                    result_val = val
                break
            op = -1


    str: "str" = None
    buf = [None] * 20  # was char[20]

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s(buf, 20, "%.2f",result_val)
    # #else
    sprintf(buf, "%.2f",result_val)
    # #endif

    #	int nRVal = (int)(result_val+0.5);
    #
    ##if defined(_MSC_VER) && (_MSC_VER >= 1400)
    #	sprintf_s(buf, 20, "%d",nRVal);
    ##else
    #	sprintf(buf, "%d",nRVal);
    ##endif

    str = buf
    return str

def ConcatenateStringlist(self, expression) -> "str":
    result: "str" = None
    size_list = expression.size()
    it: "list.iterator" = None
    for it in range(expression.begin(), expression.end()):
        result.append(*it)
        size_list -= 1
        if size_list > 0:
            result.append(1, ' ')
    return result


def IsComponentType(self, token) -> "CComponentType":
    dict.iterator it
    it = CComponentManager.m_stlCompType.find(token)
    if it == CComponentManager.m_stlCompType.end():
        return None

    return (*it).second

def ReadError(self, strError) -> "VOID":
    strError = m_strError



END_GUI
