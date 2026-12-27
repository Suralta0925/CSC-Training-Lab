import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { analytics, session } from '../../test/fixtures';

vi.mock('../../services/api', async () => {
  const actual = await vi.importActual<typeof import('../../services/api')>('../../services/api');
  return { ...actual, api: { subjects: vi.fn(), analytics: vi.fn(), createSession: vi.fn() } };
});
import { api, ApiError } from '../../services/api';
import { CategoryPage } from './CategoryPage';

const subjects = [
  {
    code: 'A',
    name: 'Verbal Ability',
    description: '',
    topics: [
      {
        code: 'A1',
        name: 'Vocabulary',
        leaves: [{ key: 'A1/Synonyms', name: 'Synonyms', group: null, curated: 203, generated: true, lesson: false }],
      },
    ],
  },
];
const open = (key = 'A1/Synonyms') =>
  render(
    <MemoryRouter initialEntries={[`/category?key=${encodeURIComponent(key)}`]}>
      <Routes>
        <Route path="/category" element={<CategoryPage />} />
        <Route path="/session/:id" element={<p>session page</p>} />
      </Routes>
    </MemoryRouter>,
  );
beforeEach(() => {
  vi.resetAllMocks();
  vi.mocked(api.subjects).mockResolvedValue(subjects);
  vi.mocked(api.analytics).mockResolvedValue(analytics());
});

describe('Category practice setup', () => {
  it("shows this category's stats and starts a session with the chosen difficulty and length", async () => {
    vi.mocked(api.createSession).mockResolvedValue(session({ id: 42 }));
    open();
    expect(await screen.findByRole('heading', { name: 'Synonyms' })).toBeInTheDocument();
    expect(screen.getByText('Needs attention')).toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: 'Difficult' }));
    await userEvent.click(screen.getByRole('button', { name: '15' }));
    await userEvent.click(screen.getByRole('button', { name: 'Start practice' }));
    expect(api.createSession).toHaveBeenCalledWith({
      mode: 'topic',
      leaf_keys: ['A1/Synonyms'],
      count: 15,
      difficulty: 3,
      label: 'Synonyms',
    });
    expect(await screen.findByText('session page')).toBeInTheDocument();
  });
  it('defaults to mixed difficulty and 10 questions', async () => {
    vi.mocked(api.createSession).mockResolvedValue(session({ id: 1 }));
    open();
    await userEvent.click(await screen.findByRole('button', { name: 'Start practice' }));
    expect(api.createSession).toHaveBeenCalledWith(expect.objectContaining({ count: 10, difficulty: null }));
  });
  it('shows the server message when a session cannot be started', async () => {
    vi.mocked(api.createSession).mockRejectedValue(new ApiError('No questions available.', 409));
    open();
    await userEvent.click(await screen.findByRole('button', { name: 'Start practice' }));
    expect(await screen.findByRole('alert')).toHaveTextContent('No questions available.');
    expect(screen.getByRole('button', { name: 'Start practice' })).toBeEnabled();
  });
  it('reports an unknown category', async () => {
    open('Z9/Nope');
    expect(await screen.findByRole('alert')).toHaveTextContent('Category not found.');
  });
});
