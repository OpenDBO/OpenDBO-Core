#pragma once

class CNtlDTProp;
struct SSplineProp;

// CPropertyPane

class CPropertyPane : public CWnd
{
	DECLARE_DYNAMIC(CPropertyPane)

private:

	void			SetPropToGdi(void);
	void			SetGdiToProp(void);

	void			OnItemValueChangedGridNotify(WPARAM wParam, LPARAM lParam);
	void			OnEditChangedGridNotify(WPARAM wParam, LPARAM lParam);

public:

	CPropertyPane();
	virtual ~CPropertyPane();

	CPropertyGrid			m_PropGrid;
	CPropertyGridItem		*m_pSplineControlItem;
	CPropertyGridItem		*m_pSplineCurveItem;
	CPropertyGridItem		*m_pSplineUtilItem;
	
	// spline property gdi
	CPropertyGridItemEnum	*m_pSplineShape;
	CPropertyGridItemDouble	*m_pSplineTime;
	CPropertyGridItemNumber	*m_pSplineCtrlCnt;
	CPropertyGridItemNumber	*m_pSplineCurveDiv;
	CPropertyGridItemDouble	*m_pSplineCurveCircleRadius;
	CPropertyGridItemNumber	*m_pSplineCurveCircleCnt;
	CPropertyGridItemDouble	*m_pSplineCurveCircleHeight;

	// spline porperty util
	CPropertyGridItemBool	*m_pSplineUtilUseWorldPos;
	CPropertyGridItemBool	*m_pSplineUtilUseUniformLerp;
	CPropertyGridItemDouble	*m_pSplineUtilUniformSpeed;

	CNtlDTProp		*m_pDTProp;
	SSplineProp		*m_pSplineProp;

	void			ActiveSplineProp(CNtlDTProp *pDTProp, void *pPropData);
	void			DeActiveSplineProp(void);
	void			DeleteSplineProp(CNtlDTProp *pDTProp);
	void			RefreshSplineProp(void);
	void			RebuildProp();

	void*			GetActivePropData();	

	void			SetStandardPosition(RwV3d vPos);

protected:
	DECLARE_MESSAGE_MAP()
public:
	afx_msg int OnCreate(LPCREATESTRUCT lpCreateStruct);
public:
	afx_msg void OnSize(UINT nType, int cx, int cy);
public:
	afx_msg LRESULT OnGridNotify(WPARAM wParam, LPARAM lParam);
};


