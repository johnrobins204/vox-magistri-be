import type { AppApiClient } from "../App";
import type {
  CampaignSetup,
  MessageListResp,
  SessionCreateResp,
  TurnDraft,
} from "../types";
import { EMPTY_TURN_DRAFT } from "../hooks/useTurnDraft";

export function createHttpAppApi(baseUrl = "/api"): AppApiClient {
  return {
    async loadCampaign(sessionId: string) {
      const res = await fetch(
        `${baseUrl}/sessions/${encodeURIComponent(sessionId)}/messages`,
      );
      if (!res.ok) {
        throw new Error(`Failed to load campaign (${res.status})`);
      }
      const data = (await res.json()) as MessageListResp;
      return {
        sessionId,
        draft: EMPTY_TURN_DRAFT,
        version: data.messages.length,
      };
    },

    async createCampaign(setup: CampaignSetup) {
      const res = await fetch(`${baseUrl}/sessions`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(setup),
      });
      if (!res.ok) {
        throw new Error(`Failed to create campaign (${res.status})`);
      }
      const created = (await res.json()) as SessionCreateResp;
      return {
        ...created,
        draft: EMPTY_TURN_DRAFT,
        version: 0,
      };
    },

    async submitTurn(
      sessionId: string,
      draft: TurnDraft,
      characterId: string | null,
    ) {
      const res = await fetch(
        `${baseUrl}/sessions/${encodeURIComponent(sessionId)}/messages`,
        {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            content: draft.text,
            selected_entity_ids: draft.selected_entity_ids,
            character_id: characterId,
          }),
        },
      );
      if (!res.ok) {
        throw new Error(`Failed to submit turn (${res.status})`);
      }
    },
  };
}
