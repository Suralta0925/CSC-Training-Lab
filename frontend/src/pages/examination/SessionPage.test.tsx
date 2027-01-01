import { render, screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { answered, question, session } from '../../test/fixtures';
import type { SessionView } from '../../types/api';

vi.mock('../../services/api', async () => {
  const actual = await vi.importActual<typeof import('../../services/api')>('../../services/api');
  return {
    ...actual,
    api: {
      session: vi.fn(),
      answer: vi.fn(),
      mark: vi.fn(),
      reflect: vi.fn(),
      submit: vi.fn(),
      errorCategories: vi.fn(),
    },
  };
});
import { api } from '../../services/api';
import { SessionPage } from './SessionPage';

const mocked = vi.mocked(api);
const open = () =>
  render(
    <MemoryRouter initialEntries={['/session/7']}>
      <Routes>
        <Route path="/session/:id" element={<SessionPage />} />
        <Route path="/" element={<p>home</p>} />
      </Routes>
    </MemoryRouter>,
  );
const load = (s: SessionView) => mocked.session.mockResolvedValue(s);

beforeEach(() => {
  vi.resetAllMocks();
  mocked.errorCategories.mockResolvedValue(['Careless mistake', 'Guessed the answer']);
});

describe('practice session', () => {
  it('keeps keyboard focus on the chosen option after answering', async () => {
    load(session());
    mocked.answer.mockResolvedValue(session({}, [answered(0, 1, 0), question(1), question(2)]));
    open();
    const beta = await screen.findByRole('button', { name: /beta/ });
    beta.focus();
    await userEvent.keyboard('{Enter}');
    await screen.findByText(/Not quite/);
    expect(screen.getByRole('button', { name: /beta/ })).toHaveFocus();
  });

  it('shows the first question, its options and progress', async () => {
    load(session());
    open();
    expect(await screen.findByText('Question 1?')).toBeInTheDocument();
    expect(screen.getByText(/Question 1 of 3/)).toBeInTheDocument();
    for (const o of ['alpha', 'beta', 'gamma', 'delta'])
      expect(screen.getByRole('button', { name: new RegExp(o) })).toBeEnabled();
  });

  it('sends the chosen option and then shows per-option feedback and locks the answer', async () => {
    load(session());
    mocked.answer.mockResolvedValue(session({}, [answered(0, 1, 0), question(1), question(2)]));
    open();
    await userEvent.click(await screen.findByRole('button', { name: /beta/ }));
    expect(mocked.answer).toHaveBeenCalledWith(7, 0, 1, expect.anything());
    expect(await screen.findByText(/Not quite/)).toBeInTheDocument();
    expect(screen.getByText('why a')).toBeInTheDocument();
    expect(screen.getByText('why d')).toBeInTheDocument();
    for (const b of screen.getAllByRole('button', { name: /alpha|beta|gamma|delta/ }))
      expect(b).toHaveAttribute('aria-disabled', 'true');
  });

  it('after a wrong answer states the correct answer first, offers the lesson, and folds the note', async () => {
    load(session());
    mocked.answer.mockResolvedValue(session({}, [answered(0, 1, 0), question(1), question(2)]));
    open();
    await userEvent.click(await screen.findByRole('button', { name: /beta/ }));
    expect(await screen.findByText(/The answer is/)).toHaveTextContent('The answer is A');
    expect(screen.getByRole('button', { name: 'Open the lesson for this skill' })).toBeInTheDocument();
    const note = screen.getByText('Add a note about this mistake (optional)').closest('details');
    expect(note).not.toHaveAttribute('open');
    expect(screen.getByText('Why the other options do not fit')).toBeInTheDocument();
  });

  it('shows the reflection form for a wrong answer and saves it', async () => {
    load(session({}, [answered(0, 1, 0), question(1)]));
    mocked.reflect.mockResolvedValue(session({}, [answered(0, 1, 0), question(1)]));
    open();
    await userEvent.selectOptions(await screen.findByLabelText(/What kind of mistake/), 'Careless mistake');
    await userEvent.type(screen.getByLabelText(/What will you do differently/), 'Read slowly');
    await userEvent.click(screen.getByRole('button', { name: 'Save reflection' }));
    expect(mocked.reflect).toHaveBeenCalledWith(7, 0, 'Careless mistake', 'Read slowly');
  });

  it('navigates with Next, Previous and the question grid, and marks for review', async () => {
    load(session());
    mocked.mark.mockResolvedValue(session({}, [question(0, { marked: true }), question(1), question(2)]));
    open();
    await screen.findByText('Question 1?');
    await userEvent.click(screen.getByRole('button', { name: 'Next' }));
    expect(screen.getByText('Question 2?')).toBeInTheDocument();
    await userEvent.click(
      within(screen.getByRole('navigation', { name: 'Question navigator' })).getByRole('button', {
        name: /Question 3/,
      }),
    );
    expect(screen.getByText('Question 3?')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Next' })).toBeDisabled();
    await userEvent.click(screen.getByRole('button', { name: 'Previous' }));
    await userEvent.click(screen.getByRole('button', { name: 'Previous' }));
    await userEvent.click(screen.getByRole('button', { name: 'Mark for review' }));
    expect(mocked.mark).toHaveBeenCalledWith(7, 0, true);
  });

  it('asks for confirmation before submitting and warns about unanswered questions', async () => {
    load(session());
    mocked.submit.mockResolvedValue(
      session({ submitted_at: '2026-12-23T09:10:00', score: 0 }, [answered(0, 1, 0), question(1), question(2)]),
    );
    open();
    await userEvent.click(await screen.findByRole('button', { name: 'Finish session' }));
    expect(screen.getByText(/3 questions are unanswered/)).toBeInTheDocument();
    expect(mocked.submit).not.toHaveBeenCalled();
    await userEvent.click(screen.getByRole('button', { name: 'Keep working' }));
    expect(screen.queryByText(/unanswered/)).not.toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: 'Finish session' }));
    await userEvent.click(screen.getByRole('button', { name: 'Yes, submit' }));
    expect(mocked.submit).toHaveBeenCalledWith(7);
  });
});

describe('timed examination', () => {
  it('shows a countdown, hides feedback after answering and allows changing the answer', async () => {
    const s = session({ deadline_at: '2026-12-23T12:10:00', remaining_s: 3725 }, [
      question(0, { chosen: 1 }),
      question(1),
    ]);
    load(s);
    mocked.answer.mockResolvedValue(s);
    open();
    expect(await screen.findByRole('timer')).toHaveTextContent('1:02:0');
    expect(screen.getByText(/answers are shown after you submit/)).toBeInTheDocument();
    expect(screen.queryByText('why a')).not.toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: /gamma/ }));
    expect(mocked.answer).toHaveBeenCalledWith(7, 0, 2, expect.anything());
    expect(screen.getByRole('button', { name: 'Submit examination' })).toBeInTheDocument();
  });
});

describe('results and errors', () => {
  it('shows the score and lets the learner review each question', async () => {
    load(
      session({ submitted_at: '2026-12-23T09:10:00', score: 1, answered: 2 }, [
        answered(0, 0, 0),
        answered(1, 2, 1),
        question(2),
      ]),
    );
    open();
    expect(await screen.findByText(/results/)).toBeInTheDocument();
    expect(screen.getByText('1 / 3')).toBeInTheDocument();
    expect(screen.getByText('33%')).toBeInTheDocument();
    expect(screen.getByText('Skipped')).toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: /Question 2\?/ }));
    expect(await screen.findAllByText(/why b/)).not.toHaveLength(0);
  });

  it('shows a retryable error when the session cannot be loaded', async () => {
    mocked.session.mockRejectedValueOnce(new (await import('../../services/api')).ApiError('Session not found.', 404));
    open();
    expect(await screen.findByRole('alert')).toHaveTextContent('Session not found.');
    mocked.session.mockResolvedValue(session());
    await userEvent.click(screen.getByRole('button', { name: 'Try again' }));
    await waitFor(() => expect(screen.getByText('Question 1?')).toBeInTheDocument());
  });
});
