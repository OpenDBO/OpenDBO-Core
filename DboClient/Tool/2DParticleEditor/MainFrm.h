// MainFrm.h : interface of the CMainFrame class
//

#pragma once

// Panes
#include "SystemPane.h"
#include "InfomationPane.h"
#include "AttributePane.h"
#include "PropertiesPane.h"
#include "ViewDockPane.h"

class CMainFrame : public CFrameWndEx
{

protected: // create from serialization only
	CMainFrame();
	DECLARE_DYNCREATE(CMainFrame)

// Overrides
public:
	virtual BOOL PreCreateWindow(CREATESTRUCT& cs);

// Implementation
public:
	virtual ~CMainFrame();
#ifdef _DEBUG
	virtual void AssertValid() const;
	virtual void Dump(CDumpContext& dc) const;
#endif

protected:
	BOOL	CreatePanes();
	void	DockPanes();
	void	ApplyTheme(UINT nThemeID);

protected:  // control bar embedded members
	CMFCMenuBar				m_wndMenuBar;
	CMFCToolBar				m_wndToolBar;
	CMFCStatusBar			m_wndStatusBar;

	CViewDockPane			m_wndPaneInfomation;	///< mouse and resolution
	CViewDockPane			m_wndPaneSystem;		///< background picture
	CAttributePane			m_AttrPane;				///< particle groups and particles
	CPropertiesPane			m_PropertisPane;		///< the properties of the selected particle

	UINT					m_nThemeID;				///< ID_VIEW_THEME_* in use

public:
	CPropertiesPane*		GetPropertiesPane()			{ return &m_PropertisPane; }
	CAttributePane*			GetAttributePane()			{ return &m_AttrPane; }

	DECLARE_MESSAGE_MAP()

// Generated message map functions
protected:
	afx_msg int OnCreate(LPCREATESTRUCT lpCreateStruct);
	afx_msg void OnViewTheme(UINT nID);
	afx_msg void OnUpdateViewTheme(CCmdUI* pCmdUI);
};
