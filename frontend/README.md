# Vox Magistri Frontend

The Vox Magistri frontend is a React 18, TypeScript, and Vite application for
managing campaigns and playing through the FastAPI backend.

## Features

- Campaign creation, restoration, and switching
- Character creation, rosters, and character details
- Narrative chat and server-owned turn drafting, preview, and commit
- Session persistence and real-time WebSocket events
- World entities, campaign notes, manual pins, and contextual entity cards
- Encounter and combat tracking
- Species, weapon, creature, and rules-reference browsing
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
- `src/components/`: game UI, dialogs, world tools, and reference views
- `src/lib/config.ts`: API URL/token and WebSocket URL derivation
- `src/lib/api.ts`: typed REST calls
- `src/lib/ws.ts`: typed WS connector + event forwarding
- `src/types.ts`: shared client-side contract types
- `src/styles/`: design tokens, component styles, motion, and responsive rules
