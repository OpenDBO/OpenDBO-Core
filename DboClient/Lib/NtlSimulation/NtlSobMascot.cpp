#include "precomp_ntlsimulation.h"
#include "NtlSobMascot.h"

// shared
#include "GraphicDataTable.h"
#include "TableContainer.h"
#include "SkillTable.h"
#include "SystemEffectTable.h"
#include "NtlMascot.h"

// core
#include "NtlDebug.h"
#include "NtlMath.h"

// presentation
#include "NtlPLEntity.h"
#include "NtlPLSceneManager.h"
#include "NtlCharacterData.h"

// simulation
#include "NtlSLLogic.h"
#include "NtlSLLogicDef.h"
#include "NtlSLApi.h"
#include "NtlSLEvent.h"
#include "NtlSobManager.h"
#include "NtlSobPlayer.h"
#include "NtlFSMDef.h"
#include "NtlSobMascotAttr.h"
#include "NtlSobMascotProxy.h"

namespace
{
	// follow, tw CNtlFSMAutoTraceOwnerCmdAI
	const RwReal MASCOT_FOLLOW_SIDE			= 0.5f;		///< tw: offset to the right of the owner
	const RwReal MASCOT_FOLLOW_BACK			= 0.5f;		///< tw: offset behind the owner
	const RwReal MASCOT_FOLLOW_TICK			= 0.5f;		///< tw: the owner distance is checked this often
	const RwReal MASCOT_FOLLOW_DIST			= 1.6f;		///< tw: further from the owner than this the mascot moves
	const RwReal MASCOT_TELEPORT_DIST		= 12.0f;	///< tw: further than this the mascot is put back near its owner
	const RwReal MASCOT_TELEPORT_FAR_DIST	= 24.0f;
	const RwReal MASCOT_TELEPORT_FAR_GAP	= 8.0f;		///< tw: distance to the owner after a teleport from further than 24 m
	const RwReal MASCOT_TELEPORT_NEAR_GAP	= 1.0f;
	const RwReal MASCOT_FLOAT_RATIO			= 1.05f;	///< tw: floats at this share of the owner's model height
	const RwReal MASCOT_FLOAT_DEFAULT		= 1.4f;		///< used while the owner model is not loaded

	// move, tw CNtlBehaviorMascotMove
	const RwReal MASCOT_MOVE_SPEED			= 5.0f;		///< tw: run speed, also the speed the run animation plays at 1.0
	const RwReal MASCOT_MOVE_BRAKE			= 3.0f;		///< slows down to this times the distance left
	const RwReal MASCOT_MOVE_MIN_SPEED		= 1.0f;
	const RwReal MASCOT_MOVE_CATCH_UP_DIST	= 4.0f;		///< further behind than this the mascot runs faster than its owner
	const RwReal MASCOT_MOVE_CATCH_UP		= 1.3f;
	const RwReal MASCOT_OWNER_MOVING_SPEED	= 0.5f;		///< the owner moves faster than this

	// idle, tw CNtlBehaviorMascotIdle
	const RwReal MASCOT_HOVER_RADIUS		= 1.0f;		///< tw: stays this far from the point over the owner's head
	const RwReal MASCOT_HOVER_SPEED			= 5.0f;
	const RwReal MASCOT_IDLE_ACTION_TIME[] = { 38.6f, 10.0f, 8.7f, 12.8f, 17.0f, 23.7f, 30.8f, 33.5f };	///< tw: time between the idle variants

	// spawn, tw CNtlBehaviorMascotSpawn
	const RwReal MASCOT_SPAWN_HIDE_TIME		= 1.0f;		///< tw: hidden this long before the appear animation
	const RwReal MASCOT_SPAWN_FADE_TIME		= 1.0f;		///< tw: fades in this long with the appear animation

	const RwReal MASCOT_EMOTION_EFFECT_TIME	= 5.0f;		///< tw: an emotion effect stays this long
	const RwReal MASCOT_EMOTION_TIME		= 2.0f;		///< tw: a looping emotion animation plays this long
	const RwReal MASCOT_WORRY_TIME			= 150.0f;
	const RwReal MASCOT_BORED_TIME			= 180.0f;	///< tw: idle this long the mascot shows it is bored
	const RwReal MASCOT_SKILL_RANGE_TIME	= 1.0f;		///< tw: the auto looting area is shown this long
	const RwChar* const MASCOT_EFFECT_SKILL_RANGE	= "GME_ATTACK_RANGE";

	const RwChar* const MASCOT_EMOTION_EFFECT[] =
	{
		"GME_Mascot_Worry",
		"GME_Mascot_Respect",
		"GME_Mascot_Wonder",
		"GME_Mascot_Cheer",
		"GME_Mascot_Disappointment",
		"GME_Mascot_Hooray",
		"GME_Mascot_Bored",
		"GME_Mascot_Miss",
	};
	static_assert(_countof(MASCOT_EMOTION_EFFECT) == MASCOT_EMOTION_EFFECT_COUNT, "one effect per eMASCOT_EMOTION below MASCOT_EMOTION_SKILL");

	RwBool IsOwnerFainting(RwUInt32 uiStateId)
	{
		return uiStateId == NTL_FSMSID_FAINTING || uiStateId == NTL_FSMSID_DIE;
	}

	RwBool IsOwnerSitting(RwUInt32 uiStateId)
	{
		return uiStateId == NTL_FSMSID_SITDOWN || uiStateId == NTL_FSMSID_SIT;
	}

	RwBool IsOwnerHidden(RwUInt32 uiStateId)
	{
		return uiStateId == NTL_FSMSID_TELEPORT || uiStateId == NTL_FSMSID_ONBUS || uiStateId == NTL_FSMSID_DESPAWN;
	}
}

DEFINITION_MEMORY_POOL(CNtlSobMascot)

CNtlSobMascot::CNtlSobMascot()
{
	m_hOwner = INVALID_SERIAL_ID;
	m_eState = MASCOT_STATE_IDLE;
	m_bFinish = FALSE;

	m_uiAnimKey = INVALID_GRAPHIC_ANIMATION_ID;
	m_bAnimLoop = TRUE;
	m_fActionTime = 0.0f;
	m_fActionLength = 0.0f;

	m_uiOwnerStateId = NTL_FSMSID_INVALID;
	CNtlMath::MathRwV3dAssign(&m_vLastOwnerPos, 0.0f, 0.0f, 0.0f);
	m_fOwnerSpeed = 0.0f;

	m_fSpawnTime = 0.0f;
	m_bSpawnAppear = FALSE;

	m_fFollowTick = 0.0f;

	m_fIdleTime = 0.0f;
	m_fNextIdleAction = MASCOT_IDLE_ACTION_TIME[0];
	m_uiIdleActionCount = 0;
	m_byIdleAction = 0;
	m_byLastIdleAction = 0;

	m_pEmotionEffect = NULL;
	m_fEmotionEffectTime = 0.0f;
	m_fBoredTime = 0.0f;

	m_pSkillRangeEffect = NULL;
	m_fSkillRangeTime = 0.0f;

	// a mascot is decoration: no targeting, no lua, no collision
	SetFlags(SLFLAG_ADD_UPDATE | SLFLAG_NOT_TARGETED | SLFLAG_NOT_HIGHLIGHTED | SLFLAG_NOT_WORLD_HEIGHT_CHECK);
	SetActorFlags(SLFLAG_ACTOR_HAVE_LIFE);
}

CNtlSobMascot::~CNtlSobMascot()
{
}

RwBool CNtlSobMascot::Create(void)
{
	NTL_FUNCTION("CNtlSobMascot::Create");

	m_pSobProxy = NTL_NEW CNtlSobMascotProxy;
	m_pSobProxy->Create(0);
	m_pSobProxy->SetSobObj(this);

	if (!CNtlSobActor::Create())
		NTL_RETURN(FALSE);

	SetClassName(SLCLASS_NAME_MASCOT);

	NTL_RETURN(TRUE);
}

void CNtlSobMascot::Destroy(void)
{
	DeleteEffects();

	CNtlSobActor::Destroy();
}

CNtlSobMascotAttr* CNtlSobMascot::GetMascotAttr(void)
{
	return reinterpret_cast<CNtlSobMascotAttr*>(GetSobAttr());
}

CNtlSobMascotProxy* CNtlSobMascot::GetMascotProxy(void)
{
	return reinterpret_cast<CNtlSobMascotProxy*>(GetSobProxy());
}

RwBool CNtlSobMascot::SetMascotTblidx(TBLIDX mascotTblidx)
{
	CNtlSobMascotAttr* pAttr = GetMascotAttr();
	if (pAttr == NULL || !pAttr->SetMascotTblidx(mascotTblidx))
		return FALSE;

	if (!GetMascotProxy()->CreatePLEntity(pAttr->GetModelName()))
		return FALSE;

	m_uiAnimKey = INVALID_GRAPHIC_ANIMATION_ID;
	return TRUE;
}

TBLIDX CNtlSobMascot::GetMascotTblidx(void)
{
	CNtlSobMascotAttr* pAttr = GetMascotAttr();
	return pAttr ? pAttr->GetMascotTblidx() : INVALID_TBLIDX;
}

CNtlSobPlayer* CNtlSobMascot::GetOwnerPlayer(void)
{
	CNtlSob* pSob = GetNtlSobManager()->GetSobObject(m_hOwner);
	if (pSob == NULL)
		return NULL;

	if (pSob->GetClassID() != SLCLASS_PLAYER && pSob->GetClassID() != SLCLASS_AVATAR)
		return NULL;

	return reinterpret_cast<CNtlSobPlayer*>(pSob);
}

void CNtlSobMascot::Spawn(RwBool bPlayAppear)
{
	CNtlSobPlayer* pOwner = GetOwnerPlayer();
	if (pOwner)
		SnapToOwner(pOwner);

	// the owner state is picked up as new, a sitting owner puts the mascot to sleep
	m_uiOwnerStateId = NTL_FSMSID_INVALID;

	if (bPlayAppear && GetSobProxy()->IsExistBaseAnimation(NML_SPAWN))
	{
		// tw: hidden for a second, then the appear animation fades in; the animation plays the
		// P_MCT_APPEAR effect itself. The owner state is picked up when the spawn ends.
		m_eState = MASCOT_STATE_SPAWN;
		m_fSpawnTime = 0.0f;
		m_bSpawnAppear = FALSE;
		GetSobProxy()->EnableVisible(FALSE);
		return;
	}

	EnterIdle();

	if (pOwner)
		UpdateOwnerState(pOwner);
}

void CNtlSobMascot::PlayAction(RwUInt32 uiAnimKey)
{
	if (m_eState == MASCOT_STATE_SPAWN || m_eState == MASCOT_STATE_SLEEP)
		return;

	if (!GetSobProxy()->IsExistBaseAnimation(uiAnimKey))
		return;

	m_eState = MASCOT_STATE_ACTION;
	ChangeAnim(uiAnimKey, FALSE);
}

void CNtlSobMascot::PlayTimedAction(RwUInt32 uiAnimKey, RwBool bLoop, RwReal fLoopTime)
{
	if (!bLoop)
	{
		PlayAction(uiAnimKey);
		return;
	}

	if (m_eState == MASCOT_STATE_SPAWN || m_eState == MASCOT_STATE_SLEEP)
		return;

	if (!GetSobProxy()->IsExistBaseAnimation(uiAnimKey))
		return;

	m_eState = MASCOT_STATE_ACTION;
	ChangeAnim(uiAnimKey, TRUE);

	m_fActionTime = 0.0f;
	m_fActionLength = fLoopTime > 0.0f ? fLoopTime : MASCOT_EMOTION_TIME;
}

void CNtlSobMascot::PlayEmotion(RwUInt8 byEmotion, TBLIDX skillTblidx)
{
	switch (byEmotion)
	{
	case MASCOT_EMOTION_WORRY:
		{
			// tw: lies down over its fainted owner
			CNtlSobPlayer* pOwner = GetOwnerPlayer();
			if (pOwner && m_eState != MASCOT_STATE_SPAWN && m_eState != MASCOT_STATE_SLEEP)
			{
				RwV3d vPos = pOwner->GetPosition();
				vPos.y = GetFloatHeight(pOwner);
				SetPosition(&vPos);
			}

			PlayTimedAction(FAINTING, TRUE, MASCOT_WORRY_TIME);
			break;
		}
	case MASCOT_EMOTION_RESPECT:
	case MASCOT_EMOTION_WONDER:
	case MASCOT_EMOTION_CHEER:
	case MASCOT_EMOTION_HOORAY:
		PlayAction(SOC_HAPPY);
		break;
	case MASCOT_EMOTION_DISAPPOINTMENT:
	case MASCOT_EMOTION_MISS:
		PlayAction(SOC_SAD);
		break;
	case MASCOT_EMOTION_BORED:
		PlayTimedAction(SOC_CONFUSION, TRUE, MASCOT_EMOTION_TIME);
		break;
	case MASCOT_EMOTION_SKILL:
		{
			// mascot skills cast with the SKILL_ animations of the mascot model
			RwUInt32 uiAnimKey = SKILL_ANIMATION_START;

			sSKILL_TBLDAT* pSkillTbl = (sSKILL_TBLDAT*)API_GetTableContainer()->GetSkillTable()->FindData(skillTblidx);
			if (pSkillTbl && pSkillTbl->wAction_Animation_Index >= SKILL_ANIMATION_START && pSkillTbl->wAction_Animation_Index < SKILL_ANIMATION_END)
				uiAnimKey = pSkillTbl->wAction_Animation_Index;

			PlayAction(uiAnimKey);
			CreateSkillRangeEffect(skillTblidx);
			break;
		}
	default:
		return;
	}

	if (byEmotion < MASCOT_EMOTION_EFFECT_COUNT)
		CreateEmotionEffect(byEmotion);
}

void CNtlSobMascot::HandleEvents(RWS::CMsg& pMsg)
{
	if (pMsg.Id == g_EventSobAnimPlay)
	{
		SNtlEventSobAnimPlay* pAnimPlay = reinterpret_cast<SNtlEventSobAnimPlay*>(pMsg.pData);
		PlayTimedAction(pAnimPlay->uiAnimId, pAnimPlay->bTimeLoop, pAnimPlay->fLoopTime);
		return;
	}

	if (pMsg.Id == g_EventSobMascotEmotion)
	{
		SNtlEventSobMascotEmotion* pEmotion = reinterpret_cast<SNtlEventSobMascotEmotion*>(pMsg.pData);
		PlayEmotion(pEmotion->byEmotion, pEmotion->skillTblidx);
		return;
	}

	CNtlSobActor::HandleEvents(pMsg);
}

void CNtlSobMascot::Update(RwReal fElapsed)
{
	if (m_bFinish)
		return;

	UpdateEffects(fElapsed);

	// gone with an owner that left our view
	CNtlSobPlayer* pOwner = GetOwnerPlayer();
	if (pOwner == NULL)
	{
		m_bFinish = TRUE;
		return;
	}

	// the owner tells us we were dismissed by dropping our handle; tw removes it at once
	if (pOwner->GetMascotSerial() != GetSerialID())
	{
		m_bFinish = TRUE;
		return;
	}

	if (m_eState == MASCOT_STATE_SPAWN)
	{
		UpdateSpawn(pOwner, fElapsed);
		CNtlSobActor::Update(fElapsed);
		return;
	}

	UpdateOwnerState(pOwner);
	UpdateVisible(pOwner);
	UpdateFollow(pOwner, fElapsed);
	UpdateAnimation(fElapsed);
	UpdateBored(fElapsed);

	CNtlSobActor::Update(fElapsed);
}

void CNtlSobMascot::UpdateOwnerState(CNtlSobPlayer* pOwner)
{
	RwUInt32 uiStateId = Logic_GetActorStateId(pOwner);
	if (uiStateId == m_uiOwnerStateId)
		return;

	RwUInt32 uiOldStateId = m_uiOwnerStateId;
	m_uiOwnerStateId = uiStateId;

	// the worry emotion of a fainted owner ends when the owner gets back up
	if (IsOwnerFainting(uiOldStateId) && !IsOwnerFainting(uiStateId) && m_eState == MASCOT_STATE_ACTION && m_uiAnimKey == FAINTING)
		EnterIdle();

	// tw: sleeps with the TRIGGER_0 animation while the owner sits
	if (IsOwnerSitting(uiStateId))
	{
		if (m_eState != MASCOT_STATE_SLEEP && GetSobProxy()->IsExistBaseAnimation(PC_TRIGGER_ANIMATION_START))
		{
			m_eState = MASCOT_STATE_SLEEP;
			ChangeAnim(PC_TRIGGER_ANIMATION_START, TRUE);
		}
		return;
	}

	if (m_eState == MASCOT_STATE_SLEEP)
		EnterIdle();
}

void CNtlSobMascot::UpdateVisible(CNtlSobPlayer* pOwner)
{
	CNtlSobProxy* pOwnerProxy = pOwner->GetSobProxy();
	CNtlPLEntity* pOwnerEntity = pOwnerProxy ? pOwnerProxy->GetPLMainEntity() : NULL;

	RwBool bVisible = pOwnerEntity != NULL
		&& pOwnerEntity->IsVisible()
		&& pOwnerProxy->IsProxySystemVisible()
		&& !IsOwnerHidden(m_uiOwnerStateId);

	GetSobProxy()->EnableVisible(bVisible);
}

void CNtlSobMascot::UpdateSpawn(CNtlSobPlayer* pOwner, RwReal fElapsed)
{
	// tw: stays where it was created, at the float height
	RwV3d vPos = GetPosition();
	vPos.y = GetFloatHeight(pOwner);
	SetPosition(&vPos);

	m_fSpawnTime += fElapsed;
	if (m_fSpawnTime < MASCOT_SPAWN_HIDE_TIME)
		return;

	if (!m_bSpawnAppear)
	{
		m_bSpawnAppear = TRUE;
		ChangeAnim(NML_SPAWN, FALSE);
		GetSobProxy()->SetAlpha(0);
	}

	UpdateVisible(pOwner);

	RwReal fFade = (m_fSpawnTime - MASCOT_SPAWN_HIDE_TIME) / MASCOT_SPAWN_FADE_TIME;
	GetSobProxy()->SetAlpha((RwUInt8)(255.0f * min(fFade, 1.0f)));

	// timed rather than waiting for the end flag, which is not reliable for one shot animations
	m_fActionTime += fElapsed;
	if (m_fActionTime < m_fActionLength || fFade < 1.0f)
		return;

	GetSobProxy()->SetAlpha(255);
	EnterIdle();

	// pick up whatever the owner did meanwhile
	m_uiOwnerStateId = NTL_FSMSID_INVALID;
	UpdateOwnerState(pOwner);
}

void CNtlSobMascot::UpdateAnimation(RwReal fElapsed)
{
	CNtlSobMascotProxy* pProxy = GetMascotProxy();
	if (!pProxy->IsResourceLoaded())
		return;

	if (m_eState == MASCOT_STATE_ACTION)
	{
		// timed rather than waiting for the end flag, which is not reliable for one shot animations
		m_fActionTime += fElapsed;
		if (m_fActionTime >= m_fActionLength)
			EnterIdle();
		return;
	}

	if (m_eState != MASCOT_STATE_IDLE)
		return;

	if (m_byIdleAction != 0)
	{
		m_fActionTime += fElapsed;
		if (m_fActionTime >= m_fActionLength)
		{
			// tw: back to the idle loop, the next variant waits the next time of the table
			m_byIdleAction = 0;
			m_uiIdleActionCount++;
			m_fNextIdleAction = MASCOT_IDLE_ACTION_TIME[m_uiIdleActionCount % _countof(MASCOT_IDLE_ACTION_TIME)];
			ChangeAnim(NML_IDLE_LOOP, TRUE);
		}
	}

	// tw: the two idle variants take turns
	m_fIdleTime += fElapsed;
	if (m_fIdleTime >= m_fNextIdleAction)
	{
		m_fIdleTime = 0.0f;
		m_byLastIdleAction = m_byLastIdleAction == 1 ? 2 : 1;

		RwUInt32 uiAnimKey = m_byLastIdleAction == 1 ? NML_IDLE_01 : NML_IDLE_02;
		if (pProxy->IsExistBaseAnimation(uiAnimKey))
		{
			m_byIdleAction = m_byLastIdleAction;
			ChangeAnim(uiAnimKey, FALSE);
		}
	}
}

void CNtlSobMascot::UpdateFollow(CNtlSobPlayer* pOwner, RwReal fElapsed)
{
	if (fElapsed <= 0.0f)
		return;

	RwV3d vOwnerPos = pOwner->GetPosition();

	RwV3d vOwnerDelta;
	RwV3dSub(&vOwnerDelta, &vOwnerPos, &m_vLastOwnerPos);
	vOwnerDelta.y = 0.0f;
	RwReal fOwnerStep = RwV3dLength(&vOwnerDelta);
	m_vLastOwnerPos = vOwnerPos;

	// a teleport of the owner is not speed
	if (fOwnerStep > MASCOT_TELEPORT_FAR_DIST)
		m_fOwnerSpeed = 0.0f;
	else
		m_fOwnerSpeed = m_fOwnerSpeed * 0.8f + (fOwnerStep / fElapsed) * 0.2f;

	// tw: emotions and sleep do not follow
	if (m_eState != MASCOT_STATE_IDLE && m_eState != MASCOT_STATE_MOVE)
		return;

	m_fFollowTick += fElapsed;
	if (m_fFollowTick >= MASCOT_FOLLOW_TICK)
	{
		m_fFollowTick = 0.0f;
		CheckFollow(pOwner);
	}

	if (m_eState == MASCOT_STATE_MOVE)
		UpdateMove(pOwner, fElapsed);
	else
		UpdateHover(pOwner, fElapsed);
}

void CNtlSobMascot::CheckFollow(CNtlSobPlayer* pOwner)
{
	RwV3d vOwnerPos = pOwner->GetPosition();
	RwV3d vPos = GetPosition();

	RwV3d vDiff;
	RwV3dSub(&vDiff, &vPos, &vOwnerPos);
	RwReal fDistSq = vDiff.x * vDiff.x + vDiff.z * vDiff.z;

	// tw: close enough to the owner; a move goes on while the owner keeps moving
	if (fDistSq <= MASCOT_FOLLOW_DIST * MASCOT_FOLLOW_DIST)
	{
		if (m_eState == MASCOT_STATE_MOVE && !IsOwnerMoving())
			EnterIdle();
		return;
	}

	// tw: left far behind, put near the owner on the side it was and let it run in
	if (fDistSq > MASCOT_TELEPORT_DIST * MASCOT_TELEPORT_DIST)
	{
		RwReal fGap = fDistSq > MASCOT_TELEPORT_FAR_DIST * MASCOT_TELEPORT_FAR_DIST ? MASCOT_TELEPORT_FAR_GAP : MASCOT_TELEPORT_NEAR_GAP;

		RwReal fLength = RwV3dLength(&vDiff);
		if (fLength > 0.001f)
			RwV3dScale(&vDiff, &vDiff, fGap / fLength);

		RwV3dAdd(&vPos, &vOwnerPos, &vDiff);
		vPos.y = GetFloatHeight(pOwner);
		SetPosition(&vPos);
	}

	if (m_eState == MASCOT_STATE_MOVE)
		return;

	RwV3d vDest;
	GetFollowPos(pOwner, vDest);

	RwReal fDestX = vDest.x - vPos.x;
	RwReal fDestZ = vDest.z - vPos.z;
	if (fDestX * fDestX + fDestZ * fDestZ > MASCOT_FOLLOW_DIST * MASCOT_FOLLOW_DIST)
		StartMove();
}

RwBool CNtlSobMascot::IsOwnerMoving(void) const
{
	return m_fOwnerSpeed > MASCOT_OWNER_MOVING_SPEED;
}

void CNtlSobMascot::UpdateMove(CNtlSobPlayer* pOwner, RwReal fElapsed)
{
	// tw moves to where the owner was at the last check and stops there, which stutters behind
	// a walking owner; the follow point is chased every frame instead
	RwV3d vDest;
	GetFollowPos(pOwner, vDest);
	vDest.y = GetFloatHeight(pOwner);

	RwV3d vPos = GetPosition();
	RwV3d vToDest;
	RwV3dSub(&vToDest, &vDest, &vPos);
	RwReal fLength = RwV3dLength(&vToDest);

	// tw run speed, slowing down on arrival; at least the owner's speed and faster when lagging behind
	RwReal fSpeed = max(m_fOwnerSpeed, min(MASCOT_MOVE_SPEED, fLength * MASCOT_MOVE_BRAKE));
	if (fLength > MASCOT_MOVE_CATCH_UP_DIST)
		fSpeed = max(fSpeed, m_fOwnerSpeed * MASCOT_MOVE_CATCH_UP);
	fSpeed = max(fSpeed, MASCOT_MOVE_MIN_SPEED);

	RwReal fStep = fSpeed * fElapsed;
	if (fStep >= fLength)
	{
		SetPosition(&vDest);
		if (!IsOwnerMoving())
			EnterIdle();
		return;
	}

	RwV3dScale(&vToDest, &vToDest, 1.0f / fLength);
	vPos.x += vToDest.x * fStep;
	vPos.y += vToDest.y * fStep;
	vPos.z += vToDest.z * fStep;
	SetPosition(&vPos);

	// tw faces where it moves
	RwV3d vDir;
	CNtlMath::MathRwV3dAssign(&vDir, vToDest.x, 0.0f, vToDest.z);
	if (fLength > 0.1f && RwV3dLength(&vDir) > 0.001f)
	{
		RwV3dNormalize(&vDir, &vDir);
		SetDirection(&vDir);
	}

	RwReal fAnimSpeed = fSpeed / MASCOT_MOVE_SPEED;
	GetSobProxy()->SetAnimSpeed(max(0.5f, min(fAnimSpeed, 2.0f)));
}

void CNtlSobMascot::UpdateHover(CNtlSobPlayer* pOwner, RwReal fElapsed)
{
	// tw: stays a step away from the point over the owner's head, without turning
	RwV3d vHead = pOwner->GetPosition();
	vHead.y = GetFloatHeight(pOwner);

	RwV3d vPos = GetPosition();
	RwV3d vFromHead;
	RwV3dSub(&vFromHead, &vPos, &vHead);
	RwReal fLength = RwV3dLength(&vFromHead);
	if (fLength < 0.001f)
		return;

	RwV3d vDest;
	RwV3dScale(&vFromHead, &vFromHead, MASCOT_HOVER_RADIUS / fLength);
	RwV3dAdd(&vDest, &vHead, &vFromHead);

	RwV3d vToDest;
	RwV3dSub(&vToDest, &vDest, &vPos);
	RwReal fDist = RwV3dLength(&vToDest);
	if (fDist < 0.001f)
		return;

	RwReal fFactor = 0.9f;
	if (fDist > 3.0f)
		fFactor = 0.2f * fDist + 1.0f;
	else if (fDist >= 2.0f)
		fFactor = 1.0f;

	RwReal fStep = MASCOT_HOVER_SPEED * fFactor * fElapsed;
	if (fStep >= fDist)
	{
		SetPosition(&vDest);
		return;
	}

	vPos.x += vToDest.x / fDist * fStep;
	vPos.y += vToDest.y / fDist * fStep;
	vPos.z += vToDest.z / fDist * fStep;
	SetPosition(&vPos);
}

void CNtlSobMascot::ChangeAnim(RwUInt32 uiAnimKey, RwBool bLoop)
{
	CNtlSobProxy* pProxy = GetSobProxy();

	if (!pProxy->IsExistBaseAnimation(uiAnimKey))
	{
		// every mascot model has an idle loop
		if (uiAnimKey == NML_IDLE_LOOP)
			return;

		uiAnimKey = NML_IDLE_LOOP;
		bLoop = TRUE;
	}

	// looping animations are only restarted when they change
	if (bLoop && m_bAnimLoop && m_uiAnimKey == uiAnimKey)
		return;

	if (uiAnimKey != RUN_FRONT && uiAnimKey != WALK_FRONT)
		pProxy->SetAnimSpeed(1.0f);

	m_uiAnimKey = uiAnimKey;
	m_bAnimLoop = bLoop;

	if (!bLoop)
	{
		m_fActionTime = 0.0f;
		m_fActionLength = GetMascotProxy()->GetAnimPlayTime(uiAnimKey);
		if (m_fActionLength <= 0.0f)
			m_fActionLength = 2.0f;
	}
	pProxy->SetBaseAnimation(uiAnimKey, bLoop);
}

void CNtlSobMascot::EnterIdle(void)
{
	m_eState = MASCOT_STATE_IDLE;
	ChangeAnim(NML_IDLE_LOOP, TRUE);
	GetSobProxy()->SetAnimSpeed(1.0f);

	// tw: the idle variants start over every time the mascot stops
	m_fIdleTime = 0.0f;
	m_uiIdleActionCount = 0;
	m_fNextIdleAction = MASCOT_IDLE_ACTION_TIME[0];
	m_byIdleAction = 0;
	m_byLastIdleAction = 0;
}

void CNtlSobMascot::StartMove(void)
{
	m_eState = MASCOT_STATE_MOVE;
	m_byIdleAction = 0;
	ChangeAnim(RUN_FRONT, TRUE);
}

void CNtlSobMascot::GetFollowPos(CNtlSobPlayer* pOwner, RwV3d& vPos)
{
	vPos = pOwner->GetPosition();

	RwV3d vDir = pOwner->GetDirection();
	vDir.y = 0.0f;
	if (RwV3dLength(&vDir) < 0.001f)
		CNtlMath::MathRwV3dAssign(&vDir, 0.0f, 0.0f, 1.0f);
	else
		RwV3dNormalize(&vDir, &vDir);

	// right hand side of the owner, slightly behind
	RwV3d vRight;
	CNtlMath::MathRwV3dAssign(&vRight, -vDir.z, 0.0f, vDir.x);

	vPos.x += vRight.x * MASCOT_FOLLOW_SIDE - vDir.x * MASCOT_FOLLOW_BACK;
	vPos.z += vRight.z * MASCOT_FOLLOW_SIDE - vDir.z * MASCOT_FOLLOW_BACK;
}

RwReal CNtlSobMascot::GetFloatHeight(CNtlSobPlayer* pOwner)
{
	// the owner's height is already on the real floor; world height queries return the terrain
	// under town floors and bridges, which buried the mascot
	RwReal fOwnerHeight = pOwner->GetSobProxy()->GetPLEntityHeight() * pOwner->GetSobProxy()->GetPLEntityBaseScale();
	RwReal fFloat = fOwnerHeight > 0.1f ? fOwnerHeight * MASCOT_FLOAT_RATIO : MASCOT_FLOAT_DEFAULT;

	return pOwner->GetPosition().y + fFloat;
}

void CNtlSobMascot::SnapToOwner(CNtlSobPlayer* pOwner)
{
	RwV3d vPos;
	GetFollowPos(pOwner, vPos);
	vPos.y = GetFloatHeight(pOwner);

	m_vLastOwnerPos = pOwner->GetPosition();

	SetPosition(&vPos);

	RwV3d vDir = pOwner->GetDirection();
	SetDirection(&vDir);
}

void CNtlSobMascot::CreateEmotionEffect(RwUInt8 byEmotion)
{
	if (m_pEmotionEffect)
	{
		GetSobProxy()->DeletePLChildEffect(m_pEmotionEffect);
		m_pEmotionEffect = NULL;
	}

	RwV3d vOffset;
	CNtlMath::MathRwV3dAssign(&vOffset, 0.0f, 0.0f, 0.0f);

	CNtlPLEntity* pEffect = GetSobProxy()->CreatePLChildEffect(MASCOT_EMOTION_EFFECT[byEmotion], vOffset);
	if (pEffect == NULL || pEffect->IsAutoDelete())
		return;

	m_pEmotionEffect = pEffect;
	m_fEmotionEffectTime = 0.0f;
}

void CNtlSobMascot::CreateSkillRangeEffect(TBLIDX skillTblidx)
{
	// tw: the auto looting area is marked around the owner
	sSKILL_TBLDAT* pSkillTbl = (sSKILL_TBLDAT*)API_GetTableContainer()->GetSkillTable()->FindData(skillTblidx);
	if (pSkillTbl == NULL)
		return;

	if (API_GetTableContainer()->GetSystemEffectTable()->GetEffectCodeWithTblidx(pSkillTbl->skill_Effect[0]) != ACTIVE_AUTO_LOOTING)
		return;

	CNtlSobPlayer* pOwner = GetOwnerPlayer();
	if (pOwner == NULL)
		return;

	if (m_pSkillRangeEffect)
	{
		GetSceneManager()->DeleteEntity(m_pSkillRangeEffect);
		m_pSkillRangeEffect = NULL;
	}

	RwV3d vPos = pOwner->GetPosition();
	CNtlPLEntity* pEffect = GetSobProxy()->CreatePLEffect(MASCOT_EFFECT_SKILL_RANGE, &vPos, TRUE);
	if (pEffect == NULL)
		return;

	RwReal fRange = (RwReal)pSkillTbl->aSkill_Effect_Value[0];
	if (fRange > 0.0f)
		pEffect->SetScale(fRange);

	if (pEffect->IsAutoDelete())
		return;

	m_pSkillRangeEffect = pEffect;
	m_fSkillRangeTime = 0.0f;
}

void CNtlSobMascot::UpdateEffects(RwReal fElapsed)
{
	if (m_pEmotionEffect)
	{
		m_fEmotionEffectTime += fElapsed;
		if (m_fEmotionEffectTime >= MASCOT_EMOTION_EFFECT_TIME)
		{
			GetSobProxy()->DeletePLChildEffect(m_pEmotionEffect);
			m_pEmotionEffect = NULL;
		}
	}

	if (m_pSkillRangeEffect)
	{
		m_fSkillRangeTime += fElapsed;
		if (m_fSkillRangeTime >= MASCOT_SKILL_RANGE_TIME)
		{
			GetSceneManager()->DeleteEntity(m_pSkillRangeEffect);
			m_pSkillRangeEffect = NULL;
		}
	}
}

void CNtlSobMascot::DeleteEffects(void)
{
	if (m_pEmotionEffect)
	{
		GetSobProxy()->DeletePLChildEffect(m_pEmotionEffect);
		m_pEmotionEffect = NULL;
	}

	if (m_pSkillRangeEffect)
	{
		GetSceneManager()->DeleteEntity(m_pSkillRangeEffect);
		m_pSkillRangeEffect = NULL;
	}
}

void CNtlSobMascot::UpdateBored(RwReal fElapsed)
{
	// tw: counts only while idle, moving does not start it over
	if (m_eState != MASCOT_STATE_IDLE)
		return;

	m_fBoredTime += fElapsed;
	if (m_fBoredTime >= MASCOT_BORED_TIME)
	{
		m_fBoredTime = 0.0f;
		PlayEmotion(MASCOT_EMOTION_BORED, INVALID_TBLIDX);
	}
}
