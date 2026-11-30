/******************************************************************************
* File			: DirectionPropController.h
* Author		: Hong SungBock
* Copyright		: (주)NTL
* Date			: 2008. 8. 7
* Abstract		: 
*****************************************************************************
* Desc			: 컨트롤러 속성창
*****************************************************************************/

#pragma once

class CNtlSLTBCrowdController;


class CDirectionPropController : public CWnd
{
	DECLARE_DYNAMIC(CDirectionPropController)

public:
	CDirectionPropController();
	virtual ~CDirectionPropController();

protected:
	DECLARE_MESSAGE_MAP()

public:
	afx_msg int OnCreate(LPCREATESTRUCT lpCreateStruct);
	afx_msg void OnSize(UINT nType, int cx, int cy);

	LRESULT OnGridNotify(WPARAM wParam, LPARAM lParam);

	void				SetProperty(CNtlSLTBCrowdController* pController);

protected:
	CPropertyGrid				m_PropGrid;
	CPropertyGridItem*	m_pCategoryItem;

	// ControllerType
	CPropertyGridItemDouble*		m_pLifeTime;
	CPropertyGridItemBool*		m_pLoop;

	// Entry position	
	CPropertyGridItemDouble*		m_pEntryPositionX;
	CPropertyGridItemDouble*		m_pEntryPositionY;
	CPropertyGridItemDouble*		m_pEntryPositionZ;

	CNtlSLTBCrowdController*		m_pCurController;
};
