// Runs only inside the unprivileged per-case container.
import fs from 'node:fs';
const write = process.stdout.write.bind(process.stdout);
// Keep the one trusted result write private to this module. Learner code gets
// stderr for ordinary diagnostics; it cannot print a forged envelope or exit
// before solve(input) is invoked through the normal public stream methods.
const deny = () => { throw new Error('The checker owns this process output and exit channel.'); };
process.stdout.write = deny;
process.exit = deny;
process.reallyExit = deny;
console.log = (...values) => process.stderr.write(values.join(' ') + '\n');
try {
  const submission = await import('/work/submission.mjs');
  const input = JSON.parse(fs.readFileSync('/work/input.json', 'utf8'));
  const value = await submission.solve(input);
  if (value === undefined) throw new TypeError('solve(input) returned undefined; return the required JSON value.');
  write(JSON.stringify({kind: 'result', value, input_after: input}));
} catch (error) {
  const stackExhausted = error instanceof RangeError && error.message === 'Maximum call stack size exceeded';
  write(JSON.stringify({kind: stackExhausted ? 'resource_unavailable' : 'student_error', message: `${error?.name ?? 'Thrown value'}: ${error?.message ?? String(error)}`}));
}
