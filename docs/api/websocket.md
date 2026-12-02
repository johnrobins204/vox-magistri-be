# WebSocket API Contract

Endpoint: `ws://host/api/v1/ws/sessions/{session_id}`

## Client actions

- `{"action":"user_message","text":"...","client_message_id":"optional","narrative_only":false}`
- `{"action":"regenerate","message_id":"assistant-message-id"}`
- `{"action":"cancel","message_id":"user-message-id"}`
- `{"action":"status"}`

`cancel` requests cancellation of an active user job. Unknown ids and invalid or terminal
states return an `error` event but leave the socket open.

## Server events

- `snapshot`: `session_id`, `entries`, and `snapshot_at`.
- `entry`: `entry` is a stored message row.
- `token`: `message_id` and `content` are required; tokens are provisional and are not stored.
- `done`: `message_id` and durable assistant `reply_id` are required.
- `cancelled`: `message_id` is required and the event is terminal.
- `error`: `message_id` is optional, `message` is required, and the event is terminal.
- `status`: queue position and estimated wait fields.

## Ordering and terminal guarantees

A successful `user_message` or `regenerate` is ordered as:
`entry(user)`, zero or more `token`, `entry(assistant)`, `done`.
At most one terminal event (`done`, `cancelled`, or `error`) is emitted per job. No
events follow a terminal event. Attachments made after completion emit only the durable
terminal result, not prior tokens. A client disconnect removes only its subscription;
it does not cancel the worker-owned background job.
