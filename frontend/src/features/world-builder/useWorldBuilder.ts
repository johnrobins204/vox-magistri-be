import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  createWorldEntity,
  deleteWorldEntity,
  getWorldEntities,
  updateWorldEntity,
} from "../../shared/lib/api";
import type { EntityKind, EntityStatus, WorldEntity } from "../../types";
import type {
  ActiveTab,
  EntityFormDraft,
  FormState,
  ValidatedEntityPayload,
  WorldBuilderModalProps,
} from "./types";
import {
  createEditDraft,
  createEmptyDraft,
  filterLoreEntities,
  partitionEntitiesByStatus,
  validateEntityDraft,
} from "./worldBuilderLogic";

async function saveValidatedEntity(
  formState: FormState,
  draft: EntityFormDraft,
  payload: ValidatedEntityPayload,
  sessionId: string | null,
  onEntitiesChange: WorldBuilderModalProps["onEntitiesChange"],
): Promise<boolean> {
  if (formState.mode === "create") {
    const created = await createWorldEntity({
      ...payload,
      status: "canon",
      session_id: draft.isGlobal || !sessionId ? null : sessionId,
    });
    onEntitiesChange((prev) => [created, ...prev]);
    return true;
  }

  const updated = await updateWorldEntity(formState.entity.id, {
    ...payload,
    status: draft.status,
  });
  onEntitiesChange((prev) =>
    prev.map((item) => (item.id === updated.id ? updated : item)),
  );
  return updated.status === "canon";
}

export function useWorldBuilder({
  open,
  sessionId,
  entities,
  focusEntityId,
  onFocusCleared,
  onClose,
  onEntitiesChange,
}: WorldBuilderModalProps) {
  const [activeTab, setActiveTab] = useState<ActiveTab>("canon");
  const [searchQuery, setSearchQuery] = useState("");
  const [kindFilter, setKindFilter] = useState<EntityKind | "all">("all");
  const [showRejected, setShowRejected] = useState(false);

  const [formState, setFormState] = useState<FormState | null>(null);
  const [draft, setDraft] = useState<EntityFormDraft>(() =>
    createEmptyDraft(sessionId),
  );

  const [busyId, setBusyId] = useState<string | null>(null);
  const [confirmDeleteId, setConfirmDeleteId] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const latestEntitiesRef = useRef(entities);
  latestEntitiesRef.current = entities;

  const openEditForm = useCallback(
    (entity: WorldEntity, presetStatus?: EntityStatus) => {
      setErrorMsg(null);
      setConfirmDeleteId(null);
      setDraft(createEditDraft(entity, presetStatus));
      setFormState({ mode: "edit", entity, presetStatus });
    },
    [],
  );

  const openCreateForm = useCallback(() => {
    setErrorMsg(null);
    setConfirmDeleteId(null);
    setDraft(createEmptyDraft(sessionId));
    setFormState({ mode: "create" });
  }, [sessionId]);

  const closeForm = useCallback(() => {
    setFormState(null);
    setErrorMsg(null);
  }, []);

  const selectTab = useCallback((tab: ActiveTab) => {
    setActiveTab(tab);
    setFormState(null);
  }, []);

  const updateDraft = useCallback((patch: Partial<EntityFormDraft>) => {
    setDraft((prev) => ({ ...prev, ...patch }));
  }, []);

  useEffect(() => {
    if (!open) return;

    const hasPending = latestEntitiesRef.current.some(
      (entity) => entity.status === "pending",
    );
    setActiveTab(hasPending ? "discoveries" : "canon");
    setFormState(null);
    setConfirmDeleteId(null);
    setErrorMsg(null);

    let cancelled = false;
    getWorldEntities(sessionId ?? undefined)
      .then((res) => {
        if (cancelled) return;
        onEntitiesChange(res.entities);
        if (
          !hasPending &&
          res.entities.some((entity) => entity.status === "pending")
        ) {
          setActiveTab("discoveries");
        }
      })
      .catch(() => {
        // Retain cached entities in state if background sync fails
      });

    return () => {
      cancelled = true;
    };
  }, [open, sessionId, onEntitiesChange]);

  useEffect(() => {
    if (!open) return;
    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key !== "Escape") return;
      event.preventDefault();
      if (formState) {
        closeForm();
      } else {
        onClose();
      }
    };
    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [open, formState, closeForm, onClose]);

  useEffect(() => {
    if (!open || !focusEntityId) return;

    const matchingEntity = entities.find(
      (entity) => entity.id === focusEntityId,
    );
    if (matchingEntity) {
      setActiveTab(
        matchingEntity.status === "pending" ? "discoveries" : "canon",
      );
      openEditForm(matchingEntity);
    } else {
      setFormState(null);
      setActiveTab(
        entities.some((entity) => entity.status === "pending")
          ? "discoveries"
          : "canon",
      );
    }
    onFocusCleared?.();
  }, [open, focusEntityId, entities, openEditForm, onFocusCleared]);

  const { pending, canon, rejected } = useMemo(
    () => partitionEntitiesByStatus(entities),
    [entities],
  );

  const filteredLore = useMemo(
    () =>
      filterLoreEntities(canon, rejected, {
        showRejected,
        kindFilter,
        searchQuery,
      }),
    [canon, rejected, showRejected, kindFilter, searchQuery],
  );

  const handleQuickStatus = async (
    entity: WorldEntity,
    status: EntityStatus,
  ) => {
    setBusyId(entity.id);
    setErrorMsg(null);
    try {
      const updated = await updateWorldEntity(entity.id, { status });
      onEntitiesChange((prev) =>
        prev.map((item) => (item.id === updated.id ? updated : item)),
      );
    } catch (err) {
      setErrorMsg(
        err instanceof Error ? err.message : "Failed to update entity.",
      );
    } finally {
      setBusyId(null);
    }
  };

  const handleDelete = async (entityId: string) => {
    setBusyId(entityId);
    setErrorMsg(null);
    try {
      await deleteWorldEntity(entityId);
      onEntitiesChange((prev) => prev.filter((item) => item.id !== entityId));
      setConfirmDeleteId(null);
    } catch (err) {
      setErrorMsg(
        err instanceof Error ? err.message : "Failed to delete entity.",
      );
    } finally {
      setBusyId(null);
    }
  };

  const handleFormSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    if (!formState) return;
    setErrorMsg(null);

    const { payload, error } = validateEntityDraft(draft);
    if (!payload) {
      setErrorMsg(error);
      return;
    }

    setSaving(true);
    try {
      const switchToCanon = await saveValidatedEntity(
        formState,
        draft,
        payload,
        sessionId,
        onEntitiesChange,
      );
      if (switchToCanon) {
        setActiveTab("canon");
      }
      setFormState(null);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Failed to save entry.");
    } finally {
      setSaving(false);
    }
  };

  return {
    activeTab,
    selectTab,
    searchQuery,
    setSearchQuery,
    kindFilter,
    setKindFilter,
    showRejected,
    toggleRejected: () => setShowRejected((prev) => !prev),
    formState,
    draft,
    updateDraft,
    openCreateForm,
    openEditForm,
    closeForm,
    busyId,
    confirmDeleteId,
    setConfirmDeleteId,
    saving,
    errorMsg,
    pendingEntities: pending,
    canonEntities: canon,
    rejectedEntities: rejected,
    filteredLore,
    handleQuickStatus,
    handleDelete,
    handleFormSubmit,
  };
}
