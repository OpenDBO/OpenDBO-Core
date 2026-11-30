#pragma once


// CActorPane

class CActorPane : public CWnd
{
	DECLARE_DYNAMIC(CActorPane)

public:

	CActorPane();
	virtual ~CActorPane();

	UINT	m_uiSerialId;
	FLOAT	m_fPosX;
	FLOAT	m_fPosY;
	FLOAT	m_fPosZ;

	CPropertyGrid			m_PropGrid;
	CPropertyGridItem		*m_pActorHandleItem;
	CPropertyGridItem		*m_pActorPositionItem;

	CPropertyGridItemNumber	*m_pHandle;
	CPropertyGridItemDouble	*m_pPosX;
	CPropertyGridItemDouble	*m_pPosY;
	CPropertyGridItemDouble	*m_pPosZ;

	void SetActiveActor(RwUInt32 uiSerialId);
	
protected:
	DECLARE_MESSAGE_MAP()
public:
	afx_msg int OnCreate(LPCREATESTRUCT lpCreateStruct);
public:
	afx_msg void OnSize(UINT nType, int cx, int cy);
};


