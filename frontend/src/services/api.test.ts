import { afterEach, describe, expect, it, vi } from 'vitest';
import { api, ApiError } from './api';

const respond = (status: number, body: unknown) =>
  vi.fn().mockResolvedValue({ ok: status < 400, status, json: async () => body });
afterEach(() => vi.unstubAllGlobals());

describe('api client', () => {
  it('returns parsed JSON on success', async () => {
    vi.stubGlobal('fetch', respond(200, [{ code: 'A' }]));
    expect(await api.subjects()).toEqual([{ code: 'A' }]);
  });
  it('surfaces the server message for 4xx errors', async () => {
    vi.stubGlobal('fetch', respond(409, { detail: 'There are no missed questions to review yet.' }));
    await expect(api.createSession({ mode: 'mistakes' })).rejects.toMatchObject({
      status: 409,
      message: 'There are no missed questions to review yet.',
    });
  });
  it('joins validation messages', async () => {
    vi.stubGlobal('fetch', respond(422, { detail: [{ msg: 'bad count' }, { msg: 'bad mode' }] }));
    await expect(api.createSession({ mode: 'topic' })).rejects.toThrow('bad count; bad mode');
  });
  it('explains an unreachable server in plain words', async () => {
    vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new TypeError('Failed to fetch')));
    const e = await api.health().catch((x) => x);
    expect(e).toBeInstanceOf(ApiError);
    expect(e.status).toBe(0);
    expect(e.message).toMatch(/Cannot reach the app on this computer.*press Try again/);
  });
  it('falls back to a generic message when the error body is not JSON', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn().mockResolvedValue({
        ok: false,
        status: 500,
        json: async () => {
          throw new Error('no json');
        },
      }),
    );
    await expect(api.progress()).rejects.toThrow('Request failed (500)');
  });
  it('sends the chosen option and elapsed time when answering', async () => {
    const f = respond(200, {});
    vi.stubGlobal('fetch', f);
    await api.answer(3, 2, 1, 4.5);
    expect(f).toHaveBeenCalledWith(
      '/api/sessions/3/answers/2',
      expect.objectContaining({ method: 'PUT', body: JSON.stringify({ chosen: 1, time_spent_s: 4.5 }) }),
    );
  });
});
