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

class CNtlPLObjectProperty;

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
