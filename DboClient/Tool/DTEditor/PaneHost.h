#pragma once

#include <map>

/**
 * \ingroup DTEditor
 * \brief Docking pane that hosts the windows of the editor panes
 *
 * The panes of the editor (object tree, properties, control...) are plain windows made by the
 * frame. Attach shows one of them in the pane and hides the one it showed before, so the
 * properties pane can show the property window of whichever node is selected.
 */
class CPaneHost : public CDockablePane
{
	DECLARE_DYNAMIC(CPaneHost)

public:
	CPaneHost();

	/// the caption is the string resource of nID
	BOOL	Create(CFrameWnd* pFrame, UINT nID, const CSize& size, DWORD dwAlign);

	/// shows the window in the pane, hides the one shown before; the window is made a child of the pane
	void	Attach(CWnd* pWnd);

	/// the view of that class in the pane (made when first asked for), shown in the pane
	CView*	AttachView(CFrameWnd* pFrame, CRuntimeClass* pViewClass);

	CWnd*	GetAttached() const		{ return m_pAttached; }

protected:
	afx_msg void OnSize(UINT nType, int cx, int cy);
	DECLARE_MESSAGE_MAP()

private:
	void	Layout();

	CWnd*								m_pAttached;
	std::map<CRuntimeClass*, CView*>	m_mapViews;
};

/// a toolbar inside a pane window (not docked in the frame): flat, without gripper, commands go to the pane
BOOL	CreatePaneToolBar(CMFCToolBar& toolBar, CWnd* pPane, UINT nIDResource);

/// puts the toolbar at the top of the pane, cx wide; the height it needs
int		LayoutPaneToolBar(CMFCToolBar& toolBar, int cx);
