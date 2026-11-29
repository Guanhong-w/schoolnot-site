type KidsLike = { data: { day: number } };
type NoteLike = { data: { date: Date; draft?: boolean } };

export function sortKids<T extends KidsLike>(entries: T[]): T[] {
  return [...entries].sort((a, b) => b.data.day - a.data.day);
}

export function publishedNotes<T extends NoteLike>(entries: T[]): T[] {
  return entries
    .filter((e) => !e.data.draft)
    .sort((a, b) => b.data.date.getTime() - a.data.date.getTime());
}

export const pad2 = (n: number) => String(n).padStart(2, '0');
