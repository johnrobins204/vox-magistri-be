import { useEffect, useId, useRef } from "react";
import type { MouseEvent, ReactNode } from "react";

export type ModalSize = "sm" | "md" | "lg" | "xl";

export interface ModalProps {
  title?: ReactNode;
  ariaLabel?: string;
  size?: ModalSize;
  className?: string;
  headerActions?: ReactNode;
  footer?: ReactNode;
  closeOnBackdrop?: boolean;
  closeOnEscape?: boolean;
  onClose: () => void;
  children: ReactNode;
}

export function Modal({
  title,
  ariaLabel,
  size = "md",
  className = "",
  headerActions,
  footer,
  closeOnBackdrop = true,
  closeOnEscape = true,
  onClose,
  children,
}: ModalProps) {
  const titleId = useId();
  const backdropRef = useRef<HTMLDivElement | null>(null);
  const panelRef = useRef<HTMLDivElement | null>(null);
  const mouseDownOnBackdropRef = useRef(false);
  const onCloseRef = useRef(onClose);
  onCloseRef.current = onClose;

  useEffect(() => {
    const previouslyFocused =
      document.activeElement instanceof HTMLElement
        ? document.activeElement
        : null;

    const previousOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";

    // Focus the first focusable control inside the modal, or the panel itself
    const panel = panelRef.current;
    if (panel) {
      const firstFocusable = panel.querySelector<HTMLElement>(
        'button:not([disabled]), [href], input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])',
      );
      (firstFocusable ?? panel).focus();
    }

    return () => {
      document.body.style.overflow = previousOverflow;
      previouslyFocused?.focus?.();
    };
  }, []);

  useEffect(() => {
    if (!closeOnEscape) {
      return;
    }

    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key !== "Escape" || event.defaultPrevented) {
        return;
      }

      // Only dismiss the topmost modal when dialogs are stacked
      const backdrops = document.querySelectorAll(".modal-backdrop");
      if (
        backdrops.length > 0 &&
        backdrops[backdrops.length - 1] !== backdropRef.current
      ) {
        return;
      }

      event.preventDefault();
      onCloseRef.current();
    };

    document.addEventListener("keydown", handleKeyDown);
    return () => document.removeEventListener("keydown", handleKeyDown);
  }, [closeOnEscape]);

  const handleBackdropMouseDown = (event: MouseEvent<HTMLDivElement>) => {
    mouseDownOnBackdropRef.current = event.target === event.currentTarget;
  };

  const handleBackdropClick = (event: MouseEvent<HTMLDivElement>) => {
    if (!closeOnBackdrop) {
      return;
    }
    if (
      mouseDownOnBackdropRef.current &&
      event.target === event.currentTarget
    ) {
      onClose();
    }
    mouseDownOnBackdropRef.current = false;
  };

  const panelClasses = ["modal", `modal--${size}`, className]
    .filter(Boolean)
    .join(" ");

  return (
    <div
      ref={backdropRef}
      className="modal-backdrop"
      onMouseDown={handleBackdropMouseDown}
      onClick={handleBackdropClick}
    >
      <div
        ref={panelRef}
        className={panelClasses}
        role="dialog"
        aria-modal="true"
        aria-labelledby={title ? titleId : undefined}
        aria-label={!title ? ariaLabel : undefined}
        tabIndex={-1}
      >
        {(title || headerActions) && (
          <header className="modal-header">
            {title && (
              <h2 id={titleId} className="modal-title">
                {title}
              </h2>
            )}
            <div className="modal-header__actions">
              {headerActions}
              <button
                type="button"
                className="modal-close"
                aria-label="Close dialog"
                onClick={onClose}
              >
                ×
              </button>
            </div>
          </header>
        )}

        <div className="modal-body modal-scroll">{children}</div>

        {footer && <footer className="modal-footer">{footer}</footer>}
      </div>
    </div>
  );
}
