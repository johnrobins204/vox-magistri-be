import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it, vi } from "vitest";
import type { WorldEntity } from "../../types";
import { placeEntityCard, type PlacementRect } from "../lib/entityCard";
import { EntityCard } from "../../shared/ui/EntityCard";

const entity: WorldEntity = {
  id: "entity-1",
  session_id: "session-1",
  name: "Mira Vale",
  kind: "npc",
  aliases: ["The Ashen Scout", "Mira"],
  notes: "A scout who watches the old north road.",
  status: "canon",
  evidence: {
    detector: "model",
    session_id: "session-1",
    snippet: "Mira Vale",
  },
  created_at: "2026-01-01T00:00:00Z",
  updated_at: "2026-01-01T00:00:00Z",
};

describe("EntityCard", () => {
  it("renders canon and pending read data without storage metadata", () => {
    const canon = renderToStaticMarkup(
      <EntityCard
        entity={entity}
        labelId="card-label"
        cardId="card"
        position={{ top: 20, left: 30 }}
        onClose={() => {}}
      />,
    );
    expect(canon).toContain("Mira Vale");
    expect(canon).toContain("NPC");
    expect(canon).toContain("Canon");
    expect(canon).toContain("The Ashen Scout");
    expect(canon).toContain("Mira");
    expect(canon).toContain("A scout who watches the old north road.");
    expect(canon).not.toContain("entity-1");
    expect(canon).not.toContain("session-1");
    expect(canon).not.toContain("2026-");
    expect(canon).not.toContain("detector");

    const pending = renderToStaticMarkup(
      <EntityCard
        entity={{ ...entity, status: "pending", kind: "place" }}
        labelId="card-label"
        cardId="card"
        position={{ top: 20, left: 30 }}
        onClose={() => {}}
      />,
    );
    expect(pending).toContain("Place");
    expect(pending).toContain("Pending");
  });

  it("shows explicit fallbacks for empty aliases and notes", () => {
    const markup = renderToStaticMarkup(
      <EntityCard
        entity={{ ...entity, aliases: [], notes: "" }}
        labelId="card-label"
        cardId="card"
        position={{ top: 20, left: 30 }}
        onClose={() => {}}
      />,
    );
    expect(markup).toContain("No aliases");
    expect(markup).toContain("No lore notes");
  });

  it("uses a labelled, non-modal region with a keyboard close control", () => {
    const markup = renderToStaticMarkup(
      <EntityCard
        entity={entity}
        labelId="entity-card-label"
        cardId="entity-card"
        position={{ top: 20, left: 30 }}
        onClose={() => {}}
      />,
    );
    expect(markup).toContain('role="region"');
    expect(markup).toContain('aria-labelledby="entity-card-label"');
    expect(markup).toContain('type="button"');
    expect(markup).toContain('aria-label="Close entity card"');
    expect(markup).not.toContain("aria-modal");
  });

  it("offers a deliberate World Builder callback", () => {
    const open = vi.fn();
    const markup = renderToStaticMarkup(
      <EntityCard
        entity={entity}
        labelId="card-label"
        cardId="card"
        position={{ top: 20, left: 30 }}
        onClose={() => {}}
        onOpenWorldBuilder={open}
      />,
    );
    expect(markup).toContain("World Builder");
  });
});

describe("placeEntityCard", () => {
  const viewport = { width: 1000, height: 700 };

  it("prefers above and clamps horizontally inside the 8px gutter", () => {
    const trigger: PlacementRect = {
      top: 300,
      right: 500,
      bottom: 330,
      left: 460,
      width: 40,
      height: 30,
    };
    expect(
      placeEntityCard(trigger, { width: 240, height: 180 }, viewport),
    ).toEqual({
      top: 112,
      left: 360,
    });
  });

  it("flips below when above cannot fit and stays below with measured height", () => {
    const trigger: PlacementRect = {
      top: 20,
      right: 170,
      bottom: 50,
      left: 150,
      width: 20,
      height: 30,
    };
    expect(
      placeEntityCard(trigger, { width: 240, height: 160 }, viewport),
    ).toEqual({
      top: 58,
      left: 40,
    });
  });

  it("clamps near the right edge and bottom edge", () => {
    const trigger: PlacementRect = {
      top: 650,
      right: 995,
      bottom: 680,
      left: 980,
      width: 15,
      height: 30,
    };
    expect(
      placeEntityCard(trigger, { width: 240, height: 100 }, viewport),
    ).toEqual({
      top: 542,
      left: 752,
    });
  });
});
