import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { beforeEach, describe, expect, it, vi } from 'vitest';

vi.mock('../services/api', async () => {
  const actual = await vi.importActual<typeof import('../services/api')>('../services/api');
  return {
    ...actual,
    api: {
      lesson: vi.fn(),
      lessonSearch: vi.fn(),
      analytics: vi.fn().mockResolvedValue({ leaves: [], recent_leaves: [] }),
    },
  };
});
import { api, ApiError } from '../services/api';
import { HelpButton, LessonProvider, useLesson } from './Lesson';

const ref = (k: string, name: string, has = true) => ({ leaf_key: k, name, group: null, topic: 'T', has_lesson: has });
const lesson = {
  leaf: ref('B1/P/Rate', 'Rate'),
  lesson: {
    id: 'x',
    title: 'Rate',
    status: 'authored' as const,
    overview: 'Overview text.',
    definition: 'Def text.',
    when: 'When text.',
    principles: ['Principle one'],
    formulas: [{ name: 'Percentage', expr: 'P = R × B', note: '' }],
    steps: ['Step one'],
    examples: [{ problem: 'What is 25% of 240?', steps: ['0.25 × 240 = 60'], answer: '60' }],
    mistakes: ['Mistake one'],
    exercises: [{ problem: 'What is 40% of 350?', answer: '140', hint: 'Use 0.40' }],
    covers: [ref('B1/P/Rate', 'Rate')],
    prerequisites: [ref('B1/F/Dec', 'Decimals', false)],
    related: [ref('B1/P/Change', 'Change')],
  },
};
function Page() {
  const { open } = useLesson();
  return (
    <div>
      <HelpButton leafKey="B1/P/Rate" name="Rate" />
      <button onClick={() => open()}>Learn and search</button>
    </div>
  );
}
const mount = () =>
  render(
    <LessonProvider>
      <Page />
    </LessonProvider>,
  );
beforeEach(() => {
  vi.resetAllMocks();
  vi.mocked(api.analytics).mockResolvedValue({ leaves: [], recent_leaves: [] } as never);
});

describe('Concept help panel', () => {
  it('opens a lesson from the ? button and shows every section', async () => {
    vi.mocked(api.lesson).mockResolvedValue(lesson);
    mount();
    await userEvent.click(screen.getByRole('button', { name: 'Learn about Rate' }));
    expect(await screen.findByRole('dialog')).toBeInTheDocument();
    expect(api.lesson).toHaveBeenCalledWith('B1/P/Rate');
    for (const t of [
      'Overview text.',
      'Def text.',
      'Principle one',
      'P = R × B',
      'Step one',
      'What is 25% of 240?',
      '0.25 × 240 = 60',
      'Mistake one',
      'What is 40% of 350?',
    ])
      expect(await screen.findByText(t)).toBeInTheDocument();
    expect(screen.getByText('Decimals')).toBeInTheDocument();
    expect(screen.getByText('No lesson yet')).toBeInTheDocument();
  });
  it('hides exercise answers until asked', async () => {
    vi.mocked(api.lesson).mockResolvedValue(lesson);
    mount();
    await userEvent.click(screen.getByRole('button', { name: 'Learn about Rate' }));
    await screen.findByText('What is 40% of 350?');
    expect(screen.queryByText('140')).not.toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: 'Show answer' }));
    expect(screen.getByText('140')).toBeInTheDocument();
  });
  it('says plainly when there is no lesson yet', async () => {
    vi.mocked(api.lesson).mockResolvedValue({ leaf: ref('A1/Synonyms', 'Synonyms', false), lesson: null });
    mount();
    await userEvent.click(screen.getByRole('button', { name: 'Learn about Rate' }));
    expect(await screen.findByText(/No lesson has been written for “Synonyms” yet/)).toBeInTheDocument();
  });
  it('follows a related concept and shows server errors', async () => {
    vi.mocked(api.lesson).mockResolvedValueOnce(lesson).mockRejectedValueOnce(new ApiError('Concept not found.', 404));
    mount();
    await userEvent.click(screen.getByRole('button', { name: 'Learn about Rate' }));
    await userEvent.click(await screen.findByRole('button', { name: 'Change' }));
    expect(await screen.findByRole('alert')).toHaveTextContent('Concept not found.');
    expect(api.lesson).toHaveBeenLastCalledWith('B1/P/Change');
  });
  it('searches offline data through the API and opens a result', async () => {
    vi.mocked(api.lessonSearch).mockResolvedValue([
      { leaf_key: 'B1/P/Rate', title: 'Rate', topic: 'Percentages', has_lesson: true, score: 9 },
    ]);
    vi.mocked(api.lesson).mockResolvedValue(lesson);
    mount();
    await userEvent.click(screen.getByRole('button', { name: 'Learn and search' }));
    await userEvent.type(screen.getByRole('searchbox'), 'percent');
    await waitFor(() => expect(api.lessonSearch).toHaveBeenCalledWith('percent'));
    await userEvent.click(await screen.findByRole('button', { name: 'Rate' }));
    expect(await screen.findByText('Overview text.')).toBeInTheDocument();
  });
  it('reports an empty search and closes with Escape', async () => {
    vi.mocked(api.lessonSearch).mockResolvedValue([]);
    mount();
    await userEvent.click(screen.getByRole('button', { name: 'Learn and search' }));
    await userEvent.type(screen.getByRole('searchbox'), 'zzz');
    expect(await screen.findByText(/Nothing found for “zzz”/)).toBeInTheDocument();
    await userEvent.keyboard('{Escape}');
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
  });

  it('suggests skills to open when nothing is typed', async () => {
    vi.mocked(api.analytics).mockResolvedValue({
      leaves: [
        {
          key: 'B1/Fractions/Adding',
          name: 'Adding fractions',
          topic: 'Fractions',
          attempts: 5,
          status: { code: 'learning' },
        },
      ],
      recent_leaves: [{ key: 'A1/Synonyms', name: 'Synonyms', topic: 'Vocabulary' }],
    } as never);
    vi.mocked(api.lesson).mockResolvedValue(lesson);
    mount();
    await userEvent.click(screen.getByRole('button', { name: 'Learn and search' }));
    expect(await screen.findByText('Skills that need work')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /Adding fractions/ })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /Synonyms/ })).toBeInTheDocument();
  });
});
