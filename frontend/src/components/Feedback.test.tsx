import { render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';
import { Feedback } from './Feedback';
import { LessonProvider } from './Lesson';
import type { QuestionView } from '../types/api';

const base = {
  leaf: 'A3/Subject-verb agreement',
  stem: 'Which sentence is grammatically correct?',
  options: ['He go home.', 'He goes home.'],
  answer: 1,
  chosen: 0,
  is_correct: false,
  revealed: true,
  explanations: ['Wrong form.', 'Right form.'],
  extra: {},
} as unknown as QuestionView;

function show(q: QuestionView) {
  return render(
    <LessonProvider>
      <Feedback q={q} categories={[]} onReflect={vi.fn()} />
    </LessonProvider>,
  );
}

describe('Feedback corrected sentence', () => {
  it('shows the corrected sentence when the question has one', () => {
    show({ ...base, extra: { corrected: 'He goes home.' } });
    expect(screen.getByText(/Corrected sentence/)).toHaveTextContent('He goes home.');
  });
  it('shows nothing extra for other questions', () => {
    show(base);
    expect(screen.queryByText(/Corrected sentence/)).toBeNull();
  });
  it('still shows worked steps for a numerical question once revealed', () => {
    show({ ...base, leaf: 'B1/Percentages', extra: { steps: ['25% of 240 = 240 / 4', '= 60'] } });
    expect(screen.getByText('Worked steps')).toBeInTheDocument();
    expect(screen.getByText('= 60')).toBeInTheDocument();
  });
  it('shows no feedback block for an unrevealed question', () => {
    show({ ...base, revealed: false, answer: null, explanations: null, extra: {} });
    expect(screen.queryByText('Worked steps')).toBeNull();
    expect(screen.queryByText(/Corrected sentence/)).toBeNull();
  });
});
