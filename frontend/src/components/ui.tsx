import type { ReactNode } from 'react';

export const pct = (x: number | null | undefined) => (x == null ? '—' : Math.round(x * 100) + '%');
export const Loading = ({ what = 'Loading' }: { what?: string }) => (
  <p className="muted" role="status">
    {what}…
  </p>
);
export const ErrorBox = ({ msg, retry }: { msg: string; retry?: () => void }) => (
  <div className="err" role="alert">
    <p>{msg}</p>
    {retry && (
      <button className="btn ghost small-btn" onClick={retry}>
        Try again
      </button>
    )}
  </div>
);
export const Badge = ({ code, label }: { code: string; label: string }) => (
  <span className={'badge ' + code}>{label}</span>
);
export const Card = ({ children }: { children: ReactNode }) => <div className="card">{children}</div>;
export const fmtDate = (iso: string) => new Date(iso).toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' });
