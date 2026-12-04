// MainFrm.h : interface of the CMainFrame class
//

#pragma once

// core
#include "NtlMath.h"

#include "PaneHost.h"
#include "ObjectPane.h"
#include "WayPointPane.h"
#include "CinematicNodePane.h"
#include "SkillPane.h"
#include "BotPane.h"
#include "PropertyPane.h"
#include "ScriptPane.h"
#include "ControlPane.h"
#include "ActorPane.h"


class CNtlSLCENode;
class CNtlSLTBCrowdController;

class CDirectionPane;
class CPropertyPane;
class CDirectionPropController;
class CDirectionPropEffect;
class CDirectionPropSound;
class CDirectionPropRefreeView;


class CMainFrame : public CFrameWndEx
{

protected: // create from serialization only
	CMainFrame();
	DECLARE_DYNCREATE(CMainFrame)

// Attributes
public:

// Operations
public:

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

	CMFCMenuBar		m_wndMenuBar;
	CMFCToolBar		m_wndToolBar;
	CMFCToolBar		m_wndEditMode;
	CMFCStatusBar	m_wndStatusBar;

	CPaneHost		m_hostControl;
	CPaneHost		m_hostSpline;
	CPaneHost		m_hostSkill;
	CPaneHost		m_hostBot;
	CPaneHost		m_hostDirection;
	CPaneHost		m_hostProperties;
	CPaneHost		m_hostScript;

	UINT			m_nThemeID;				///< ID_VIEW_THEME_* in use

	CObjectPane					m_ObjectPane;
	CSkillPane					m_SkillPane;
	CBotPane					m_BotPane;
	CDirectionPane*				m_pDirectionPane;	
	CActorPane					m_ActorPane;	
	CControlPane				m_ControlPane;
	CScriptPane					m_ScriptPane;


	// properties
	CPropertyPane				m_PropertyPane;	

	CDirectionPropController*	m_pDirectionController;
	CDirectionPropEffect*		m_pDirectionPropEffect;
	CDirectionPropSound*		m_pDirectionPropSound;
	CDirectionPropRefreeView*	m_pDirectionPropRefree;

public:

	CObjectPane*				GetObjectPane()			{ return &m_ObjectPane; }
	CSkillPane*					GetSkillPane()			{ return &m_SkillPane; }
	CBotPane*					GetBotPane()			{ return &m_BotPane; }
	CDirectionPane*				GetDirectionPane()		{ return m_pDirectionPane; }
	CPropertyPane*				GetPropertyPane()		{ return &m_PropertyPane; }
	CActorPane*					GetActorPane()			{ return &m_ActorPane; }
	CControlPane*				GetControlPane()		{ return &m_ControlPane; }
	CScriptPane*				GetScriptPane()			{ return &m_ScriptPane; }
	CDirectionPropRefreeView*	GetDirectionRefreePane() { return m_pDirectionPropRefree; }
	CDirectionPropSound*		GetDirectionSoundPane() { return m_pDirectionPropSound; }

	void						OnApplicationCreated();	///< the panes made with the frame take the tables and the lua state of the application

// Generated message map functions
protected:
	afx_msg int OnCreate(LPCREATESTRUCT lpCreateStruct);
	afx_msg void OnDestroy();
	afx_msg void OnSelchangeEditMode();	
	afx_msg void OnViewTheme(UINT nID);
	afx_msg void OnUpdateViewTheme(CCmdUI* pCmdUI);

	DECLARE_MESSAGE_MAP()
public:
	afx_msg void OnSplinemarkControlline();
public:
	afx_msg void OnSplinemarkCurveline();
public:
	afx_msg void OnSplinemarkCurverotateline();
public:
	afx_msg void OnUpdateSplinemarkControlline(CCmdUI *pCmdUI);
public:
	afx_msg void OnUpdateSplinemarkCurveline(CCmdUI *pCmdUI);
public:
	afx_msg void OnUpdateSplinemarkCurverotateline(CCmdUI *pCmdUI);
public:
	afx_msg void OnRenderviewWorldrenderOnoff();
public:
	afx_msg void OnUpdateRenderviewWorldrenderOnoff(CCmdUI *pCmdUI);
public:
	afx_msg void OnWorldChange();
	afx_msg void OnAvatrRaceClassGender();
	afx_msg void OnAvatarTeleport();
	afx_msg void OnAvatarSpeed();
	afx_msg void OnOptionSound();
	afx_msg void OnSplinemarkCurveCustomdataVisible();
	afx_msg void OnUpdateSplinemarkCurveCustomdataVisible(CCmdUI *pCmdUI);

public:
	void				SetDirectionProperty(CNtlSLTBCrowdController* pController);
	void				SetDirectionProperty(BYTE byNodeType, CNtlSLCENode* pNode);	
public:	
};