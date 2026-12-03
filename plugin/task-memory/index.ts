// task-memory: reminds about tasks-index.md after project file edits.
// V2 plugin API: default export { id, setup(ctx) }.
// Wired in opencode.jsonc: "plugin": ["./plugin/task-memory"].
// Logic: if a session edited a project artifact but not tasks-index.md, a reminder
// is added to the system prompt, and a server-log warning is emitted on idle.

const ARTIFACT_RE = /\.(md|sql|json|ps1|txt|csv)$/i;

const REMINDER = [
  "## TASK MEMORY (mandatory)",
  "You touched project files but did not update `tasks-index.md`.",
  "Before finishing the step:",
  "1) make sure `features/<KEY>/<KEY>-context.md` (or `<KEY>-context.md`) was created/updated;",
  "2) add/update a row in `~\\Documents\\qa-project\\tasks-index.md` (tracker/ID, topic tag, stand, artifacts);",
  "3) if you touched an adjacent topic (logs/tables/errors/SQL/bus/contacts/queue) - promote it to the canonical file (`db-schema-*`, `card-fields-map.md`, `known-errors-registry.md`, `sql-cheatsheet.md`, `queue-autoprocess.md`, `hook-*.md`);",
  "4) do not leave a dirty thread only in the chat history.",
  "Do not print this reminder in the answer if items 1-3 are already done.",
].join("\n");

function filePathOf(args: unknown): string {
  if (!args || typeof args !== "object") return "";
  const a = args as Record<string, unknown>;
  const v = a.filePath ?? a.path ?? a.file;
  return typeof v === "string" ? v : "";
}

function isIndexFile(p: string): boolean {
  return /(tasks-index|knowledge-index)\.md$/i.test(p);
}

function isArtifactFile(p: string): boolean {
  if (!p) return false;
  const low = p.toLowerCase();
  if (!low.includes("qa-project")) return false;
  return ARTIFACT_RE.test(low);
}

type SessionState = { dirty: boolean; indexUpdated: boolean; nudged: boolean };

const DEFAULTS: SessionState = { dirty: false, indexUpdated: false, nudged: false };

export default {
  id: "task-memory",
  async setup(ctx: any) {
    // Only run inside a "qa-project" working folder; tolerant of absolute paths.
    const dir = ctx?.location?.directory ? String(ctx.location.directory) : "";
    const norm = dir.replace(/\\/g, "/").toLowerCase();
    if (norm && !norm.includes("/qa-project")) return;

    const sessions = new Map<string, SessionState>();
    const getState = (id: string): SessionState => sessions.get(id) ?? { ...DEFAULTS };

    await ctx.tool.hook("execute.after", (event: any) => {
      try {
        const tool = event && event.tool;
        if (tool !== "edit" && tool !== "write" && tool !== "apply_patch") return;
        if (event.status && event.status !== "completed") return;
        const p = filePathOf(event.input);
        if (!p) return;
        const id = event.sessionID ? String(event.sessionID) : "";
        if (!id) return;

        const st = getState(id);
        if (isIndexFile(p)) {
          st.indexUpdated = true;
          st.nudged = false;
        } else if (isArtifactFile(p)) {
          st.dirty = true;
        }
        sessions.set(id, st);
      } catch {
        // never break the session
      }
    });

    await ctx.session.hook("context", (event: any) => {
      try {
        const id = event && event.sessionID ? String(event.sessionID) : "";
        if (!id) return;
        const st = sessions.get(id);
        if (st && st.dirty && !st.indexUpdated && Array.isArray(event.system)) {
          event.system.push({ type: "text", text: REMINDER });
        }
      } catch {
        // never break the request
      }
    });

    const controller = new AbortController();

    void (async () => {
      try {
        for await (const event of ctx.event.subscribe({
          types: ["session.idle", "session.deleted"],
          signal: controller.signal,
        })) {
          const id = event && event.data && event.data.sessionID ? String(event.data.sessionID) : "";
          if (!id) continue;

          if (event.type === "session.deleted") {
            sessions.delete(id);
            continue;
          }

          if (event.type === "session.idle") {
            const st = sessions.get(id);
            if (st && st.dirty && !st.indexUpdated && !st.nudged) {
              st.nudged = true;
              sessions.set(id, st);
              console.warn(
                `[task-memory] session ${id}: project files edited, tasks-index.md not updated. Remind about the canonical file.`,
              );
            }
          }
        }
      } catch {
        // aborted or stream closed
      }
    })();

    return () => controller.abort();
  },
};
