import { useState } from 'react';
import { ErrorBox, fmtDate, Loading } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { api, ApiError } from '../../services/api';

export function Settings({ theme, setTheme }: { theme: string; setTheme: (t: string) => void }) {
  const health = useAsync(() => api.health(), []);
  const backups = useAsync(() => api.backups(), []);
  const [msg, setMsg] = useState<string | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const [confirm, setConfirm] = useState<string | null>(null);
  const [resetText, setResetText] = useState('');
  const act = async (fn: () => Promise<string>) => {
    setErr(null);
    setMsg(null);
    try {
      setMsg(await fn());
      backups.reload();
    } catch (e) {
      setErr(e instanceof ApiError ? e.message : 'Failed.');
    }
  };
  return (
    <div>
      <h1>Settings</h1>
      <div className="card">
        <h2>Appearance</h2>
        <div className="chips">
          {(
            [
              ['system', 'Match my device'],
              ['light', 'Light'],
              ['dark', 'Dark'],
            ] as const
          ).map(([t, label]) => (
            <button
              key={t}
              className={'chip' + (theme === t ? ' on' : '')}
              aria-pressed={theme === t}
              onClick={() => setTheme(t)}
            >
              {label}
            </button>
          ))}
        </div>
      </div>
      <div className="card">
        <h2>Backups</h2>
        <p className="muted small">Your history lives in a local database. Updating the app never replaces it.</p>
        <button
          className="btn"
          onClick={() => void act(async () => `Backup created: ${(await api.createBackup()).name}`)}
        >
          Create backup now
        </button>
        {msg && (
          <p className="ok-text" role="status">
            {msg}
          </p>
        )}
        {err && <ErrorBox msg={err} />}
        {backups.loading ? (
          <Loading />
        ) : (
          (backups.data ?? []).map((b) => (
            <div className="leafrow" key={b.name}>
              <span>
                {b.name}
                <small>
                  {fmtDate(b.modified)} · {(b.bytes / 1024).toFixed(0)} KB
                </small>
              </span>
              {confirm === b.name ? (
                <span className="row">
                  <button
                    className="btn danger small-btn"
                    onClick={() => {
                      setConfirm(null);
                      void act(
                        async () =>
                          `Restored ${(await api.restoreBackup(b.name)).restored}. A safety copy of the previous data was kept.`,
                      );
                    }}
                  >
                    Confirm restore
                  </button>
                  <button className="btn ghost small-btn" onClick={() => setConfirm(null)}>
                    Cancel
                  </button>
                </span>
              ) : (
                <button className="btn ghost small-btn" onClick={() => setConfirm(b.name)}>
                  Restore
                </button>
              )}
            </div>
          ))
        )}
      </div>
      <div className="card">
        <h2>Your data</h2>
        <p className="muted small">
          Export saves your attempts, answers and reflections as a file. Reset deletes them; a backup is made first, so
          you can undo it from the list above.
        </p>
        <button
          className="btn ghost"
          onClick={() =>
            void act(async () => {
              const blob = new Blob([JSON.stringify(await api.exportData(), null, 2)], { type: 'application/json' });
              const a = document.createElement('a');
              a.href = URL.createObjectURL(blob);
              a.download = `csc-progress-${new Date().toISOString().slice(0, 10)}.json`;
              a.click();
              URL.revokeObjectURL(a.href);
              return 'Progress exported.';
            })
          }
        >
          Export progress (JSON)
        </button>
        <h4>Reset progress</h4>
        <label>
          Type RESET to enable
          <input
            id="reset-confirm"
            value={resetText}
            onChange={(e) => setResetText(e.target.value)}
            autoComplete="off"
          />
        </label>
        <button
          className="btn danger"
          disabled={resetText !== 'RESET'}
          onClick={() =>
            void act(async () => {
              const r = await api.resetProgress(resetText);
              setResetText('');
              return `Deleted ${r.sessions} sessions and ${r.answers} answers. Backup: ${r.backup}`;
            })
          }
        >
          Delete all progress
        </button>
      </div>
      <div className="card">
        <h2>System</h2>
        {health.data ? (
          <dl>
            <dt>Database</dt>
            <dd>{health.data.database}</dd>
            <dt>WordNet</dt>
            <dd>{health.data.wordnet.available ? 'Installed (works offline)' : health.data.wordnet.message}</dd>
          </dl>
        ) : (
          <Loading />
        )}
      </div>
    </div>
  );
}
