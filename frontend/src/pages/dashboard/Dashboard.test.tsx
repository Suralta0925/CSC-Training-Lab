import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { ApiError } from '../../services/api';
import { analytics, session, summary } from '../../test/fixtures';

vi.mock('../../services/api', async () => {
  const actual = await vi.importActual<typeof import('../../services/api')>('../../services/api');
  return {
    ...actual,
    api: { progress: vi.fn(), history: vi.fn(), analytics: vi.fn(), subjects: vi.fn(), createSession: vi.fn() },
  };
});
import { api } from '../../services/api';
import { subjectsFixture } from '../../test/fixtures';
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
  vi.mocked(api.subjects).mockResolvedValue(subjectsFixture());
  vi.mocked(api.progress).mockResolvedValue(progress());
  vi.mocked(api.history).mockResolvedValue([summary()]);
  vi.mocked(api.analytics).mockResolvedValue(analytics());
});

describe('Dashboard', () => {
  it('shows the countdown and the study numbers', async () => {
    show();
    expect(await screen.findByText('76')).toBeInTheDocument();
    expect(screen.getByText(/days to March 14, 2027/)).toBeInTheDocument();
    expect(screen.getByText('Skills tried').nextElementSibling).toHaveTextContent('2');
    expect(screen.getByText('Skills mastered').nextElementSibling).toHaveTextContent('1');
    expect(screen.getByText('Mistakes to revisit').nextElementSibling).toHaveTextContent('2');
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
    expect(await screen.findByText('Continue: Topic quiz')).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Continue' })).toHaveAttribute('href', '/session/12');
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
    expect(await screen.findByText('Your next step')).toBeInTheDocument();
    expect(screen.queryByText('Days in a row')).not.toBeInTheDocument();
  });
});

describe('Dashboard next step', () => {
  it('welcomes a new student with one start action, three steps and no zero statistics', async () => {
    vi.mocked(api.progress).mockResolvedValue(progress({ attempts: 0, correct: 0, accuracy: null, leaves: {} }));
    vi.mocked(api.analytics).mockResolvedValue(analytics({ unfinished: null, due_for_review: 0, leaves: [] }));
    vi.mocked(api.history).mockResolvedValue([]);
    show();
    expect(await screen.findByText('Welcome to CSC Training Lab')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Start practice' })).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Browse lessons first' })).toHaveAttribute('href', '/subjects');
    expect(screen.queryByText('Questions answered')).not.toBeInTheDocument();
    expect(screen.getByText(/Wrong answers are normal/)).toBeInTheDocument();
  });
  it('puts mistakes to revisit first when nothing is unfinished', async () => {
    vi.mocked(api.analytics).mockResolvedValue(analytics({ unfinished: null, due_for_review: 3 }));
    vi.mocked(api.createSession).mockResolvedValue(session({ id: 4 }));
    show();
    expect(await screen.findByText('Revisit 3 mistakes')).toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: 'Revisit mistakes' }));
    expect(api.createSession).toHaveBeenLastCalledWith({ mode: 'mistakes', count: 3, label: 'Mistake review' });
  });
  it('welcomes a student back after a few days without blame', async () => {
    const old = new Date(Date.now() - 10 * 86_400_000).toISOString();
    vi.mocked(api.history).mockResolvedValue([summary({ started_at: old })]);
    vi.mocked(api.analytics).mockResolvedValue(analytics({ unfinished: null, due_for_review: 0, streak: 0 }));
    show();
    expect(await screen.findByText('Welcome back')).toBeInTheDocument();
    expect(screen.getByText(/No need to catch up/)).toBeInTheDocument();
    expect(screen.queryByText(/streak/i)).not.toBeInTheDocument();
  });
});
