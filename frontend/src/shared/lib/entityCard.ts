export interface PlacementRect {
  top: number
  right: number
  bottom: number
  left: number
  width: number
  height: number
}

export interface CardSize {
  width: number
  height: number
}

export interface ViewportSize {
  width: number
  height: number
}

export interface CardPosition {
  top: number
  left: number
}

export function placeEntityCard(
  trigger: PlacementRect,
  card: CardSize,
  viewport: ViewportSize,
  gutter = 8,
): CardPosition {
  const gap = 8
  const above = trigger.top - card.height - gap
  let top = above >= gutter ? above : trigger.bottom + gap

  const maxLeft = Math.max(gutter, viewport.width - card.width - gutter)
  const centeredLeft = trigger.left + trigger.width / 2 - card.width / 2
  const left = Math.min(Math.max(gutter, centeredLeft), maxLeft)

  const maxTop = Math.max(gutter, viewport.height - card.height - gutter)
  top = Math.min(Math.max(gutter, top), maxTop)

  return { top, left }
}
