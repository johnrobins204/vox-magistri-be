import { useCallback, useRef, useState } from "react";
import type { MutableRefObject } from "react";
import type { CampaignSetup, SessionCreateResp, TurnDraft } from "../types";
import { EMPTY_TURN_DRAFT } from "./useTurnDraft";

export interface ActivatedCampaignResult<TDraft = TurnDraft> {
  sessionId: string;
  capabilities?: Record<string, unknown>;
  draft: TDraft;
  version?: number;
}

export interface UseCampaignSessionOptions<TDraft = TurnDraft> {
  initialSessionId: string;
  initialCapabilities?: Record<string, unknown>;
  getCurrentDraft: () => TDraft;
  loadCampaign: (sessionId: string) => Promise<ActivatedCampaignResult<TDraft>>;
  createCampaignRequest: (
    setup: CampaignSetup,
  ) => Promise<SessionCreateResp & { draft?: TDraft; version?: number }>;
  onCampaignActivated: (result: ActivatedCampaignResult<TDraft>) => void;
  onRollbackDraft: (preservedDraft: TDraft) => void;
}

export interface UseCampaignSessionResult<TDraft = TurnDraft> {
  sessionId: string;
  capabilities: Record<string, unknown>;
  pendingSessionId: string | null;
  isSwitching: boolean;
  switchError: string | null;
  campaignSwitchInFlightRef: MutableRefObject<boolean>;
  preservedCampaignDraftRef: MutableRefObject<TDraft | null>;
  switchCampaign: (targetSessionId: string) => Promise<boolean>;
  createCampaign: (setup: CampaignSetup) => Promise<boolean>;
  clearSwitchError: () => void;
}

const PENDING_NEW_CAMPAIGN_ID = "__creating_campaign__";

export function useCampaignSession<TDraft = TurnDraft>({
  initialSessionId,
  initialCapabilities = {},
  getCurrentDraft,
  loadCampaign,
  createCampaignRequest,
  onCampaignActivated,
  onRollbackDraft,
}: UseCampaignSessionOptions<TDraft>): UseCampaignSessionResult<TDraft> {
  const [sessionId, setSessionId] = useState<string>(initialSessionId);
  const [capabilities, setCapabilities] =
    useState<Record<string, unknown>>(initialCapabilities);
  const [pendingSessionId, setPendingSessionId] = useState<string | null>(null);
  const [isSwitching, setIsSwitching] = useState<boolean>(false);
  const [switchError, setSwitchError] = useState<string | null>(null);

  const campaignSwitchInFlightRef = useRef<boolean>(false);
  const preservedCampaignDraftRef = useRef<TDraft | null>(null);

  const runTransition = useCallback(
    async (
      pendingId: string,
      execute: () => Promise<ActivatedCampaignResult<TDraft>>,
    ): Promise<boolean> => {
      if (campaignSwitchInFlightRef.current) {
        return false;
      }

      campaignSwitchInFlightRef.current = true;
      preservedCampaignDraftRef.current = getCurrentDraft();
      setPendingSessionId(pendingId);
      setIsSwitching(true);
      setSwitchError(null);

      try {
        const result = await execute();
        setSessionId(result.sessionId);
        setCapabilities(result.capabilities ?? {});
        onCampaignActivated(result);
        preservedCampaignDraftRef.current = null;
        return true;
      } catch (err) {
        if (preservedCampaignDraftRef.current !== null) {
          onRollbackDraft(preservedCampaignDraftRef.current);
          preservedCampaignDraftRef.current = null;
        }
        setSwitchError(
          err instanceof Error ? err.message : "Campaign transition failed",
        );
        return false;
      } finally {
        campaignSwitchInFlightRef.current = false;
        setPendingSessionId(null);
        setIsSwitching(false);
      }
    },
    [getCurrentDraft, onCampaignActivated, onRollbackDraft],
  );

  const switchCampaign = useCallback(
    async (targetSessionId: string): Promise<boolean> => {
      if (targetSessionId === sessionId && !campaignSwitchInFlightRef.current) {
        return true;
      }
      return runTransition(targetSessionId, () =>
        loadCampaign(targetSessionId),
      );
    },
    [sessionId, runTransition, loadCampaign],
  );

  const createCampaign = useCallback(
    async (setup: CampaignSetup): Promise<boolean> => {
      return runTransition(PENDING_NEW_CAMPAIGN_ID, async () => {
        const created = await createCampaignRequest(setup);
        return {
          sessionId: created.session_id,
          capabilities: created.capabilities,
          draft: created.draft ?? (EMPTY_TURN_DRAFT as unknown as TDraft),
          version: created.version ?? 0,
        };
      });
    },
    [runTransition, createCampaignRequest],
  );

  const clearSwitchError = useCallback(() => {
    setSwitchError(null);
  }, []);

  return {
    sessionId,
    capabilities,
    pendingSessionId,
    isSwitching,
    switchError,
    campaignSwitchInFlightRef,
    preservedCampaignDraftRef,
    switchCampaign,
    createCampaign,
    clearSwitchError,
  };
}
