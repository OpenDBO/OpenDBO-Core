// LegacyEngineCompat.h
//
// The editor was written against an older NTL presentation layer. The few engine concepts it still relies on
// and that no longer exist are kept here, so the editor sources stay close to the original.

#pragma once

// shadow options of an atomic: the engine only keeps an on/off flag per object now
enum EShadowOption
{
	E_SHADOW_OPTION_NONE		= 0x00,
	E_SHADOW_OPTION_TERRAIN		= 0x01,
	E_SHADOW_OPTION_OBJECT		= 0x02,
};

// object categories of the old property list. The engine property has no category anymore, every object is listed under [Etcs]
enum EObjectCategory
{
	E_OBJECT_CATEGORY_NONE = -1,
	E_OBJECT_CATEGORY_CONSTRUCTION_SHOP,
	E_OBJECT_CATEGORY_CONSTRUCTION_BUILDING,
	E_OBJECT_CATEGORY_CONSTRUCTION_WALL,
	E_OBJECT_CATEGORY_CONSTRUCTION_ROAD,
	E_OBJECT_CATEGORY_LANDSCAPE_GAME,
	E_OBJECT_CATEGORY_LANDSCAPE_LIFE,
	E_OBJECT_CATEGORY_LANDSCAPE_SIGHT,
	E_OBJECT_CATEGORY_MATTER_TOOL,
	E_OBJECT_CATEGORY_MATTER_CARRY,
	E_OBJECT_CATEGORY_NATURE_TREE,
	E_OBJECT_CATEGORY_NATURE_GRASS,
	E_OBJECT_CATEGORY_NATURE_ROCK,
	E_OBJECT_CATEGORY_NATURE_ANIMAL,
};

class CNtlPLObjectProperty;

inline EObjectCategory PlObjectGetCategory( const CNtlPLObjectProperty * )
{
	return E_OBJECT_CATEGORY_NONE;
}

inline EShadowOption PlObjectGetShadowProjectOption( CNtlPLObjectProperty * pProperty )
{
	return pProperty->GetEnableShadow() ? E_SHADOW_OPTION_TERRAIN : E_SHADOW_OPTION_NONE;
}

inline EShadowOption PlObjectGetShadowSubjectOption( CNtlPLObjectProperty * pProperty )
{
	return pProperty->GetEnableShadow() ? E_SHADOW_OPTION_TERRAIN : E_SHADOW_OPTION_NONE;
}

inline bool PlObjectHasAnimation( const CNtlPLObjectProperty * pProperty )
{
	return !pProperty->m_strAnimFileName.empty();
}

inline float PlObjectGetDefaultAnimationSpeed( const CNtlPLObjectProperty * )
{
	return 1.0f;
}

// the old engine headers pulled in these helpers
#ifndef Min
	#define Min( a, b )	( ( (a) < (b) ) ? (a) : (b) )
#endif
#ifndef Max
	#define Max( a, b )	( ( (a) > (b) ) ? (a) : (b) )
#endif
