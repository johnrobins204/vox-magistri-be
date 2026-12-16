# Vox Magistri Frontend

The Vox Magistri frontend is a React 18, TypeScript, and Vite application for
managing campaigns and playing through the FastAPI backend.

## Features

- Campaign creation, restoration, and switching
- Character creation, rosters, and character details
- Guided full-character wizard and reference-backed consequence selection
- Narrative/admin chat and server-owned turn drafting, preview, and commit
- Session persistence, REST SSE streaming, and real-time WebSocket events
- World entities, campaign notes, manual pins, and contextual entity cards
- Encounter and combat tracking
- Class, species, weapon, creature, and rules-reference browsing
- Slash-tool selection and roll/attack result cards
- Narrative corrections and reply regeneration

## Environment

Copy `.env.example` to `.env` and adjust if needed:

```bash
cp .env.example .env
```

Defaults:

- `VITE_API_TOKEN=dev`
- API requests use same-origin relative `/api` URLs.

Vite development and preview servers proxy `/api` to the local backend and
preserve WebSocket upgrades. WebSocket URLs default to the browser's current
host and use `ws:` for HTTP pages or `wss:` for HTTPS pages. To bypass the
same-origin proxy, uncomment or set an absolute `VITE_API_BASE_URL` in `.env`;
HTTP(S) and WS(S) bases are supported and WebSockets use the matching protocol.
The configured token is sent as an `Authorization: Bearer ...` header and in
the WebSocket token query parameter.

## Run the full application

From the repo root:

```bash
./restart.sh
```

This starts the backend on `http://127.0.0.1:5000` and the Vite frontend on
`http://127.0.0.1:5173`. Press `Ctrl+C` to stop both.

If frontend dependencies have not been installed yet, run
`npm --prefix frontend ci` first. Additional arguments are passed to the backend,
for example `./restart.sh --seed`.

See the repository [README](../README.md) for Python, Ollama, model, database,
and backend setup.

## Frontend commands

```bash
npm run dev      # Vite development server
npm test         # Vitest suite
npm run build    # TypeScript check and production build
npm run preview  # Preview the production build
```

## Structure

- `src/App.tsx`: campaign, session, playboard, and turn lifecycle
- `src/features/`: feature-owned session, combat, campaign, character, world, and
  reference components with their focused tests
- `src/hooks/`: campaign, character-roster, turn, and WebSocket lifecycle hooks
- `src/shared/lib/config.ts`: API URL/token and WebSocket URL derivation
- `src/shared/lib/api.ts`: typed REST calls
- `src/shared/lib/ws.ts`: typed WS connector and event forwarding
- `src/shared/lib/`: character documents, corrections, mentions, roster, slash,
  streaming, and world helpers
- `src/shared/shell/`: application shell, menu, and About UI
- `src/shared/ui/`: reusable UI primitives and scene-level components
- `src/types.ts`: shared client-side contract types
- `src/index.css`: the one global stylesheet import owner
- `src/styles/base/`: primitive, semantic, and shared component-layer styles
- `src/styles/components/`: shared/global component-layer styles
- `src/styles/modules/`: feature-local `.module.css` files

## CSS ownership

CSS follows `primitives -> semantics -> components -> modules`, and every
dependency points leftward only. Primitives own raw values, semantics own
purpose roles, components own shared/global UI, and modules own feature-local
styles. `src/index.css` imports global styles exactly once; a CSS module is
imported only by the component that owns it.

CSS and visual behavior belong to the CSS Developer. React markup/behavior and
structural TypeScript or Vitest checks belong to the React Developer. Python
governance/lint tooling belongs to the Python Developer, and workflow/docs work
belongs to a separate documentation/tooling package. Implementation packages run
focused tests first. Proposed semantic, ADR or pattern changes require explicit
human acceptance before implementation; changing an accepted pattern requires
architect review plus human sign-off.
