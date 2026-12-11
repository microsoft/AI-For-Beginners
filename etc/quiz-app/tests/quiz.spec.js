import { test, expect } from '@playwright/test';
import { readFileSync } from 'node:fs';
import { URL } from 'node:url';

const english = JSON.parse(readFileSync(
  new URL('../src/assets/translations/en/lesson-1.json', import.meta.url),
  'utf8',
))[0];
const spanish = JSON.parse(readFileSync(
  new URL('../src/assets/translations/es/lesson-1.json', import.meta.url),
  'utf8',
))[0];

test('lists quizzes and preserves answer feedback and completion', async ({ page }) => {
  const errors = [];
  page.on('pageerror', (error) => errors.push(error.message));
  const quiz = english.quizzes[0];
  await page.goto('/');
  await page.getByRole('link', { name: quiz.title, exact: true }).click();
  await expect(page.getByRole('heading', { level: 1 })).toHaveText(quiz.title);
  const incorrect = quiz.quiz[0].answerOptions.find((answer) => !answer.isCorrect);
  await page.getByRole('button', { name: incorrect.answerText, exact: true }).click();
  await expect(page.locator('.error')).toHaveText(english.error);
  for (const question of quiz.quiz) {
    await expect(page.getByRole('heading', { level: 2 })).toHaveText(question.questionText);
    const correct = question.answerOptions.find((answer) => answer.isCorrect);
    await page.getByRole('button', { name: correct.answerText, exact: true }).click();
  }
  await expect(page.locator('.complete')).toHaveText(english.complete);
  await expect(page.locator('.error')).toHaveCount(0);
  expect(errors).toEqual([]);
});

test('supports direct localized links and language changes during a quiz', async ({ page }) => {
  const quiz = english.quizzes[0];
  await page.goto(`/quiz/${quiz.id}?loc=es`);
  await expect(page.getByRole('combobox', { name: 'locale' })).toHaveValue('es');
  await expect(page.getByRole('heading', { level: 1 })).toHaveText(spanish.quizzes[0].title);
  await page.getByRole('combobox', { name: 'locale' }).selectOption('en');
  await expect(page.getByRole('heading', { level: 1 })).toHaveText(quiz.title);
  const correct = quiz.quiz[0].answerOptions.find((answer) => answer.isCorrect);
  await page.getByRole('button', { name: correct.answerText, exact: true }).click();
  await page.getByRole('combobox', { name: 'locale' }).selectOption('es');
  await expect(page.getByRole('heading', { level: 2 })).toHaveText(
    spanish.quizzes[0].quiz[0].questionText,
  );
  await page.getByRole('link', { name: 'Home', exact: true }).click();
  await expect(page.getByRole('link', { name: spanish.quizzes[0].title, exact: true })).toBeVisible();
});

for (const locale of ['unsupported', '__proto__', 'constructor', 'en&loc=es']) {
  test(`uses English for unsupported locale ${locale}`, async ({ page }) => {
    const errors = [];
    page.on('pageerror', (error) => errors.push(error.message));
    await page.goto(`/?loc=${locale}`);
    await expect(page.getByRole('combobox', { name: 'locale' })).toHaveValue('en');
    await expect(page.getByRole('link', { name: english.quizzes[0].title, exact: true })).toBeVisible();
    expect(errors).toEqual([]);
  });
}

test('shows the not-found page for an unknown route', async ({ page }) => {
  await page.goto('/not-a-quiz');
  await expect(page.getByText('Sorry, wrong number!', { exact: true })).toBeVisible();
});
