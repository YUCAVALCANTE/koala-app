import 'package:flutter_test/flutter_test.dart';
import 'package:kora_servicos/dominio/cadastro.dart';

void main() {
  test('CPF com os dois dígitos verificadores', () {
    expect(cpfValido('529.982.247-25'), isTrue);
    expect(cpfValido('529.982.247-35'), isFalse);
    expect(cpfValido('529.982.247-26'), isFalse);
    expect(cpfValido('111.111.111-11'), isFalse);
    expect(cpfValido('529a982b247c25'), isFalse);
  });

  test('máscara enquanto digita e ao colar', () {
    expect(
      [
        '',
        '1',
        '119',
        '1134567',
        '11987654321',
        '(11) 98765-43210',
      ].map(mascaraTelefone).toList(),
      ['', '(1', '(11) 9', '(11) 3456-7', '(11) 98765-4321', '(11) 98765-4321'],
    );
  });

  test('celular, fixo e DDD', () {
    expect(telefoneValido('(11) 98765-4321'), isTrue);
    expect(telefoneValido('(21) 3456-7890'), isTrue);
    expect(telefoneValido('(11) 88765-4321'), isFalse);
    expect(telefoneValido('(01) 3456-7890'), isFalse);
  });
}
