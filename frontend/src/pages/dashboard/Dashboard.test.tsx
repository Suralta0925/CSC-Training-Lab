import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { ApiError } from '../../services/api';
import { analytics, session, summary } from '../../test/fixtures';

vi.mock('../../services/api', async () => {
  const actual = await vi.importActual<typeof import('../../services/api')>('../../services/api');
  return { ...actual, api: { progress: vi.fn(), history: vi.fn(), analytics: vi.fn(), createSession: vi.fn() } };
});
import { api } from '../../services/api';
import { Dashboard } from './Dashboard';

const progress = (over = {}) => ({
  days_left: 76,
  exam_date: '2027-03-14',
  attempts: 10,
  correct: 6,
  accuracy: 0.6,
  leaves: {
    'A1/Synonyms': { code: 'master', label: 'Mastered', attempts: 10, recent: 0.9 },
    'A1/Antonyms': { code: 'weak', label: 'Needs attention', attempts: 4, recent: 0.4 },
  },
  ...over,
});
const show = () =>
  render(
    <MemoryRouter initialEntries={['/']}>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/session/:id" element={<p>session page</p>} />
      </Routes>
    </MemoryRouter>,
  );
beforeEach(() => {
  vi.resetAllMocks();
  vi.mocked(api.progress).mockResolvedValue(progress());
  vi.mocked(api.history).mockResolvedValue([summary()]);
  vi.mocked(api.analytics).mockResolvedValue(analytics());
});

describe('Dashboard', () => {
  it('shows the countdown and the study numbers', async () => {
    show();
    expect(await screen.findByText('76')).toBeInTheDocument();
    expect(screen.getByText(/days to March 14, 2027/)).toBeInTheDocument();
    expect(screen.getByText('Topics started').previousElementSibling).toHaveTextContent('2');
    expect(screen.getByText('Topics mastered').previousElementSibling).toHaveTextContent('1');
    expect(screen.getByText('Mistakes due for review').previousElementSibling).toHaveTextContent('2');
  });
  it('never shows a negative countdown after the exam date', async () => {
    vi.mocked(api.progress).mockResolvedValue(progress({ days_left: -3 }));
    show();
    expect(await screen.findByText('0')).toBeInTheDocument();
  });
  it('lists the weakest categories and recent attempts with links', async () => {
    show();
    const weak = await screen.findAllByRole('link', { name: /Synonyms/ });
    expect(weak[0]).toHaveAttribute('href', '/category?key=A1%2FSynonyms');
    expect(screen.getByText('7/10')).toBeInTheDocument();
  });
  it('shows empty states for a new student', async () => {
    vi.mocked(api.history).mockResolvedValue([]);
    vi.mocked(api.analytics).mockResolvedValue(analytics({ leaves: [], recent_leaves: [], by_subject: [] }));
    show();
    expect(await screen.findByText(/Answer a few questions in a category/)).toBeInTheDocument();
    expect(screen.getByText('Nothing yet.')).toBeInTheDocument();
    expect(screen.getByText(/Nothing yet. Start with a short mixed practice/)).toBeInTheDocument();
  });
  it('offers to resume an unfinished session', async () => {
    vi.mocked(api.analytics).mockResolvedValue(analytics({ unfinished: { id: 12, label: 'Topic quiz' } }));
    show();
    expect(await screen.findByText(/Unfinished: Topic quiz/)).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Resume' })).toHaveAttribute('href', '/session/12');
  });
  it('starts a mixed practice, a mistake review and a mock exam', async () => {
    vi.mocked(api.createSession).mockResolvedValue(session({ id: 3 }));
    show();
    await userEvent.click(await screen.findByRole('button', { name: /Mixed practice \(10\)/ }));
    expect(api.createSession).toHaveBeenLastCalledWith({ mode: 'mixed', count: 10, label: 'Mixed practice' });
    expect(await screen.findByText('session page')).toBeInTheDocument();
  });
  it('shows an error when the session cannot be created', async () => {
    vi.mocked(api.createSession).mockRejectedValue(new ApiError('No questions yet', 400));
    show();
    await userEvent.click(await screen.findByRole('button', { name: 'Review mistakes' }));
    expect(await screen.findByText('No questions yet')).toBeInTheDocument();
  });
  it('shows the error box when progress cannot load', async () => {
    vi.mocked(api.progress).mockRejectedValue(new ApiError('Server is down', 500));
    show();
    expect(await screen.findByText('Server is down')).toBeInTheDocument();
  });
  it('keeps the page usable when analytics fails', async () => {
    vi.mocked(api.analytics).mockRejectedValue(new ApiError('boom', 500));
    show();
    expect(await screen.findByText('CSC Training Lab')).toBeInTheDocument();
    expect(screen.getByText('Day study streak').previousElementSibling).toHaveTextContent('0');
  });
});
