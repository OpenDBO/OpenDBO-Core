/******************************************************************************
* File			: DirectionPropSound.h
* Author		: Hong SungBock
* Copyright		: (주)NTL
* Date			: 2008. 8. 6
* Abstract		: 
*****************************************************************************
* Desc			: 사운드 연출의 속성창
*****************************************************************************/

#pragma once

struct _SWorldPickInfo;

class CNtlSLCENode;
class CNtlSLCENodeSound;

#include "CustomItems.h"

class CDirectionPropSound : public CWnd
{
	DECLARE_DYNAMIC(CDirectionPropSound)

public:
	CDirectionPropSound();
	virtual ~CDirectionPropSound();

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
	CPropertyGridItem*	m_pCategoryItem;

	// Direction type	
	CPropertyGridItemEnum*		m_pDirectionTypeItemEnum;

	// Sound play
	CPropertyGridItemEnum*		m_pChannelGroup;
	CPropertyGridItem*			m_pSoundName;
	CPropertyGridItemBool*		m_pGridItemLoop;

	// Offset
	CCustomItemButton*				m_pGridItemOffsetButton;
	CPropertyGridItemDouble*		m_pGridItemOffsetX;
	CPropertyGridItemDouble*		m_pGridItemOffsetY;
	CPropertyGridItemDouble*		m_pGridItemOffsetZ;

	bool							m_bWaitOffsetClick;

	CNtlSLCENodeSound*				m_pCurSoundData;
};
