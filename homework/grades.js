// Функция получает массив чисел. Внешние переменные ей не нужны.
function summarize(grades) {
    // Пустой набор привёл бы к делению на ноль.
    if (grades.length === 0) {
        throw new Error("Введите хотя бы одну оценку");
    }

    // some останавливает проверку при первой неподходящей оценке.
    const invalid = grades.some(x => !Number.isInteger(x) || x < 2 || x > 5);
    if (invalid) {
        throw new Error("Нужны целые оценки от 2 до 5");
    }

    // reduce начинает с нуля и прибавляет каждую оценку.
    const total = grades.reduce((sum, x) => sum + x, 0);
    // filter создаёт отдельный массив двоек.
    const failed = grades.filter(x => x === 2);
    return { mean: total / grades.length, debts: failed.length };
}

// Первые два аргумента Node.js содержат пути к среде и скрипту.
const args = process.argv.slice(2);
// Если пользователь не задал числа, показываем учебный пример.
const grades = args.length ? args.map(Number) : [5, 4, 2, 5];
try {
    const result = summarize(grades);
    console.log("Оценки:", grades.join(", "));
    // Округление используется только при выводе.
    console.log("Средний балл:", result.mean.toFixed(2));
    console.log("Количество двоек:", result.debts);
} catch (error) {
    console.error(error.message);
    process.exitCode = 1;
}
