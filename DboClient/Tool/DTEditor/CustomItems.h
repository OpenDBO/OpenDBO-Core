// CustomItems.h : property grid items only the DTEditor panes use
//
// The generic items (spin, file box, offset...) are in ToolUI/PropertyGridItems.h.

#pragma once

#include "PropertyGridItems.h"

/**
 * \ingroup DTEditor
 * \brief A button of the property grid: it is on or off and says so in its value
 *
 * A click toggles it and goes to the pane like an edit of the item, with the id of the item.
 * The panes use it to ask for a click in the world view: they read GetBool and put it off again
 * when the click came.
 */
class CCustomItemButton : public CPropertyGridItem
{
public:
	CCustomItemButton(const CString& strCaption, BOOL bFullRowButton, BOOL bValue);

	BOOL	GetBool() const			{ return m_bValue; }
	void	SetBool(BOOL bValue);

protected:
	virtual BOOL OnClickValue(UINT uiMsg, CPoint point);
	virtual BOOL OnDblClick(CPoint point);

private:
	void	Toggle();
	void	ShowValue();

	BOOL	m_bValue;
};
