/*****************************************************************************
 *
 * File			: NtlSobMascot.h
 * Author		: Alejandro-HUB
 * Copyright	: (C)NTL
 * Date			: 2024. 11. 10
 * Abstract		: Simulation object mascot
 *****************************************************************************
 * Desc         : A summoned mascot is not a server object. The client creates
 *				  one for every player whose mascot tblidx is valid; it follows
 *				  its owner and reacts to the owner's state with the animation
 *				  set every mascot model ships with.
 *****************************************************************************/

#ifndef __NTL_SOBMASCOT_H__
#define __NTL_SOBMASCOT_H__

#include "NtlSobActor.h"
#include "NtlSLDef.h"

class CNtlSobPlayer;
class CNtlSobMascotAttr;
class CNtlSobMascotProxy;
class CNtlPLEntity;

class CNtlSobMascot : public CNtlSobActor
{
	DECLEAR_MEMORY_POOL(CNtlSobMascot, NTL_DEFAULT_MEMORY_POOL)

public:

	enum EMascotState
	{
		MASCOT_STATE_SPAWN,			///< hidden for a moment, then fades in with the appear animation
		MASCOT_STATE_IDLE,			///< hovers next to the owner's head, plays the idle variants
		MASCOT_STATE_MOVE,
		MASCOT_STATE_ACTION,		///< emotion, skill or other direct animation, does not follow
		MASCOT_STATE_SLEEP,			///< owner is sitting
	};

private:

	SERIAL_HANDLE		m_hOwner;
	EMascotState		m_eState;
	RwBool				m_bFinish;

	RwUInt32			m_uiAnimKey;
	RwBool				m_bAnimLoop;
	RwReal				m_fActionTime;			///< time a one shot animation has played
	RwReal				m_fActionLength;

	RwUInt32			m_uiOwnerStateId;
	RwV3d				m_vLastOwnerPos;
	RwReal				m_fOwnerSpeed;

	RwReal				m_fSpawnTime;
	RwBool				m_bSpawnAppear;			///< the appear animation started

	RwReal				m_fFollowTick;			///< the follow check runs twice a second

	RwReal				m_fIdleTime;
	RwReal				m_fNextIdleAction;
	RwUInt32			m_uiIdleActionCount;	///< idle variants played since the mascot stopped
	RwUInt8				m_byIdleAction;			///< idle variant playing: 0 none, 1 NML_IDLE_01, 2 NML_IDLE_02
	RwUInt8				m_byLastIdleAction;

	CNtlPLEntity*		m_pEmotionEffect;		///< GME_Mascot_* over the mascot
	RwReal				m_fEmotionEffectTime;
	RwReal				m_fBoredTime;			///< idle time, the mascot gets bored after a while

	CNtlPLEntity*		m_pSkillRangeEffect;	///< area of an auto looting skill, on the ground around the owner
	RwReal				m_fSkillRangeTime;

public:

	CNtlSobMascot();
	virtual ~CNtlSobMascot();

	virtual RwBool		Create(void);
	virtual void		Destroy(void);
	virtual void		Update(RwReal fElapsed);
	virtual void		HandleEvents(RWS::CMsg& pMsg);
	virtual RwBool		IsFinish(void) { return m_bFinish; }

	void				SetOwner(SERIAL_HANDLE hOwner) { m_hOwner = hOwner; }
	SERIAL_HANDLE		GetOwner(void) const { return m_hOwner; }

	RwBool				SetMascotTblidx(TBLIDX mascotTblidx);
	TBLIDX				GetMascotTblidx(void);

	CNtlSobMascotAttr*	GetMascotAttr(void);
	CNtlSobMascotProxy*	GetMascotProxy(void);

	/// place the mascot next to its owner, optionally playing the appear animation
	void				Spawn(RwBool bPlayAppear);

	/// play a one shot animation (emotion, skill), ignored while the owner sits or faints
	void				PlayAction(RwUInt32 uiAnimKey);

	/// play an animation for a while (looping) or once, ignored while the owner sits or faints
	void				PlayTimedAction(RwUInt32 uiAnimKey, RwBool bLoop, RwReal fLoopTime);

	/// emotion animation and effect, eMASCOT_EMOTION
	void				PlayEmotion(RwUInt8 byEmotion, TBLIDX skillTblidx);

	void				Finish(void) { m_bFinish = TRUE; }

private:

	CNtlSobPlayer*		GetOwnerPlayer(void);

	void				UpdateOwnerState(CNtlSobPlayer* pOwner);
	void				UpdateVisible(CNtlSobPlayer* pOwner);
	void				UpdateSpawn(CNtlSobPlayer* pOwner, RwReal fElapsed);
	void				UpdateAnimation(RwReal fElapsed);
	void				UpdateFollow(CNtlSobPlayer* pOwner, RwReal fElapsed);
	void				CheckFollow(CNtlSobPlayer* pOwner);
	RwBool				IsOwnerMoving(void) const;
	void				UpdateMove(CNtlSobPlayer* pOwner, RwReal fElapsed);
	void				UpdateHover(CNtlSobPlayer* pOwner, RwReal fElapsed);

	void				ChangeAnim(RwUInt32 uiAnimKey, RwBool bLoop);
	void				EnterIdle(void);
	void				StartMove(void);

	void				GetFollowPos(CNtlSobPlayer* pOwner, RwV3d& vPos);
	RwReal				GetFloatHeight(CNtlSobPlayer* pOwner);	///< height the mascot floats at next to its owner
	void				SnapToOwner(CNtlSobPlayer* pOwner);

	void				CreateEmotionEffect(RwUInt8 byEmotion);
	void				CreateSkillRangeEffect(TBLIDX skillTblidx);
	void				UpdateEffects(RwReal fElapsed);
	void				DeleteEffects(void);
	void				UpdateBored(RwReal fElapsed);
};

#endif
