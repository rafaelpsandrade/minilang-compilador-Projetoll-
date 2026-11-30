// Demonstra atribuição, precedência, while, for, if/else e impressão.
x = 3;
soma = 0;
while (x > 0) {
    soma = soma + x;
    x = x - 1;
}
for (i = 0; i < 4; i = i + 1) {
    soma = soma + i;
}
if (soma == 12) {
    print(soma);
} else {
    print(0);
}
