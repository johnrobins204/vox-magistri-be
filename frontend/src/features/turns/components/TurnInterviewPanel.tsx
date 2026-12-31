import type { useTurnInterview } from "../useTurnInterview";

type InterviewController = ReturnType<typeof useTurnInterview>;

interface TurnInterviewPanelProps {
  interview: InterviewController;
}

export function TurnInterviewPanel({
  interview,
}: TurnInterviewPanelProps) {
  if (!interview.active) return null;

  const canAsk =
    interview.question.trim().length > 0 &&
    !interview.submitting &&
    !interview.loadingHistory;

  return (
    <section
      className="turn-interview panel"
      aria-label="DM Interview"
    >
      <h2>DM Interview</h2>

      <p className="turn-interview-description">
        Ask the DM about your surroundings, movement, attacks,
        available options, or the rules before committing your turn.
      </p>

      <p className="turn-interview-advisory">
        DM guidance is advisory. Your ordered mechanical plan
        determines what is submitted for validation and execution.
      </p>

      {interview.loadingHistory ? (
        <p role="status">Loading conversation…</p>
      ) : null}

      <div
        className="turn-interview-messages"
        aria-label="Interview conversation"
        aria-live="polite"
      >
        {interview.messages.length === 0 &&
        !interview.loadingHistory ? (
          <p>
            No questions yet. Ask the DM what you would like
            to know before acting.
          </p>
        ) : null}

        {interview.messages.map((message, index) => (
          <div
            key={`${index}-${message.role}`}
            className={`turn-interview-message turn-interview-${message.role}`}
          >
            <strong>
              {message.role === "user" ? "You" : "DM"}
            </strong>
            <p>{message.content}</p>
          </div>
        ))}
      </div>

      <form
        className="turn-interview-form"
        onSubmit={(event) => {
          event.preventDefault();
          if (canAsk) void interview.ask();
        }}
      >
        <label htmlFor="turn-interview-question">
          Ask the DM
        </label>

        <textarea
          id="turn-interview-question"
          aria-label="Ask the DM"
          value={interview.question}
          onChange={(event) =>
            interview.changeQuestion(event.target.value)
          }
          placeholder="Can I reach the goblin with my remaining movement?"
          maxLength={1000}
          rows={3}
          disabled={interview.submitting}
        />

        <div className="turn-interview-actions">
          <button
            type="submit"
            className="button"
            disabled={!canAsk}
          >
            {interview.submitting ? "Asking…" : "Ask DM"}
          </button>
        </div>
      </form>

      {interview.submitting ? (
        <p role="status">The DM is considering your question…</p>
      ) : null}

      {interview.error ? (
        <p className="composer-error" role="alert">
          {interview.error}
        </p>
      ) : null}
    </section>
  );
}
