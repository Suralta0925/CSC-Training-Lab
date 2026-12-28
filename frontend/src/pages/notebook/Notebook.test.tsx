import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { ApiError } from '../../services/api';
import { mistake, session } from '../../test/fixtures';

vi.mock('../../services/api', async () => {
  const actual = await vi.importActual<typeof import('../../services/api')>('../../services/api');
  return { ...actual, api: { mistakes: vi.fn(), createSession: vi.fn() } };
});
import { api } from '../../services/api';
import { Notebook } from './Notebook';

const show = () =>
  render(
    <MemoryRouter initialEntries={['/notebook']}>
      <Routes>
        <Route path="/notebook" element={<Notebook />} />
        <Route path="/session/:id" element={<p>session page</p>} />
      </Routes>
    </MemoryRouter>,
  );
beforeEach(() => vi.resetAllMocks());

describe('Notebook page', () => {
  it('shows each mistake with its current status', async () => {
    vi.mocked(api.mistakes).mockResolvedValue([
      mistake(),
      mistake({ hash: 'h2', stem: 'Another one', status: 'consistent', correct: 4, attempts: 4 }),
    ]);
    show();
    expect(await screen.findByText(/Which word means happy/)).toBeInTheDocument();
    expect(screen.getByText('Still incorrect')).toBeInTheDocument();
    expect(screen.getByText('Consistently correct')).toBeInTheDocument();
    expect(screen.getByText(/1\/3 correct/)).toBeInTheDocument();
  });
  it('starts a mistake review session', async () => {
    vi.mocked(api.mistakes).mockResolvedValue([mistake()]);
    vi.mocked(api.createSession).mockResolvedValue(session({ id: 42 }));
    show();
    await userEvent.click(await screen.findByRole('button', { name: 'Review these questions' }));
    expect(api.createSession).toHaveBeenCalledWith({ mode: 'mistakes', count: 20, label: 'Mistake review' });
    expect(await screen.findByText('session page')).toBeInTheDocument();
  });
  it('shows why a review could not start', async () => {
    vi.mocked(api.mistakes).mockResolvedValue([mistake()]);
    vi.mocked(api.createSession).mockRejectedValue(new ApiError('No questions available', 400));
    show();
    await userEvent.click(await screen.findByRole('button', { name: 'Review these questions' }));
    expect(await screen.findByText('No questions available')).toBeInTheDocument();
  });
  it('has an empty state without a review button', async () => {
    vi.mocked(api.mistakes).mockResolvedValue([]);
    show();
    expect(await screen.findByText('No mistakes recorded yet.')).toBeInTheDocument();
    expect(screen.queryByRole('button', { name: 'Review these questions' })).toBeNull();
  });
});
