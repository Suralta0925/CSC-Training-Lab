import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { ApiError } from '../../services/api';
import { session, subjectsFixture } from '../../test/fixtures';

vi.mock('../../services/api', async () => {
  const actual = await vi.importActual<typeof import('../../services/api')>('../../services/api');
  return { ...actual, api: { subjects: vi.fn(), progress: vi.fn(), createSession: vi.fn(), lesson: vi.fn() } };
});
import { api } from '../../services/api';
import { LessonProvider } from '../../components/Lesson';
import { SubjectPage, Subjects } from './Subjects';

const show = (path: string) =>
  render(
    <LessonProvider>
      <MemoryRouter initialEntries={[path]}>
        <Routes>
          <Route path="/subjects" element={<Subjects />} />
          <Route path="/subjects/:code" element={<SubjectPage />} />
          <Route path="/session/:id" element={<p>session page</p>} />
        </Routes>
      </MemoryRouter>
    </LessonProvider>,
  );
beforeEach(() => {
  vi.resetAllMocks();
  vi.mocked(api.subjects).mockResolvedValue(subjectsFixture());
  vi.mocked(api.progress).mockResolvedValue({
    days_left: 10,
    exam_date: '2027-03-14',
    attempts: 5,
    correct: 3,
    accuracy: 0.6,
    leaves: { 'A1/Synonyms': { code: 'dev', label: 'Developing', attempts: 5, recent: 0.6 } },
  });
});

describe('Subjects page', () => {
  it('lists every subject with topic and category counts and links to it', async () => {
    show('/subjects');
    const link = await screen.findByRole('link', { name: /Verbal Ability/ });
    expect(link).toHaveAttribute('href', '/subjects/A');
    expect(link).toHaveTextContent('1 topics · 1 skills');
    expect(screen.getByRole('link', { name: /Numerical Ability/ })).toBeInTheDocument();
  });
  it('shows the error when the catalogue cannot load', async () => {
    vi.mocked(api.subjects).mockRejectedValue(new ApiError('Cannot reach the server', 0));
    show('/subjects');
    expect(await screen.findByText('Cannot reach the server')).toBeInTheDocument();
  });
});

describe('Subject page', () => {
  it('expands a topic to show its categories, status and a help button only where a lesson exists', async () => {
    show('/subjects/A');
    expect(await screen.findByRole('button', { name: /A1 Vocabulary/ })).toHaveAttribute('aria-expanded', 'true');
    expect(screen.getByText('Synonyms')).toBeInTheDocument();
    expect(screen.getByText('Developing')).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Practice' })).toHaveAttribute('href', '/category?key=A1%2FSynonyms');
  });
  it('filters categories and opens matching topics automatically', async () => {
    show('/subjects/B');
    await userEvent.type(await screen.findByLabelText('Find a skill'), 'percent');
    expect(screen.getByText(/Percentages › Rate/)).toBeInTheDocument();
    await userEvent.clear(screen.getByLabelText('Find a skill'));
    await userEvent.type(screen.getByLabelText('Find a skill'), 'zzz');
    expect(screen.queryByText(/Rate/)).toBeNull();
    expect(screen.getByRole('status')).toHaveTextContent('No skill matches “zzz”');
  });
  it('starts a whole-subject quiz', async () => {
    vi.mocked(api.createSession).mockResolvedValue(session({ id: 9 }));
    show('/subjects/A');
    await userEvent.click(await screen.findByRole('button', { name: /Whole-subject quiz/ }));
    expect(api.createSession).toHaveBeenCalledWith({
      mode: 'subject',
      subject_code: 'A',
      count: 20,
      label: 'Verbal Ability quiz',
    });
    expect(await screen.findByText('session page')).toBeInTheDocument();
  });
  it('reports an unknown subject', async () => {
    show('/subjects/Z');
    expect(await screen.findByText('Subject not found.')).toBeInTheDocument();
  });
});
