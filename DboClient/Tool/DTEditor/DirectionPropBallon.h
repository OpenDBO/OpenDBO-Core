/******************************************************************************
* File			: DirectionPropBallon.h
* Author		: Hong SungBock
* Copyright		: (주)NTL
* Date			: 2008. 8. 6
* Abstract		: 
*****************************************************************************
* Desc			: 말풍선 연출의 속성창
*****************************************************************************/

#pragma once

class CNtlSLCENode;
class CNtlSLCENodeBalloon;
struct _SWorldPickInfo;

#include "CustomItems.h"

class CDirectionPropBallon : public CWnd
{
	DECLARE_DYNAMIC(CDirectionPropBallon)

	enum ePositionModifyMode
	{
		PM_START,
		PM_END,

		PM_INVALID,
	};

public:
	CDirectionPropBallon();
	virtual ~CDirectionPropBallon();

protected:
	DECLARE_MESSAGE_MAP()
public:
	afx_msg int OnCreate(LPCREATESTRUCT lpCreateStruct);
	afx_msg void OnSize(UINT nType, int cx, int cy);
	afx_msg void OnShowWindow(BOOL bShow, UINT nStatus);

	LRESULT OnGridNotify(WPARAM wParam, LPARAM lParam);

	void				SetProperty(CNtlSLCENode* pNode);
	void				SetPickInfo(_SWorldPickInfo* pPickInfo);

protected:
	CPropertyGrid				m_PropGrid;
	CPropertyGridItem*			m_pCategoryItem;

	// Direction type	
	CPropertyGridItemEnum*		m_pDirectionTypeItemEnum;

	// Ballon text table
	CPropertyGridItemNumber*		m_pGridItemTableIndex;

	// Time
	CPropertyGridItemNumber*		m_pGridItemInstanceTime;
	CPropertyGridItemNumber*		m_pGridItemLifeTime;

	// Absoluteness Position
	CCustomItemButton*				m_pGridItemStartButton;
	CPropertyGridItemNumber*		m_pGridItemPositionStartX;
	CPropertyGridItemNumber*		m_pGridItemPositionStartY;
	CPropertyGridItemNumber*		m_pGridItemPositionStartZ;
	CCustomItemButton*				m_pGridItemEndButton;
	CPropertyGridItemNumber*		m_pGridItemPositionEndX;
	CPropertyGridItemNumber*		m_pGridItemPositionEndY;
	CPropertyGridItemNumber*		m_pGridItemPositionEndZ;

	CNtlSLCENodeBalloon*			m_pCurBallonData;

	ePositionModifyMode				m_ePositionModifyMode;	
};
