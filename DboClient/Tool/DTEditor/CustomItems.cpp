// CustomItems.cpp : property grid items only the DTEditor panes use

#include "stdafx.h"
#include "CustomItems.h"

#ifdef _DEBUG
#define new DEBUG_NEW
#endif

CCustomItemButton::CCustomItemButton(const CString& strCaption, BOOL /*bFullRowButton*/, BOOL bValue)
: CPropertyGridItem(strCaption, bValue ? _T("On") : _T("Off"))
, m_bValue(bValue)
{
	// only a click changes it
	AllowEdit(FALSE);
}

void CCustomItemButton::SetBool(BOOL bValue)
{
	m_bValue = bValue;
	ShowValue();
}

void CCustomItemButton::ShowValue()
{
	SetString(m_bValue ? _T("On") : _T("Off"));
}

void CCustomItemButton::Toggle()
{
	m_bValue = !m_bValue;
	SetValueFromButton(m_bValue ? _T("On") : _T("Off"));
}

BOOL CCustomItemButton::OnClickValue(UINT uiMsg, CPoint point)
{
	if(uiMsg == WM_LBUTTONDOWN)
	{
		Toggle();
		return TRUE;
	}

	return CPropertyGridItem::OnClickValue(uiMsg, point);
}

BOOL CCustomItemButton::OnDblClick(CPoint /*point*/)
{
	// the second click of a double click is a click too
	Toggle();
	return TRUE;
}
