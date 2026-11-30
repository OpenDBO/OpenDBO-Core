#pragma once

// Gui
#include "gui_particle_doc.h"
#include "PropertyGridItems.h"

// CPropertiesPane
class CPropertiesPane : public CDockablePane
{
	DECLARE_DYNAMIC(CPropertiesPane)

public:
	CPropertiesPane();
	virtual ~CPropertiesPane();

	enum	eGridCategoryId
	{
		CATEGORY_COMMON,
		CATEGORY_EMITTER,
		CATEGORY_USEAFFECTOR,
		CATEGORY_GRAVITY,
		CATEGORY_COLOR,
		CATEGORY_PATH,
	};

	enum	eGridItemId
	{
		ITEM_PARTICLE_LIFE,
		ITEM_PARTICLE_LIMIT,

		// Box 일 경우
		ITEM_EMITTER_TYPE,

		ITEM_EMITTER_POSX,
		ITEM_EMITTER_POSY,

		// Box 일 경우에만 나옴
		ITEM_EMITTER_WIDTH,
		ITEM_EMITTER_HEIGHT,

		ITEM_EMITTER_EMISSIVITY,
		ITEM_EMITTER_LIFEMIN,
		ITEM_EMITTER_LIFEMAX,
		ITEM_EMITTER_VELMIN,
		ITEM_EMITTER_VELMAX,
		ITEM_EMITTER_DIRX,
		ITEM_EMITTER_DIRY,
		ITEM_EMITTER_ANGLE,
		ITEM_EMITTER_ROTRATEMIN,
		ITEM_EMITTER_ROTRATEMAX,
		ITEM_EMITTER_SCALEMIN,
		ITEM_EMITTER_SCALEMAX,
		ITEM_EMITTER_COLORMIN,
		ITEM_EMITTER_ALPHAMIN,
		ITEM_EMITTER_COLORMAX,
		ITEM_EMITTER_ALPHAMAX,
		ITEM_EMITTER_SURFACEFILE,
		ITEM_EMITTER_SURFACENAME,

		ITEM_USEAFFECTOR_GRAVITY,
		ITEM_USEAFFECTOR_COLOR,
		ITEM_USEAFFECTOR_PATH,

		ITEM_GRAVITY_DIRX,
		ITEM_GRAVITY_DIRY,
		ITEM_GRAVITY_WEIGHT,

		ITEM_COLOR_TRANSRED,
		ITEM_COLOR_ISTRANSRED,

		ITEM_COLOR_TRANSGREEN,
		ITEM_COLOR_ISTRANSGREEN,

		ITEM_COLOR_TRANSBLUE,
		ITEM_COLOR_ISTRANSBLUE,

		ITEM_COLOR_TRANSALPHA,
		ITEM_COLOR_ISTRANSALPHA,

		ITEM_PATH_TYPE,
		ITEM_PATH_TOTALTIME,
		ITEM_PATH_CTRLNUM,
		ITEM_PATH_CURVESUBNUM,
	};

	void		Show( BOOL bShow );
		
	void		SetProperty();
	void		SetActiveProperty( gui::CParticleItem* pItem );
	void		DeActiveProperty();

protected:
	gui::CParticleItem*		m_pActiveItem;
	BOOL					m_bGridAlive;			///< the grid deletes its items with its window: none may be used after

	CPropertyGrid			m_PropGrid;

	// Categorys
	CPropertyGridItem*	m_pParticleItem;
	CPropertyGridItem*	m_pEmitterItem;
	CPropertyGridItem*	m_pUseAffectorItem;
	CPropertyGridItem*	m_pGravityItem;
	CPropertyGridItem*	m_pColorItem;
	CPropertyGridItem*	m_pPathItem;

	// Particle
	CPropertyGridItemDouble*		m_pParLifeTime;
	CPropertyGridItemNumber*		m_pParLimit; 
	
	// Emiter Point
	CPropertyGridItemEnum*		m_pEmitType;
	CPropertyGridItemNumber*		m_pEmitPosX;
	CPropertyGridItemNumber*		m_pEmitPosY;
	CPropertyGridItemNumber*		m_pEmitWidth;
	CPropertyGridItemNumber*		m_pEmitHeight;
	CPropertyGridItemNumber*		m_pEmissivity;
	CPropertyGridItemDouble*		m_pLifeMin;
	CPropertyGridItemDouble*		m_pLifeMax;
	CPropertyGridItemDouble*		m_pVelMin;
	CPropertyGridItemDouble*		m_pVelMax;
	CPropertyGridItemDouble*		m_pEmitDirX;
	CPropertyGridItemDouble*		m_pEmitDirY;
	CPropertyGridItemDouble*		m_pEmitAngle;
	CPropertyGridItemDouble*		m_pRotRateMin;
	CPropertyGridItemDouble*		m_pRotRateMax;
	CPropertyGridItemDouble*		m_pScaleMin;
	CPropertyGridItemDouble*		m_pScaleMax;
	CPropertyGridItemColor*		m_pColorMin;
	CPropertyGridItemNumber*		m_pAlphaMin;
	CPropertyGridItemColor*		m_pColorMax;
	CPropertyGridItemNumber*		m_pAlphaMax;
	CPropertyGridItem*			m_pSurfaceFile;
	CPropertyGridItem*			m_pSurfaceName;

	// Use Affector
	CPropertyGridItemBool*		m_pUseGravity;
	CPropertyGridItemBool*		m_pUseColor;
	CPropertyGridItemBool*		m_pUsePath;

	// Gravity Affector
	CPropertyGridItemDouble*		m_pGravityDirX;
	CPropertyGridItemDouble*		m_pGravityDirY;
	CPropertyGridItemNumber*		m_pGravityWeight;

	// Gravity Color
	CPropertyGridItemNumber*		m_pTransRed;
	CPropertyGridItemBool*		m_pIsTransRed;
	CPropertyGridItemNumber*		m_pTransGreen;
	CPropertyGridItemBool*		m_pIsTransGreen;
	CPropertyGridItemNumber*		m_pTransBlue;
	CPropertyGridItemBool*		m_pIsTransBlue;
	CPropertyGridItemNumber*		m_pTransAlpha;
	CPropertyGridItemBool*		m_pIsTransAlpha;

	// Path Item
	CPropertyGridItemEnum*		m_pPathType;
	CPropertyGridItemDouble*		m_pPathTime;
	CPropertyGridItemNumber*		m_pPathCtrl;
	CPropertyGridItemNumber*		m_pCurveSub;
	
protected:
	DECLARE_MESSAGE_MAP()

public:
	afx_msg int OnCreate(LPCREATESTRUCT lpCreateStruct);
	afx_msg void OnSize(UINT nType, int cx, int cy);
	afx_msg void OnDestroy();

	afx_msg LRESULT OnGridNotify(WPARAM wParam, LPARAM lParam);
};


