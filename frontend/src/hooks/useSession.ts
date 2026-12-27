import { useCallback, useEffect, useRef, useState } from 'react';
import { api, ApiError } from '../services/api';
import type { SessionView } from '../types/api';

/** Loads one examination session and exposes every action the runner needs. All rules live on the server. */
export function useSession(id: number) {
  const [session, setSession] = useState<SessionView | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const shownAt = useRef<Record<number, number>>({});

  const run = useCallback(async (fn: () => Promise<SessionView>) => {
    setBusy(true);
    setError(null);
    try {
      setSession(await fn());
    } catch (e) {
      setError(e instanceof ApiError ? e.message : 'Something went wrong.');
    } finally {
      setBusy(false);
    }
  }, []);

  useEffect(() => {
    void run(() => api.session(id));
  }, [id, run]);

  return {
    session,
    error,
    busy,
    reload: () => run(() => api.session(id)),
    shown: (pos: number) => {
      shownAt.current[pos] ??= Date.now();
    },
    answer: (pos: number, chosen: number) => {
      const t = shownAt.current[pos] ? (Date.now() - shownAt.current[pos]) / 1000 : undefined;
      return run(() => api.answer(id, pos, chosen, t));
    },
    mark: (pos: number, marked: boolean) => run(() => api.mark(id, pos, marked)),
    reflect: (pos: number, cat: string | null, text: string | null) => run(() => api.reflect(id, pos, cat, text)),
    submit: () => run(() => api.submit(id)),
  };
}
