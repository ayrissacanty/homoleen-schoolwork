// Shared bell schedule. K-12 day periods + adult evening sessions at the Academy. Friday = test day.
export const PERIODS = [
  { id: 'home', name: 'Homeroom', s: 7.75, e: 8.0 },
  { id: 'p1', name: 'Period 1', s: 8.0, e: 8.83, cls: 1 },
  { id: 'p2', name: 'Period 2', s: 8.92, e: 9.75, cls: 2 },
  { id: 'p3', name: 'Period 3', s: 9.83, e: 10.67, cls: 3 },
  { id: 'recess', name: 'Recess / Break', s: 10.67, e: 11.0, brk: true },
  { id: 'p4', name: 'Period 4', s: 11.0, e: 11.83, cls: 4 },
  { id: 'lunch', name: 'Lunch', s: 11.83, e: 12.5, lunch: true },
  { id: 'p5', name: 'Period 5', s: 12.5, e: 13.33, cls: 5 },
  { id: 'p6', name: 'Period 6', s: 13.42, e: 14.25, cls: 6 },
  { id: 'club', name: 'Clubs & Tutoring', s: 14.25, e: 15.25, club: true },
];
export const ADULT_SESSIONS = [{ id: 'a1', name: 'Morning Session', s: 9, e: 10.5, cls: 1 }, { id: 'a2', name: 'Afternoon Session', s: 13, e: 14.5, cls: 2 }, { id: 'a3', name: 'Evening Session', s: 18, e: 19.5, cls: 3 }];
export const isSchoolDay = dow => dow >= 1 && dow <= 5;
export function periodAt(h, list = PERIODS) { for (const p of list) if (h >= p.s && h < p.e) return p; return null; }
export function nextPeriod(h, list = PERIODS) { return list.find(p => p.s > h) || null; }
export const fmtH = h => { const H = Math.floor(h), m = Math.round((h - H) * 60); const hh = ((H + 11) % 12) + 1; return `${hh}:${String(m).padStart(2, '0')} ${H < 12 ? 'AM' : 'PM'}`; };
// assessment cadence (staggered so not every class quizzes on the same day): quiz when (lessonIndex + offset) % 3 == 2; test on Fridays
export function assessmentFor(courseIdx, dow, lessonNo) { if (dow === 5) return 'test'; if ((lessonNo + courseIdx) % 3 === 2) return 'quiz'; return null; }
