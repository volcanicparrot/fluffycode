type PythonValue = number | string;
type TokenKind = 'number' | 'name' | 'string' | '+' | '-' | '*' | '/' | '(' | ')';
const operators: Record<string, TokenKind> = { '+': '+', '-': '-', '*': '*', '/': '/', '(': '(', ')': ')' };
const MAX_VALUE_CHARS = 16_000;
const MAX_OUTPUT_CHARS = 65_536;

interface Token {
    kind: TokenKind;
    value: PythonValue | string;
}

function tokenize(source: string): Token[] {
    const tokens: Token[] = [];
    let index = 0;
    while (index < source.length) {
        const char = source[index];
        if (/\s/.test(char)) { index++; continue; }
        if (/[0-9.]/.test(char)) {
            const match = source.slice(index).match(/^(?:\d+\.?\d*|\.\d+)/);
            if (!match) throw new Error('Check the number in this expression.');
            const number = Number(match[0]);
            if (!Number.isFinite(number)) throw new Error('Keep numbers within the mini sandbox limits.');
            tokens.push({ kind: 'number', value: number });
            index += match[0].length;
            continue;
        }
        if (/[A-Za-z_]/.test(char)) {
            const match = source.slice(index).match(/^[A-Za-z_]\w*/)!;
            tokens.push({ kind: 'name', value: match[0] });
            index += match[0].length;
            continue;
        }
        if (char === '"' || char === "'") {
            let value = '';
            let closed = false;
            index++;
            while (index < source.length) {
                const next = source[index++];
                if (next === char) { closed = true; break; }
                if (next === '\\' && index < source.length) {
                    const escaped = source[index++];
                    value += escaped === 'n' ? '\n' : escaped === 't' ? '\t' : escaped;
                } else value += next;
            }
            if (!closed) throw new Error('Add a closing quote to finish this text value.');
            tokens.push({ kind: 'string', value });
            continue;
        }
        const operator = operators[char];
        if (operator) {
            tokens.push({ kind: operator, value: char });
            index++;
            continue;
        }
        throw new Error(`“${char}” is not supported in this mini sandbox.`);
    }
    return tokens;
}

function parseExpression(source: string, values: Record<string, PythonValue>): PythonValue {
    const tokens = tokenize(source);
    let cursor = 0;
    const factor = (): PythonValue => {
        const token = tokens[cursor++];
        if (!token) throw new Error('Add a value after the operator.');
        if (token.kind === '+' || token.kind === '-') {
            const value = factor();
            if (typeof value !== 'number') throw new Error('A plus or minus sign needs a number.');
            return token.kind === '-' ? -value : value;
        }
        if (token.kind === '(') {
            const value = expression();
            if (tokens[cursor++]?.kind !== ')') throw new Error('Add a closing parenthesis.');
            return value;
        }
        if (token.kind === 'number' || token.kind === 'string') return token.value;
        if (token.kind === 'name') {
            const name = String(token.value);
            if (!Object.hasOwn(values, name)) throw new Error(`“${name}” has no value yet. Give it a value before using it.`);
            return values[name];
        }
        throw new Error('Use a number, text value, name, or parenthesized expression here.');
    };
    const term = (): PythonValue => {
        let value = factor();
        while (tokens[cursor]?.kind === '*' || tokens[cursor]?.kind === '/') {
            const operator = tokens[cursor++].kind;
            const right = factor();
            if (typeof value !== 'number' || typeof right !== 'number') throw new Error('Multiplication and division need numbers.');
            if (operator === '/' && right === 0) throw new Error('A number cannot be divided by zero.');
            value = operator === '*' ? value * right : value / right;
            if (!Number.isFinite(value)) throw new Error('Keep arithmetic results within the mini sandbox limits.');
        }
        return value;
    };
    const expression = (): PythonValue => {
        let value = term();
        while (tokens[cursor]?.kind === '+' || tokens[cursor]?.kind === '-') {
            const operator = tokens[cursor++].kind;
            const right = term();
            if (operator === '+' && typeof value === 'string' && typeof right === 'string') {
                value += right;
                if (value.length > MAX_VALUE_CHARS) throw new Error('Keep text values under 16,000 characters.');
            } else if (typeof value === 'number' && typeof right === 'number') {
                value = operator === '+' ? value + right : value - right;
                if (!Number.isFinite(value)) throw new Error('Keep arithmetic results within the mini sandbox limits.');
            } else throw new Error('Use + with two numbers or two pieces of text.');
        }
        return value;
    };
    if (!tokens.length) throw new Error('Write a value to evaluate.');
    const value = expression();
    if (cursor !== tokens.length) throw new Error('Check the expression near the end of this line.');
    return value;
}

export function runPythonMini(source: string): string {
    if (source.length > 3000) throw new Error('Keep this mini program under 3,000 characters.');
    const lines = source.split(/\r?\n/);
    if (lines.length > 40) throw new Error('Keep this mini program to 40 lines or fewer.');
    const values: Record<string, PythonValue> = Object.create(null) as Record<string, PythonValue>;
    const output: string[] = [];
    let outputSize = 0;
    const evaluateValue = (sourceExpression: string, lineNumber: number): PythonValue => {
        const expression = sourceExpression.trim();
        const fstring = expression.match(/^f(["'])([\s\S]*)\1$/);
        if (!fstring) {
            const value = parseExpression(expression, values);
            if (typeof value === 'string' && value.length > MAX_VALUE_CHARS) {
                throw new Error(`Line ${lineNumber}: keep text values under ${MAX_VALUE_CHARS.toLocaleString()} characters.`);
            }
            return value;
        }
        let formattedSize = 0;
        const formatted = fstring[2].replace(/\{([^{}]+)\}/g, (_match, part: string) => {
            const value = String(parseExpression(part, values));
            formattedSize += value.length;
            if (formattedSize > MAX_VALUE_CHARS) throw new Error(`Line ${lineNumber}: keep text values under ${MAX_VALUE_CHARS.toLocaleString()} characters.`);
            return value;
        });
        if (/[{}]/.test(formatted)) throw new Error(`Line ${lineNumber}: check the braces in this formatted string.`);
        if (formatted.length > MAX_VALUE_CHARS) throw new Error(`Line ${lineNumber}: keep text values under ${MAX_VALUE_CHARS.toLocaleString()} characters.`);
        return formatted;
    };
    for (const [index, raw] of lines.entries()) {
        const line = raw.trim();
        if (!line || line.startsWith('#')) continue;
        try {
            const assignment = line.match(/^([A-Za-z_]\w*)\s*=\s*(.+)$/);
            const printed = line.match(/^print\((.*)\)$/);
            if (assignment) values[assignment[1]] = evaluateValue(assignment[2], index + 1);
            else if (printed) {
                const value = printed[1].trim() ? String(evaluateValue(printed[1], index + 1)) : '';
                outputSize += value.length + 1;
                if (outputSize > MAX_OUTPUT_CHARS) throw new Error(`Output stopped at the ${MAX_OUTPUT_CHARS / 1024} KB character limit.`);
                output.push(value);
            } else throw new Error('Use a variable assignment or print(...) on each line.');
        } catch (error) {
            throw new Error(`Line ${index + 1}: ${error instanceof Error ? error.message : String(error)}`);
        }
    }
    return output.join('\n');
}
