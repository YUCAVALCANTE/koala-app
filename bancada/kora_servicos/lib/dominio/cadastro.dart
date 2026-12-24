// Validação do cadastro do posto de saúde (tarefa 5 do projeto final).
import 'package:flutter/services.dart';

String soDigitos(String s) => s.replaceAll(RegExp(r'[^0-9]'), '');

bool cpfValido(String cpf) {
  final texto = soDigitos(cpf);
  if (texto.length != 11 || cpf.contains(RegExp(r'[^0-9.\- ]'))) return false;
  final d = [for (final c in texto.split('')) int.parse(c)];
  if (d.toSet().length == 1) return false;
  int verificador(int n) {
    var soma = 0;
    for (var i = 0; i < n; i++) {
      soma += d[i] * (n + 1 - i);
    }
    final resto = soma * 10 % 11;
    return resto == 10 ? 0 : resto;
  }

  return verificador(9) == d[9] && verificador(10) == d[10];
}

String mascaraTelefone(String entrada) {
  var d = soDigitos(entrada);
  if (d.length > 11) d = d.substring(0, 11);
  if (d.isEmpty) return '';
  if (d.length <= 2) return '($d';
  final ddd = d.substring(0, 2);
  final numero = d.substring(2);
  if (numero.length <= 4) return '($ddd) $numero';
  final corte = numero.length == 9 ? 5 : 4;
  return '($ddd) ${numero.substring(0, corte)}-${numero.substring(corte)}';
}

bool telefoneValido(String telefone) {
  final d = soDigitos(telefone);
  if (d.length != 10 && d.length != 11) return false;
  if (d[0] == '0' || d[1] == '0') return false;
  final primeiro = d[2];
  return d.length == 11 ? primeiro == '9' : '2345'.contains(primeiro);
}

/// Aplica a máscara enquanto a pessoa digita, apaga ou cola; o cursor vai para o fim.
class MascaraTelefoneFormatter extends TextInputFormatter {
  @override
  TextEditingValue formatEditUpdate(
    TextEditingValue antigo,
    TextEditingValue novo,
  ) {
    final texto = mascaraTelefone(novo.text);
    return TextEditingValue(
      text: texto,
      selection: TextSelection.collapsed(offset: texto.length),
    );
  }
}
