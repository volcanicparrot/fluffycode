// Runs only inside the unprivileged per-case container.
import fs from 'node:fs';
// Duplicate the parent result pipe, then hide fd1 from imported learner code.
// The final result uses the private duplicate; ordinary fs.writeSync(1, ...)
// therefore reaches /dev/null. A native exit before the final write yields no
// result and is unavailable rather than a pass.
const trustedFd = fs.openSync('/proc/self/fd/1', 'w');
fs.closeSync(1);
const sinkFd = fs.openSync('/dev/null', 'w');
if (sinkFd !== 1) throw new Error('Could not reserve the learner output sink.');
const write = (text) => fs.writeSync(trustedFd, text);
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
  const channelViolation = error instanceof Error && error.message === 'The checker owns this process output and exit channel.';
  write(JSON.stringify({kind: stackExhausted || channelViolation ? 'resource_unavailable' : 'student_error', message: `${error?.name ?? 'Thrown value'}: ${error?.message ?? String(error)}`}));
}
