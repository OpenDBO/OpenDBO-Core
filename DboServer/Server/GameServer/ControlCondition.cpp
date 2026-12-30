#include "stdafx.h"
#include "ControlCondition.h"



CControlCondition::CControlCondition(int controlStateID, const char* lpszControlStateName)
: CControlStateComposite(controlStateID, lpszControlStateName)
{
}

CControlCondition::~CControlCondition()
{

}