import { readFile } from 'node:fs/promises';
const text = await readFile(new URL('./input.txt', import.meta.url), 'utf8');

let splittedInput = text.split('')
